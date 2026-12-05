# Checklists (Group 10)

Shared log. Fill as you go. Do not invent results.

---

## Time note

We were short on time, so one laptop run did the first full pass (data + smoke + short train + compare) so everyone can pull.  
**Pairs still own their models.** Cover-sheet % is decided by all six later.

---

## Standup

- Yesterday: planning / stubs  
- Today: v1.0 data + first CPU results in repo  
- Blockers: full DIV2K train zip slow — used valid HR (100 images)  
- Manifest: v1.0  
- Held-out low_light+blur out of train/val: **Yes**

---

## Decisions

- [x] Five lite models  
- [x] Split about 70 / 15 / 15  
- [x] Local CPU first  
- [x] Squads OK  
- [ ] Confirm Week 11 Myplace date  

---

## DIV2K

| Field | Value |
|-------|-------|
| Source | https://data.vision.ee.ethz.ch/cvl/DIV2K/ (academic) |
| Download date | 2026-12-02 |
| Used | valid HR, 100 PNGs (`data/div2k/`, not in git) |
| Split | 0801–0870 train, 0871–0885 val, 0886–0900 test |
| Manifest | `src/data/manifests/v1.0/` |
| Seeds | 82610 / 82611 / 82612 / 82613 |
| Trio | Jaswanth, Ashwini, Pranesh |

Leak check: `python -m src.data.audit_leakage` → PASS

---

## Runs (first CPU pass)

CPU, batch 2, patch 128, L1, Adam 1e-3, 8 epochs.  
`python -m src.train.run_all` → `checkpoints/` + `runs/comparison.csv`

| ID | What |
|----|------|
| g01 | smoke all 5 OK |
| g02–g06 | train each model, save best val ckpt |
| g07 | compare on test |

Full dictionary for writing: [`report/`](report/README.md) (use that folder only)

---

## Smoke / owners

| Model | Pair | Smoke | QA |
|-------|------|-------|-----|
| Autoencoder | Pranesh, Jayasuriya | yes | AGARAMUTHALVAN |
| DnCNN | Karishma, AGARAMUTHALVAN | yes | Jayasuriya |
| U-Net | Jaswanth, Karishma | yes | Jayasuriya |
| MPRNet-lite | Jaswanth, Pranesh | yes | AGARAMUTHALVAN |
| Restormer-lite | Pranesh, Ashwini | yes | both |

---

## Quick results

| Model | PSNR | SSIM | Held-out PSNR |
|-------|------|------|---------------|
| Autoencoder | 16.23 | 0.463 | 22.57 |
| DnCNN | 21.84 | 0.837 | 20.26 |
| U-Net | 16.29 | 0.508 | 17.37 |
| MPRNet-lite | 23.01 | 0.887 | 24.87 |
| Restormer-lite | 22.55 | 0.884 | 24.26 |

MPRNet-lite best on this short run. U-Net weaker (probably needs more epochs).

**Subgroups** (PSNR): see `runs/comparison_subgroups.csv` / `docs/report/tables/first_pass_subgroups.csv`  
(noise / blur / low_light / seen compound / held-out).

---

## Submit checklist

- [ ] Report 10–15 pp (own words) — use [`report/`](report/README.md)  
- [ ] Abstract 150–200 words  
- [x] One notebook (`notebooks/CS826_Group10_coursework.ipynb` — self-contained)  
- [ ] Cover sheet 100% — [`report/15_cover_sheet.md`](report/15_cover_sheet.md)  
- [x] DIV2K noted  
- [x] No secrets in repo  
- [ ] Upload list followed — [`report/18_submission.md`](report/18_submission.md)