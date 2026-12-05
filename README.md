# CS826 Group 10 — Blind All-in-One Image Restoration

**6 students · MSc coursework · learning by building together**

| Read next | When |
|-----------|------|
| **Your guide in [`docs/`](docs/README.md)** | **Start here — personalised tasks** |
| [`PROJECT.md`](PROJECT.md) | Module rules, datasets, anti-leakage, GenAI |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Squads, git, 10-day plan |
| [`docs/CHECKLISTS.md`](docs/CHECKLISTS.md) | Standup, logs, submission |
| [`docs/report/`](docs/report/README.md) | **Notes to write the assessed report** |
| [`docs/GITHUB_TASKS.md`](docs/GITHUB_TASKS.md) | GitHub issues map |

This repo is **internal planning** — not your assessed report.

---

## Goal (plain English)

Train **five** different networks to clean up damaged photos (**noise**, **blur**, **darkness**) **without** telling the model which problem it is. Compare them fairly on the **same** test images. Extra test: **dark + blurry** combo **not** seen in training.

| Model | Idea in one line |
|-------|------------------|
| Conv Autoencoder | Squeeze and reconstruct |
| DnCNN-style | Predict noise/damage to subtract |
| U-Net | Encoder–decoder + skip connections |
| MPRNet-lite | Small multi-stage network |
| Restormer-lite | Small transformer-style network |

Workstream **#6** (all six of you): shared **metrics**, **frozen test**, **one notebook** — not a sixth architecture.

---

## Team (who codes with whom)

| What | People | QA |
|------|--------|-----|
| Data & manifests | Jaswanth, Ashwini, Pranesh | AGARAMUTHALVAN PUVANASIGAMANI, Jayasuriya (Day 2) |
| Autoencoder | Pranesh, Jayasuriya | AGARAMUTHALVAN PUVANASIGAMANI |
| DnCNN | Karishma, AGARAMUTHALVAN PUVANASIGAMANI | Jayasuriya |
| **U-Net** | **Jaswanth, Karishma** | **Jayasuriya** |
| MPRNet-lite | Jaswanth, Pranesh | AGARAMUTHALVAN PUVANASIGAMANI |
| Restormer-lite | Pranesh, Ashwini | AGARAMUTHALVAN + Jayasuriya |
| Eval & notebook | Everyone | AGARAMUTHALVAN + Jayasuriya lead |

Branches and PR flow → [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## 10-day snapshot

| Day | What |
|-----|------|
| 1 | Setup, data **v0.1**, model stubs |
| 2 | **Smoke test all 5 models** |
| 3–7 | Train → **freeze Day 7** |
| 8 | One notebook + tables |
| 9 | Report + cover sheet |
| 10 | Check & submit (**Week 11** on Myplace) |

---

## Data (remember)

- **DIV2K** for academic use — [link](https://data.vision.ee.ethz.ch/cvl/DIV2K/); record provenance in [`docs/CHECKLISTS.md`](docs/CHECKLISTS.md).  
- Split **image IDs** first, then corruptions; fixed **seeds**.  
- **LOL:** don’t use until license is clear.

---

## Repo layout

```
README.md   PROJECT.md   CONTRIBUTING.md
docs/README.md + six personal guides + CHECKLISTS.md
docs/report/     ← write the assessed report from here
src/data/   src/models/<name>/   src/train/   src/eval/
notebooks/CS826_Group10_coursework.ipynb   ← MyPlace code upload
requirements.txt
```

**MyPlace:** report PDF + notebook + cover sheet → see [`docs/report/18_submission.md`](docs/report/18_submission.md).

**Setup (local):** `python -m venv .venv` then install from `requirements.txt` (+ torch).  
**Smoke:** `.\.venv\Scripts\python -m src.train.smoke gate`  
**Train all + compare:** `.\.venv\Scripts\python -m src.train.run_all` → `runs/comparison.csv`

---

## New teammate — 3 steps

1. Open **[`docs/README.md`](docs/README.md)** and read **your name’s guide**.  
2. Skim this page + [`PROJECT.md`](PROJECT.md).  
3. Join standup; **don’t train** until data trio agrees splits/seeds.

---

## Glossary

| Term | Meaning |
|------|---------|
| Blind | No degradation label at test time |
| Compound | Two degradations at once (e.g. dark + blur) |
| Held-out combo | That pair excluded from train/val |
| Smoke test | Forward + backward + a few train steps |

*Group 10 — Blind All-in-One Image Restoration*