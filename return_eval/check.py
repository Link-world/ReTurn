"""CPU contract validation for preview-v1 and full data releases."""
import argparse
import json
from pathlib import Path
from collections import Counter, defaultdict
from .common import read, dependencies, select_inputs, check_media, manifest_path


def validate(root, selected_manifest=None, media_required=False):
    tasks=read(root/'data/tasks/tasks.jsonl');inputs=read(root/'data/tasks/inputs.jsonl');answers=read(root/'data/tasks/answers.jsonl')
    media=json.loads((root/'data/media_manifest.json').read_text())
    full=(root/'release_manifest.json').exists()
    release=json.loads((root/'release_manifest.json').read_text()) if full else json.loads((root/'data/preview_manifest.json').read_text())
    assert release['version'] in ('preview-v1','return-full-v1','return-full-v2')
    ids={t['task_id'] for t in tasks}
    assert len(tasks)==len(ids)==release['base_tasks']
    manifest=json.loads((root/('data/full_manifest.json' if full else 'data/preview_manifest.json')).read_text())
    assert set(manifest['task_ids'])==ids and len(manifest['task_ids'])==len(ids)
    pairs=defaultdict(list)
    for t in tasks:
        assert t['split'] in ('DEVELOPMENT','TEST')
        if t['split']=='DEVELOPMENT':assert t['adapt_split'] in ('ADAPT_TRAIN','ADAPT_VAL')
        pairs[t['pair_id']].append(t)
    assert len(pairs)==release['complete_pairs']
    cells=Counter()
    for rs in pairs.values():
        assert len(rs)==2
        assert {r['operation'] for r in rs} in ({'preserve','revise'},{'retrieve','rebind'})
        t=rs[0];cell=(t['history_side'],t['required_modality'],t['history_horizon'])
        assert all((r['history_side'],r['required_modality'],r['history_horizon'])==cell for r in rs)
        assert len({(r['split'],r['adapt_split']) for r in rs})==1
        cells[cell]+=1
    if not full:assert len(cells)==8 and set(cells.values())=={5}
    else:
        assert (len(tasks),len(pairs))==(7000,3500)
        unions=[]
        for name,expected in [('dev_train',1500),('dev_val',500),('test',5000)]:
            subset=json.loads((root/f'data/{name}_manifest.json').read_text())['task_ids']
            expected_ids={t['task_id'] for t in tasks if (t['split']=='TEST' if name=='test' else t['adapt_split']==('ADAPT_TRAIN' if name=='dev_train' else 'ADAPT_VAL'))}
            assert len(subset)==len(set(subset))==expected and set(subset)==expected_ids
            unions.extend(subset)
        assert len(unions)==len(set(unions))==len(ids)
    rows={r['request_id']:r for r in inputs};ans={r['request_id']:r for r in answers}
    assert len(rows)==len(inputs) and len(ans)==len(answers)
    paths={r[k] for r in media for k in ('video','audio')};refs=set()
    for r in inputs:
        assert not {'gold','aliases','choices'}&r.keys()
        for d in dependencies(r):assert d in rows
        for m in r['messages']:
            if m['role']=='assistant':assert 'content_binding' in m and 'content' not in m
            else:assert m['role']=='user'
            for p in m.get('content',[]):
                if p['type'] in ('video','audio'):
                    path=p[p['type']];assert path in paths and not Path(path).is_absolute() and '..' not in Path(path).parts;refs.add(path)
    assert paths==refs
    for t in tasks:
        assert set(t['views'])=={'openqa','mcq'}
        for interface,v in t['views'].items():
            for k in ('control_request_id','history_request_id'):
                rid=v[k];assert rid in rows and rid in ans and ans[rid]['interface']==interface
                if interface=='mcq':assert ans[rid]['gold'] in 'ABCD' and len(ans[rid]['choices'])==4
            assert dependencies(rows[v['history_request_id']])==v['native_dependency_request_ids']
    for fn,count in [('quickstart_manifest.json',8),('long_validation_manifest.json',8),('preview_manifest.json',80)]:
        subset=json.loads((root/'data'/fn).read_text())['task_ids']
        assert len(subset)==len(set(subset))==count and set(subset)<=ids
        assert set(Counter(t['pair_id'] for t in tasks if t['task_id'] in subset).values())=={2}
    selection=json.loads(manifest_path(root,selected_manifest).read_text())['task_ids'] if selected_manifest else list(ids)
    if not selection or len(selection)!=len(set(selection)) or not set(selection)<=ids:
        raise ValueError('Manifest must contain unique, known, nonempty task IDs')
    chosen=set(selection)
    selected=[t for t in tasks if t['task_id'] in chosen]
    bound,_,_=select_inputs(selected,rows,['openqa','mcq'])
    physical={p[p['type']] for r in bound.values() for m in r['messages'] for p in m.get('content',[]) if p['type'] in ('video','audio')}
    for t in selected:
        if full:
            local,_,_=select_inputs([t],rows,['openqa','mcq'])
            used={p[p['type']] for r in local.values() for m in r['messages'] for p in m.get('content',[]) if p['type'] in ('video','audio')}
            assert used==set(t['media_bindings'].values())
            assert all(p.startswith(f'data/media/tasks/{t["task_id"]}/') for p in used)
            physical.update(used)
    inventory={r['path']:r['bytes'] for r in json.loads((root/'data/media_files.json').read_text())} if full else {}
    if full:assert physical<=inventory.keys()
    missing=[p for p in physical if not (root/p).is_file()]
    damaged=[p for p in physical if (root/p).is_file() and p in inventory and (root/p).stat().st_size!=inventory[p]]
    if media_required:
        check_media(root,bound.values())
        assert not missing and not damaged, (len(missing),len(damaged))
    result=dict(version=release['version'],base_tasks=len(tasks),complete_pairs=len(pairs),selected_tasks=len(selected),requests=len(rows),
                selected_requests=len(bound),media_clips=len(media),checked_media_files=len(physical),missing_media_files=len(missing),size_mismatches=len(damaged))
    return result


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=Path('.'));ap.add_argument('--media',action='store_true');ap.add_argument('--manifest',type=Path)
    a=ap.parse_args()
    try: result=validate(a.root,a.manifest,a.media)
    except ValueError as exc: ap.error(str(exc))
    print(json.dumps(result))

if __name__=='__main__':main()
