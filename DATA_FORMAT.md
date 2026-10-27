# Data format

| File | Contents |
| --- | --- |
| `data/tasks/tasks.jsonl` | Base-task IDs, pair IDs, split, operation, modality, horizon and interface request references |
| `data/tasks/inputs.jsonl` | Frozen model-visible messages and native-history request bindings |
| `data/tasks/answers.jsonl` | Scoring question, gold, aliases and choices; never inserted into inference messages |
| `data/{full,dev_train,dev_val,test,preview,quickstart}_manifest.json` | Task selections |
| `data/media_manifest.json` | Clip IDs, source parent IDs, original intervals and attribution references |
| `data/media_files.json` | Physical media paths and byte sizes |
| `data/full_media_checksums.json` (dataset); `data/full_media_checksums_v2.json` (code; v1 keeps its original reference) | SHA256 references for full-release files and ZIP shards |
| `data/ATTRIBUTION.json` | Source titles/creators, URLs, licenses and modifications |

Each base task has physical media copies under `data/media/tasks/<task_id>/`; its interfaces and conditions share those copies. `media_bindings` maps the frozen request's media paths to this task's copies. The runner applies these bindings without changing request IDs, text, media order or history dependencies. The original preview's flat media paths are also retained.

`preserve` / `revise` are displayed as Reconfirm / Reground; `retrieve` / `rebind` retain their names. Short/Long are recorded in `history_horizon`; they are not universally matched across tasks. `split` and `adapt_split` identify the current benchmark partition.

Each interface references its frozen Single-turn control and Multi-turn H0 request. Controls use the task's required evidence. Assistant turns bind to raw responses generated earlier by the same evaluated model. Evidence modality does not override the backend's media-channel protocol.

Tasks and operation pairs retain the frozen split; source media can be reused across splits. Full model outputs and review caches are not included in this dataset release. The existing public preview examples remain usable.

Media inventories and ZIP shards are release-specific; use the files listed in that release’s index. Full-v2 runs snapshot task views and answer contracts as well as inputs, and scoring/reporting rejects cross-version reuse.
