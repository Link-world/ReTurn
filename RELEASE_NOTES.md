# Release notes

## 2026-12 · ICLR 2027 / arXiv v3 alignment

The [14-model leaderboard](https://link-world.github.io/ReTurn/#leaderboard) now opens on **ReTurn v2** (`return-full-v2`). [Appendix C.2.1 of the ICLR 2027 paper](https://arxiv.org/abs/2610.11948v3) compares both releases in Table 12 and reports full ReTurn v2 results in Table 13. Select **ReTurn v1** to view the Table 2 scores.

Human validation (98.94% shared media agreement; 93.98%–100% human–automatic response scoring agreement) is documented in Section 3.4 and Appendix D.1 (Tables 14–15).

## return-full-v2

- Refines task inputs, answer references and history dependencies while preserving all 7,000 task IDs, 3,500 pairs and the 1,500 / 500 / 5,000 split.
- Preserves the 80-task preview and eight-task quickstart.
- Updates installation and validation for the complete v2 media package.
- Use separate data and output directories for different releases.

## return-full-v1

- Adds the frozen 7,000-task release and Dev-train / Dev-val / Test manifests.
- Supports independent media shards and per-task media copies, with pre-inference availability, size and SHA256 checks.
- Retains preview-v1, its 80 task IDs, default 8-task quickstart, six backends and scoring protocol.
- Reports the selected split instead of labeling every run a preview. Mixed-split runs are reported separately by split.
- Inference adapters and judge prompt are unchanged. This update was validated offline using frozen contracts and existing scoring caches.

## Preview release

80 frozen Development tasks, 40 complete pairs, six model adapters and recorded scoring examples. The companion media is [available on Hugging Face](https://huggingface.co/datasets/Link-world/ReTurn) after accepting the upstream terms. Cached scoring examples can be replayed now without media or model credentials.

The paper's benchmark results and the small preview's adapter checks are separate. See USAGE.md and DATA_CARD.md.
