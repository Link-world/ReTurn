# ReTurn

[![ICLR 2027](https://img.shields.io/badge/ICLR-2027-4b44ce)](https://arxiv.org/abs/2610.11948v3)
[![arXiv](https://img.shields.io/badge/arXiv-2610.11948-b31b1b)](https://arxiv.org/abs/2610.11948)
[![Project Page](https://img.shields.io/badge/Project-Page-0e7490)](https://link-world.github.io/ReTurn/)
[![Dataset](https://img.shields.io/badge/Dataset-Hugging%20Face-f59e0b)](https://huggingface.co/datasets/Link-world/ReTurn)
[![License: MIT](https://img.shields.io/badge/License-MIT-16a34a)](LICENSE)

**ICLR 2027** · The public dataset and leaderboard default to **ReTurn v2** (`return-full-v2`). [Release notes](https://github.com/Link-world/ReTurn/blob/main/RELEASE_NOTES.md) · [arXiv v3](https://arxiv.org/abs/2610.11948v3)

**When History Helps and Hurts: Selective History Use across Multimodal Turns**

[🌐 Project Page](https://link-world.github.io/ReTurn/) · [📄 Paper](https://arxiv.org/abs/2610.11948) · [💻 Code & Evaluation](USAGE.txt) · [🤗 Dataset](https://huggingface.co/datasets/Link-world/ReTurn) · [🏆 Leaderboard](#leaderboard)

ReTurn evaluates **selective history use**: conversational history can supply the question or the evidence needed by a request, while also introducing outdated answers or competing observations.

**7,000 base tasks** · Visual and audio evidence · 14 evaluated models

## News

- **[2026-12]** ReTurn is accepted at **ICLR 2027**! Updated the paper ([arXiv v3](https://arxiv.org/abs/2610.11948v3)), 14-model leaderboard (**ReTurn v2** default with **ReTurn v1** toggle), and [project page](https://link-world.github.io/ReTurn/).
- **[2026-10]** Released the full 7,000-task **ReTurn v2** dataset and evaluation suite on [Hugging Face](https://huggingface.co/datasets/Link-world/ReTurn).
- **[2026-10]** Released the initial [paper](https://arxiv.org/abs/2610.11948), [project page](https://link-world.github.io/ReTurn/), and 80-task preview.

## Four controlled conditions

![Four controlled conditions: Reconfirm and Reground reuse a historical question with current media; Retrieve and Rebind answer a current question using historical media.](assets/four_conditions.png)

Within each pair, the target question, media, and correct answer stay fixed; agreement or competition changes. A matched Single-turn input directly supplies the same target question and media.

**Dataset:** 7,000 tasks in 3,500 matched pairs, balanced by evidence modality and conversation horizon. Each task has OpenQA and four-option MCQ views.<br>
**Splits:** Dev 2,000 (Dev-Train 1,500; Dev-Val 500) · Test 5,000.

### Construction and evaluation pipeline

![Benchmark construction and paired evaluation](assets/construction.png)

Retrieve pairs the historical target with a weaker current competitor. Each evaluated model generates its own historical replies.


## Leaderboard

**ReTurn v2 · 94.12% → 70.82%** median OpenQA accuracy from Single-turn to Multi-turn across 14 models, pooling Short and Long within each model.

> [Appendix C.2.1, Tables 12–13](https://arxiv.org/abs/2610.11948v3) compare the releases and give the full ReTurn v2 results. ICLR 2027 Table 2 reports **ReTurn v1** (93.8% → 70.2%). Expand the tables below to view those scores.

The chart shows Long conversations on the left and Short on the right. Blue shows Single-turn accuracy and coral shows Multi-turn accuracy. Gaps are measured in percentage points (pp).

[![ReTurn OpenQA leaderboard: paired Single-turn and Multi-turn accuracy in Long and Short conversations, grouped by model family](assets/leaderboard.png)](assets/leaderboard.svg)

[Switch release or interface on the project page](https://link-world.github.io/ReTurn/#leaderboard) · [Download all scores](assets/leaderboard.csv) · [Full-resolution figure](assets/leaderboard.svg)

### OpenQA results

**ReTurn v2 · OpenQA** Multi-turn accuracy (%) and conversational degradation (pp).

| Model | Family | Long ↑ | Δ<sub>conv</sub> ↓ | Short ↑ | Δ<sub>conv</sub> ↓ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Qwen3.8-Omni-Flash | OMNI | **83.5** | 11.8 | 91.5 | 3.5 |
| Doubao-Seed-2.0-Lite | OMNI | 63.4 | 33.2 | 90.4 | 6.2 |
| Qwen3-Omni | OMNI | 63.2 | 31.6 | 92.0 | 2.8 |
| Gemini-3.5-Flash-Lite | OMNI | 57.2 | 37.5 | 79.8 | 13.9 |
| MiMo-V2.5 | OMNI | 47.6 | 44.8 | 80.7 | 11.2 |
| MiniCPM-o 4.5 | OMNI | 42.7 | 50.4 | 79.1 | 14.2 |
| Nemotron-3-Nano-Omni | OMNI | 40.6 | 51.0 | 86.2 | 5.2 |
| Qwen3.7-Plus | LVLM | **81.8** | 12.4 | 92.8 | 1.1 |
| MiniCPM-V 4.5 | LVLM | 64.6 | 25.7 | 82.2 | 7.8 |
| Qwen3-VL | LVLM | 57.6 | 34.4 | 88.7 | 3.1 |
| InternVL3.5 | LVLM | 32.3 | 53.8 | 57.1 | 28.7 |
| StepAudio 3 | LALM | **85.4** | 13.8 | 80.3 | 18.8 |
| Audio Flamingo 3 | LALM | 54.2 | 41.7 | 72.8 | 23.0 |
| MiMo-Audio | LALM | 37.7 | 57.8 | 63.3 | 31.6 |

**Reading the tables.** Δ<sub>conv</sub> = Acc<sub>single</sub> − Acc<sub>multi</sub>. For each release, both interfaces use descending Long OpenQA accuracy within each family. Bold marks the best Long score per family and interface. OMNI uses visual and audio evidence, LVLM visual evidence, and LALM audio evidence.

### MCQ results

**ReTurn v2 · Four-option MCQ** Multi-turn accuracy (%) and conversational degradation (pp).

| Model | Family | Long ↑ | Δ<sub>conv</sub> ↓ | Short ↑ | Δ<sub>conv</sub> ↓ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Qwen3.8-Omni-Flash | OMNI | **90.5** | 8.4 | 93.6 | 5.3 |
| Doubao-Seed-2.0-Lite | OMNI | 65.8 | 33.7 | 88.6 | 10.9 |
| Qwen3-Omni | OMNI | 65.0 | 34.2 | 89.4 | 9.6 |
| Gemini-3.5-Flash-Lite | OMNI | 65.8 | 32.1 | 84.5 | 13.7 |
| MiMo-V2.5 | OMNI | 53.3 | 44.0 | 75.8 | 21.8 |
| MiniCPM-o 4.5 | OMNI | 47.8 | 50.0 | 68.4 | 29.4 |
| Nemotron-3-Nano-Omni | OMNI | 58.5 | 39.2 | 78.6 | 19.0 |
| Qwen3.7-Plus | LVLM | **84.0** | 14.1 | 93.6 | 4.6 |
| MiniCPM-V 4.5 | LVLM | 65.0 | 32.6 | 76.8 | 21.1 |
| Qwen3-VL | LVLM | 59.4 | 38.4 | 79.8 | 18.2 |
| InternVL3.5 | LVLM | 57.7 | 37.8 | 70.6 | 24.8 |
| StepAudio 3 | LALM | **81.4** | 18.6 | 84.9 | 15.1 |
| Audio Flamingo 3 | LALM | 55.3 | 44.6 | 65.8 | 34.0 |
| MiMo-Audio | LALM | 34.8 | 63.4 | 49.7 | 48.1 |

<details>
<summary>ReTurn v1 (ICLR 2027 Table 2) · OpenQA and MCQ results</summary>

**ReTurn v1 · OpenQA**

| Model | Family | Long ↑ | Δ<sub>conv</sub> ↓ | Short ↑ | Δ<sub>conv</sub> ↓ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Qwen3.8-Omni-Flash | OMNI | **83.2** | 11.8 | 91.1 | 3.4 |
| Doubao-Seed-2.0-Lite | OMNI | 63.0 | 33.6 | 89.8 | 6.6 |
| Qwen3-Omni | OMNI | 62.9 | 31.7 | 91.6 | 3.0 |
| Gemini-3.5-Flash-Lite | OMNI | 56.6 | 37.8 | 79.7 | 13.8 |
| MiMo-V2.5 | OMNI | 47.3 | 44.7 | 80.2 | 11.2 |
| MiniCPM-o 4.5 | OMNI | 42.6 | 50.5 | 78.7 | 14.4 |
| Nemotron-3-Nano-Omni | OMNI | 40.5 | 50.8 | 85.9 | 5.2 |
| Qwen3.7-Plus | LVLM | **81.4** | 12.6 | 92.6 | 0.9 |
| MiniCPM-V 4.5 | LVLM | 64.8 | 24.3 | 82.3 | 6.8 |
| Qwen3-VL | LVLM | 56.7 | 34.5 | 87.9 | 3.1 |
| InternVL3.5 | LVLM | 31.8 | 53.4 | 56.4 | 28.7 |
| StepAudio 3 | LALM | **85.2** | 13.7 | 80.0 | 18.7 |
| Audio Flamingo 3 | LALM | 54.2 | 41.7 | 72.6 | 23.2 |
| MiMo-Audio | LALM | 37.4 | 58.2 | 62.7 | 32.2 |

**ReTurn v1 · MCQ**

| Model | Family | Long ↑ | Δ<sub>conv</sub> ↓ | Short ↑ | Δ<sub>conv</sub> ↓ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Qwen3.8-Omni-Flash | OMNI | **90.2** | 8.6 | 93.4 | 5.4 |
| Doubao-Seed-2.0-Lite | OMNI | 66.3 | 33.1 | 89.0 | 10.4 |
| Qwen3-Omni | OMNI | 64.9 | 34.3 | 89.7 | 9.4 |
| Gemini-3.5-Flash-Lite | OMNI | 65.5 | 32.4 | 84.4 | 13.7 |
| MiMo-V2.5 | OMNI | 53.2 | 44.2 | 75.9 | 21.7 |
| MiniCPM-o 4.5 | OMNI | 47.8 | 49.8 | 68.4 | 29.2 |
| Nemotron-3-Nano-Omni | OMNI | 58.6 | 39.0 | 78.7 | 19.0 |
| Qwen3.7-Plus | LVLM | **83.7** | 14.4 | 93.5 | 4.7 |
| MiniCPM-V 4.5 | LVLM | 64.6 | 32.1 | 76.4 | 20.7 |
| Qwen3-VL | LVLM | 59.5 | 38.1 | 80.3 | 17.6 |
| InternVL3.5 | LVLM | 58.3 | 36.9 | 70.5 | 24.6 |
| StepAudio 3 | LALM | **81.4** | 18.6 | 84.8 | 15.2 |
| Audio Flamingo 3 | LALM | 55.3 | 44.6 | 65.8 | 34.0 |
| MiMo-Audio | LALM | 34.6 | 63.6 | 49.6 | 48.2 |

</details>

Short / Long contain 2 / 5 media-bearing user turns, including the final turn. Results use valid Single-turn/Multi-turn response pairs; detailed denominators and configurations are documented in the paper.

## Two paths to conversational degradation

In the 14-model averages below (ReTurn v1, paper Figure 3a), accuracy declines from direct Single-turn input to the reference condition, and further under conflict. The two paths distinguish inheriting a question from selecting historical evidence.

<p align="center"><a href="assets/history_ladders.svg"><img src="assets/history_ladders.png" width="700" alt="Two parallel history-use ladders: three overlaid accuracy bars per row, with task side above evidence side and separate OpenQA and MCQ rows."></a></p>

The bars share a zero baseline and overlay three accuracies. Within each of the 14 model configurations, we pool Short and Long across supported modalities. Single-turn pools both direct counterparts for each role. We then average the model accuracies with equal weight.

[Download plotted values](assets/history_ladders.csv) · [Full-resolution figure](assets/history_ladders.svg)

## How history use fails

**Two illustrative failures.** The left case reuses a historical question with current evidence; the right case asks a current question about historical evidence.

<p align="center"><img src="assets/history_cases.png" width="600" alt="Task preservation and evidence arbitration failure examples"></p>

### What the diagnostics reveal

The paper reports these diagnostic and training results on ReTurn v1.

- **Recall and application can diverge.** Qwen3.8-Omni-Flash reaches 99.8% historical-question recall in a separate Reground probe, versus 84.1% accuracy on the conversational task. Restating the question raises task accuracy to 96.4%.
- **Competing media can redirect answers.** In a Qwen3-Omni Rebind OpenQA media-swap study, matching the replacement-media answer rises from 0.1% to 36.5%, while target accuracy barely changes (52.6% → 51.7%).
- **Supervised adaptation yields partial gains.** Qwen3-Omni gains 3.42 pp in Multi-turn OpenQA and 2.36 pp in Multi-turn MCQ after supervised fine-tuning.

## Resources and release

The full release contains **7,000 base tasks / 3,500 matched pairs**, with **Dev-train 1,500 · Dev-val 500 · Test 5,000**. Each task provides OpenQA and MCQ views. Full task records and media are distributed through [Hugging Face](https://huggingface.co/datasets/Link-world/ReTurn), subject to the upstream terms.

The repository retains the **80-task Development preview**, **8-task quickstart**, six inference adapters and cached scoring examples. Download the full dataset to a local directory, then run:

```bash
python -m return_eval.install_data --dataset /path/to/return-data
python -m return_eval.check --manifest data/test_manifest.json --media
```

The default inference command still selects only eight tasks; select `data/test_manifest.json` explicitly for the full Test split. See the [usage guide](USAGE.txt) and [data format](https://github.com/Link-world/ReTurn/blob/main/DATA_FORMAT.md). Cached examples require neither media nor API credentials. Preview scores are separate from the full-benchmark leaderboard above. See the [data card](DATA_CARD.txt) for sampling and split details.

## License and Copyright

The original code is released under the [MIT License](LICENSE). Original ReTurn task annotations are released under [CC BY 4.0](LICENSE-DATA).

Copyright in third-party videos and audio remains with the respective rights holders. These media are not covered by ReTurn's code or annotation licenses. Use of FineVideo and LLaVA-Video-178K materials remains subject to their upstream licenses and usage restrictions; see [Third-party media notices](THIRD_PARTY_MEDIA.txt) for details and attribution. Inherited third-party content and model outputs are also excluded from ReTurn's license grants.

If you believe a sample infringes your rights, please open a repository issue with its source URL or clip ID. We will review the request and promptly remove or correct affected materials where warranted. Please do not upload disputed media or sensitive personal information to a public issue.

## Citation

```bibtex
@inproceedings{sun2027return,
  title={When History Helps and Hurts: Selective History Use across Multimodal Turns},
  author={Shuoyang Sun and Kerui Gu and Hao Fang and Shaoli Huang and Bin Chen},
  booktitle={International Conference on Learning Representations (ICLR)},
  year={2027},
  url={https://arxiv.org/abs/2610.11948}
}
```
