# ReTurn data

**Data update (v2):** Corrected task data and media references. Paper and leaderboard results use v1. See [RELEASE_NOTES.md](RELEASE_NOTES.md).

The full release contains 7,000 base tasks (Dev-train 1,500; Dev-val 500; Test 5,000), 3,500 operation pairs and two answer interfaces. The v2 corrections preserve task IDs and splits. The default quickstart selects eight Development tasks.

Hugging Face is the authoritative distribution for full task records, manifests and media. Install it with `python -m return_eval.install_data --dataset /path/to/return-data`. Existing sample data remain supported.

See [DATA_FORMAT.md](DATA_FORMAT.md) for fields and [THIRD_PARTY_MEDIA.md](THIRD_PARTY_MEDIA.md) for source attribution and terms. The examples in `examples/` are small backend usage examples.

The original preview selection, protocol and denominator documentation is preserved in [PREVIEW_DATA_CARD.md](PREVIEW_DATA_CARD.md). Preview selection counts describe only the 80-task subset, not the full release.
