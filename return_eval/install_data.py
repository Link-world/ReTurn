"""Install local full-release data/media shards, or restore a legacy preview ZIP."""
import argparse
import json
from pathlib import Path, PurePosixPath
import shutil
import stat
import zipfile
from .common import read, write, sha256_file


def destination(root, name):
    p=PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or '\\' in name:
        raise ValueError('Unsafe archive path: '+name)
    path=root/str(p)
    if path.is_symlink() or root.resolve() not in path.resolve().parents:
        raise ValueError('Unsafe destination: '+name)
    return path


def same_stream(existing, incoming):
    with existing.open('rb') as f:
        while True:
            a=f.read(1024*1024);b=incoming.read(1024*1024)
            if a!=b:return False
            if not a:return True


def extract_media(archive, root, sizes=None, hashes=None):
    copied=0;reused=0;seen=set()
    with zipfile.ZipFile(archive) as z:
        # Validate all member paths before extraction, including ignored legacy code files.
        for info in z.infolist():
            name=info.filename
            destination(root,name)
            if stat.S_ISLNK(info.external_attr>>16):raise ValueError('Symlink ZIP member: '+name)
        for info in z.infolist():
            if info.is_dir():continue
            name=info.filename
            if name.startswith('return-preview/'):name=name[len('return-preview/'):]
            if not name.startswith('data/media/'):continue
            if name in seen:raise ValueError('Duplicate archive member: '+name)
            seen.add(name)
            if sizes is not None and (name not in sizes or sizes[name]!=info.file_size):
                raise ValueError('Shard inventory mismatch: '+name)
            target=destination(root,name)
            with z.open(info) as src:
                if target.exists():
                    if not same_stream(target,src):raise ValueError('Existing media differs: '+name)
                    if hashes is not None and (name not in hashes or sha256_file(target)!=hashes[name]):
                        raise ValueError("Media SHA256 mismatch: "+name)
                    reused+=1
                else:
                    temp=destination(root,'.install-staging/'+name)
                    temp.parent.mkdir(parents=True,exist_ok=True)
                    with temp.open('wb') as out:shutil.copyfileobj(src,out,1024*1024)
                    assert temp.stat().st_size==info.file_size
                    if hashes is not None and (name not in hashes or sha256_file(temp)!=hashes[name]):
                        temp.unlink()
                        raise ValueError("Media SHA256 mismatch: "+name)
                    target.parent.mkdir(parents=True,exist_ok=True);temp.replace(target);copied+=1
    return dict(copied=copied,reused=reused)


def install_dataset(dataset, root, shard_names=None):
    release=json.loads((dataset/'release_manifest.json').read_text())
    assert release['version']=='return-full-v1'
    reference=Path(__file__).resolve().parents[1]/'data/full_media_checksums.json'
    if not reference.is_file():raise ValueError('Full-release SHA256 reference missing; update code')
    checks=json.loads(reference.read_text())
    if (root/'release_manifest.json').exists():
        installed=json.loads((root/'release_manifest.json').read_text())
        installed.pop('frozen_source', None)
        if installed!=release:
            raise ValueError('A different full release is installed; use a separate --root')
    elif (root/'data/tasks/tasks.jsonl').exists():
        # An update is allowed only from the actual compatible preview, not arbitrary data.
        for name,key in [('tasks','task_id'),('inputs','request_id'),('answers','request_id')]:
            old=read(root/f'data/tasks/{name}.jsonl');new={r[key]:r for r in read(dataset/f'data/tasks/{name}.jsonl')}
            if name=='tasks' and len(old)!=80:raise ValueError('Expected the 80-task preview')
            for r in old:
                if r[key] not in new or any(new[r[key]].get(k)!=v for k,v in r.items() if k!='old_split'):
                    raise ValueError('Installed preview differs from this release: '+r[key])
        backup=root/'data/previous/preview-v1'
        if not backup.exists():
            backup.mkdir(parents=True)
            for p in (root/'data').iterdir():
                if p.is_file():shutil.copy2(p,backup/p.name)
            shutil.copytree(root/'data/tasks',backup/'tasks')
    for p in sorted((dataset/'data').rglob('*')):
        if not p.is_file():continue
        rel=p.relative_to(dataset)
        if str(rel)=='data/full_media_checksums.json':continue
        target=destination(root,str(rel));target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists() and target.read_bytes()==p.read_bytes():continue
        shutil.copyfile(p,target)
    shutil.copyfile(dataset/'release_manifest.json',root/'release_manifest.json')
    index=json.loads((dataset/'media/index.json').read_text())
    sizes={r['path']:r['bytes'] for r in json.loads((dataset/'data/media_files.json').read_text())}
    available={s['file']:s for s in index['shards']}
    selected=list(available) if shard_names is None else shard_names
    if not set(selected)<=available.keys():raise ValueError('Unknown shard name')
    results=[]
    for name in selected:
        source=destination(dataset,name);record=available[name]
        if source.stat().st_size!=record['bytes']:raise ValueError('Incomplete shard: '+name)
        if name not in checks['shards'] or sha256_file(source)!=checks['shards'][name]:raise ValueError('Shard SHA256 mismatch: '+name)
        results.append(dict(shard=name,**extract_media(source,root,sizes,checks['files'])))
    return dict(version=release['version'],shards=results)


def install_legacy(archive, root):
    # Preserve full metadata if already installed; a legacy ZIP can restore its flat preview media.
    if not (root/'data/tasks/tasks.jsonl').exists():
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                destination(root,info.filename)
                if stat.S_ISLNK(info.external_attr>>16):raise ValueError('Symlink ZIP member')
                name=info.filename.removeprefix('return-preview/')
                if info.is_dir() or not name.startswith('data/') or name.startswith('data/media/'):continue
                target=destination(root,name);target.parent.mkdir(parents=True,exist_ok=True)
                with z.open(info) as src,target.open('wb') as out:shutil.copyfileobj(src,out)
    return dict(version='preview-v1',**extract_media(archive,root))


def main():
    ap=argparse.ArgumentParser();group=ap.add_mutually_exclusive_group(required=True)
    group.add_argument('--dataset',type=Path);group.add_argument('--archive',type=Path)
    ap.add_argument('--root',type=Path,default=Path('.'));ap.add_argument('--shard',action='append',help='Relative shard path from media/index.json; repeat for partial installation')
    a=ap.parse_args();a.root.mkdir(parents=True,exist_ok=True)
    result=install_dataset(a.dataset,a.root,a.shard) if a.dataset else install_legacy(a.archive,a.root)
    print(json.dumps(result))

if __name__=='__main__':main()
