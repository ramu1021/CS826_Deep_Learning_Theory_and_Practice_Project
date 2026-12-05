# Training and evaluation dictionary

## Shared training settings (first pass)

| Setting | Value |
|---------|-------|
| Device | CPU laptop |
| Loss | L1 |
| Optimiser | Adam |
| Learning rate | 1e-3 |
| Batch size | 2 |
| Epochs (first pass) | 8 each model |
| Checkpoint rule | Best **validation** L1 (not test) |
| Manifest | v1.0 |

## Smoke test (Day 2 gate)

All five models: forward OK, backward OK, a few train steps OK.

## Metrics

| Metric | Meaning (simple) |
|--------|------------------|
| PSNR | Higher = closer to clean (dB) |
| SSIM | Higher = more similar structure (0–1-ish) |
| Params | Model size |
| ms/img | Rough CPU time per image |
| Held-out PSNR/SSIM | Score only on low_light+blur test sample |
| Subgroup PSNR/SSIM | Same test split by type: noise / blur / low_light / seen compound / held-out |

SSIM in our code is a **simple** version (good enough for coursework table, not a fancy multi-scale package).

Subgroup table: `tables/first_pass_subgroups.csv` (from `python -m src.eval.compare`).

## Fair comparison rules

- Same train/val/test lists  
- Same corruptions / seeds policy  
- Same test for all five  
- Do not tune on test  
- Report subgroups + overall (issue #23)

## Follow-up training (not overwriting first-pass CSV)

Karishma later trained U-Net longer (25 epochs) and DnCNN (15 epochs).  
Numbers are in `07_followup_unet_dncnn.md` and `tables/followup_loss_curves.csv`.  
First-pass baseline stays in `tables/first_pass_comparison.csv`.

## Notebook vs full project runs

| | Report / `tables/` | Coursework notebook |
|--|--------------------|---------------------|
| Data | DIV2K valid HR (100), patch 128 | Small synthetic patches (runs anywhere) |
| Train | 8 ep CPU first pass (+ follow-ups) | 5 ep demo inside notebook |
| Code upload | — | `notebooks/CS826_Group10_coursework.ipynb` |

Same task idea (blind restore, 5 models, held-out dark+blur). Use DIV2K numbers in the report tables.