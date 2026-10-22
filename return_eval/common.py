import json
import copy
import hashlib
from pathlib import Path
from datetime import datetime, timezone

def read(path):
    path=Path(path)
    return [json.loads(s) for s in path.read_text().splitlines() if s.strip()] if path.exists() else []

def write(path, data):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');tmp.replace(path)

def append(path,row):
    with Path(path).open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')

def now():return datetime.now(timezone.utc).isoformat()

def dependencies(row):
    ids=[]
    for m in row['messages']:
        if 'content_binding' in m:
            assert m['role']=='assistant' and m['content_binding']['kind']=='REQUEST_RAW'
            ids.append(m['content_binding']['request_id'])
    return ids

def manifest_path(root, path):
    path=Path(path)
    return path if path.is_absolute() else root/path

def select_inputs(tasks, rows, interfaces):
    """Preserve request identities; bind shared frozen media to a selected task's copies."""
    final=set();selected={};order=[];visiting=set()
    def visit(k, bindings):
        if k in selected:return
        if k in visiting:raise ValueError('Dependency cycle: '+k)
        visiting.add(k)
        for d in dependencies(rows[k]):visit(d,bindings)
        r=copy.deepcopy(rows[k])
        for m in r['messages']:
            for p in m.get('content',[]):
                if p['type'] in ('audio','video'):
                    kind=p['type'];p[kind]=bindings.get(p[kind],p[kind])
        selected[k]=r;order.append(k);visiting.remove(k)
    # Legacy ordering is unchanged for preview-only data.
    owners={}
    for task in tasks:
        for i in interfaces:
            for field in ('control_request_id','history_request_id'):
                k=task['views'][i][field];final.add(k);owners.setdefault(k,task.get('media_bindings',{}))
    for k in sorted(final):visit(k,owners[k])
    return selected,order,final

def sha256_file(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''): h.update(block)
    return h.hexdigest()

def release_hashes(root):
    # Shipped with the code: dataset installation must not replace this reference.
    reference=Path(__file__).resolve().parents[1]/'data/full_media_checksums.json'
    if (root/'release_manifest.json').exists():
        if not reference.is_file(): raise ValueError('Full-release SHA256 reference missing; update the code checkout')
        return json.loads(reference.read_text())['files']
    legacy=root/'data/media_checksums.json'
    if not legacy.is_file(): raise ValueError('Preview SHA256 reference missing')
    return json.loads(legacy.read_text())

def check_media(root, rows):
    """Fail before loading a backend or sending any request when selected inputs are incomplete."""
    index=root/'data/media_files.json'
    sizes={r['path']:r['bytes'] for r in json.loads(index.read_text())} if index.exists() else {}
    hashes=release_hashes(root)
    paths={p[p['type']] for r in rows for m in r['messages'] for p in m.get('content',[]) if p['type'] in ('video','audio')}
    for name in sorted(paths):
        path=Path(name)
        if path.is_absolute() or '..' in path.parts:raise ValueError('Invalid media path: '+name)
        path=root/path
        if not path.is_file():raise FileNotFoundError('Install required media: '+name)
        if name in sizes and path.stat().st_size!=sizes[name]:raise ValueError('Media size mismatch: '+name)
        if name not in hashes or sha256_file(path)!=hashes[name]:raise ValueError('Media SHA256 mismatch: '+name)
    return paths

def resolve(row,cache,root):
    result=[]
    for m in row['messages']:
        if 'content_binding' in m:
            r=cache[m['content_binding']['request_id']]
            assert r['status']=='ok' and r['raw_text'].strip()
            result.append({'role':'assistant','content':[{'type':'text','text':r['raw_text']}]})
        else:
            assert m['role']=='user', 'Only native bound assistant history is permitted'
            parts=[]
            for part in m['content']:
                p=dict(part)
                if p['type'] in ('audio','video'):
                    kind=p['type']; path=(root/p[kind]).resolve()
                    if not path.is_file():raise FileNotFoundError(p[kind])
                    p[kind]=str(path)
                parts.append(p)
            result.append({'role':m['role'],'content':parts})
    return result
