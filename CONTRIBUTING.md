# Contributing — Group 10 CS826

Internal coordination guide. Assessed report, final notebook, and results remain **student-authored** per module policy.

## Before you change anything

1. Read [`README.md`](README.md).
2. Agree with the **data trio** before changing splits, seeds, or corruption manifests.
3. Log non-trivial runs in [`docs/templates/experiment_log.md`](docs/templates/experiment_log.md) (copy per experiment).

## Branch naming

| Prefix | Use |
|--------|-----|
| `data/` | Pipelines, manifests, DIV2K scripts |
| `model/<name>` | One architecture — e.g. `model/unet`, `model/dncnn` |
| `eval/` | Metrics, plotting, comparison tables |
| `notebook/` | Consolidated coursework notebook |
| `docs/` | Planning templates only (no assessed prose) |

**Default branch:** `main` — keep mergeable at end of each work day after Day 2.

## Pull request rules

1. **One concern per PR** when possible (one model or one data change).
2. **Reviewer:** A different pair than the author (see rotation below).
3. **Description must include:**
   - What changed and why
   - Seed / split / manifest version if data-related
   - Smoke-test evidence for models (forward/backward, tiny batch)
4. **No** committing secrets (`.env`, API keys) or full DIV2K dumps — use `.gitignore` and team storage links in PR text.
5. **Do not** paste GenAI-generated implementation or report text into assessed paths.

## Model ownership (fill in Day 1)

| Model | Build pair | Review pair | Branch |
|-------|------------|---------------|--------|
| Conv Autoencoder | _TBD_ | _TBD_ | `model/autoencoder` |
| DnCNN-style | _TBD_ | _TBD_ | `model/dncnn` |
| U-Net | Jaswanth Ram Sai Lanka, Karishma RAMESH | _TBD_ | `model/unet` |
| MPRNet-lite | _TBD_ | _TBD_ | `model/mprnet-lite` |
| Restormer-lite | _TBD_ | _TBD_ | `model/restormer-lite` |

**Data trio (shared):** Jaswanth Ram Sai Lanka, Ashwini Balasubramanian, Pranesh Mohan → `data/*`  
**Cross-cutting QA / comparison:** AGARAMUTHALVAN PUVANASIGAMANI, Jayasuriya Asirvatham

## Handoff checklist (model → reviewer)

- [ ] Config documents image size, batch size, loss, optimizer  
- [ ] Forward pass shape documented (NCHW, channels)  
- [ ] Train/val lists come from **approved** manifests (held-out compound excluded)  
- [ ] Checkpoint naming: `modelname_seedNN_epochNN.pt` (or team convention)  
- [ ] Day-2 gate: backward pass + short smoke run logged  

## Merge protocol

1. Sync `main` into your branch before opening PR.  
2. One approval from assigned **review pair** (after Day 2, data changes need a **data trio** ack in PR comments).  
3. Squash or merge commit — team picks one style on Day 1 and sticks to it.  
4. After merge: post a one-line note in the daily sync (what landed, what’s blocked).

## Escalation

| Issue | Action |
|-------|--------|
| Day-2 model fails smoke / OOM | Shrink lite model or trigger **fallback**; log in decision sheet |
| Train/val leak suspected | Stop training; data trio + QA pair audit manifests |
| Architecture “distinctness” unclear | Lecturer gate before counting as model #N |
| Colab GPU unavailable | Short run on CPU smoke only; reschedule train; document in run card |

## Daily sync (15 min)

Use [`docs/templates/daily_status_update.md`](docs/templates/daily_status_update.md). Cover: done, next, blockers, manifest version.

## File layout (where code lives)

```
src/
  data/          # corruption, datasets, splits
  models/        # one module per architecture family
  train/         # shared training loops (if any)
  eval/          # PSNR, SSIM, timing, tables
notebooks/
  CS826_group10_restoration.ipynb   # single assessed notebook (Day 8 target)
docs/
  templates/     # logs, QA, provenance — not submitted as the report
```

## Integrity reminders

- Same **frozen test** corruptions for all five models.  
- Checkpoint selection on **validation** only.  
- **Low-light + blur** held-out pair never in train/val manifests.