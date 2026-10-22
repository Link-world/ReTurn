# return-full-v1

- Adds the frozen 7,000-task release and Dev-train / Dev-val / Test manifests.
- Supports independent media shards and per-task media copies, with pre-inference availability, size and SHA256 checks.
- Retains preview-v1, its 80 task IDs, default 8-task quickstart, six backends and scoring protocol.
- Reports the selected split instead of labeling every run a preview. Mixed-split runs are reported separately by split.
- Inference adapters and judge prompt are unchanged. This update was validated offline using frozen contracts and existing scoring caches.

# Preview release

80 frozen Development tasks, 40 complete pairs, six model adapters and recorded scoring examples. The companion media is [available on Hugging Face](https://huggingface.co/datasets/Link-world/ReTurn) after accepting the upstream terms. The full benchmark is coming soon. Cached scoring examples can be replayed now without media or model credentials.

The paper's benchmark results and the small preview's adapter checks are separate. See USAGE.md and DATA_CARD.md.
