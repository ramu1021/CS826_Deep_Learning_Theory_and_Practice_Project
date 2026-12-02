# Copy-paste checklists (one file)

Group 10 shared log. Fill as you go — do not invent results.

---

## Note (time crunch)

We are short on time, so **one person ran the first end-to-end pass** on a laptop (data download, smoke, short train, compare) so the repo is usable for everyone.  
**This does not mean one person owns all five models.** Pairs still own their architectures; QA still signs; cover-sheet % is agreed by all six later.

---

## Daily standup (15 min)

- **Yesterday:** planning + early stubs  
- **Today:** shared v1.0 data + first CPU train/compare in repo  
- **Blockers:** full DIV2K train zip slow at home — used valid HR (100 imgs) for now  
- **Manifest version:** v1.0  
- Held-out low-light+blur out of train/val: **Yes**

---

## Meeting #1 decisions

- [x] Five lite architectures  
- [x] Target split 70 / 15 / 15  
- [x] Local CPU first (Colab if we get GPU)  
- [x] Squad assignment OK  
- [ ] Week 11 Myplace date (check)

---

## Dataset provenance (DIV2K)

| Field | Value |
|-------|-------|
| Source | https://data.vision.ee.ethz.ch/cvl/DIV2K/ (academic research) |
| Download | 2026-12-02 — HF mirror of official valid HR zip (ETH direct was too slow) |
| Used so far | **DIV2K valid HR** (100 PNGs) under `data/div2k/` (not in git) |
| Split | 0801–0870 train · 0871–0885 val · 0886–0900 test |
| Manifest | **v1.0** in `src/data/manifests/v1.0/` |
| Seeds | 82610 / 82611 / 82612 / 82613 |
| Optional GoPro/SIDD | No |
| Trio | Jaswanth + Ashwini + Pranesh (others please re-check when free) |

**Integrity:** IDs split before corruptions · `python -m src.data.audit_leakage` PASS · low_light+blur only in test

---

## Experiment log (shared first pass — laptop CPU)

Device: CPU, batch 2, patch 128, L1, Adam 1e-3, **8 epochs** each.  
Command: `python -m src.train.run_all` → checkpoints + `runs/comparison.csv`

| Run | Model | Notes |
|-----|--------|--------|
| g01 | smoke gate | all 5 forward/backward OK |
| g02 | autoencoder | ckpt `checkpoints/autoencoder_v1.pt` |
| g03 | dncnn | ckpt `checkpoints/dncnn_v1.pt` |
| g04 | unet | ckpt `checkpoints/unet_v1.pt` |
| g05 | mprnet | ckpt `checkpoints/mprnet_v1.pt` |
| g06 | restormer | ckpt `checkpoints/restormer_v1.pt` |
| g07 | compare | `runs/comparison.csv` |

Pairs can retrain their own model longer / on Colab and replace the checkpoint — just log it here.

---

## Model smoke / QA

| Model | Pair (owners) | Smoke | QA |
|-------|---------------|-------|-----|
| Autoencoder | Pranesh + Jayasuriya | yes | AGARAMUTHALVAN |
| DnCNN | Karishma + AGARAMUTHALVAN | yes | Jayasuriya |
| U-Net | Jaswanth + Karishma | yes | Jayasuriya |
| MPRNet-lite | Jaswanth + Pranesh | yes | AGARAMUTHALVAN |
| Restormer-lite | Pranesh + Ashwini | yes | both QAs |

---

## Comparison table (same frozen test — first CPU pass)

| Model | Params | PSNR | SSIM | ms/img | held-out PSNR |
|-------|--------|------|------|--------|---------------|
| Autoencoder | 258723 | 16.23 | 0.463 | 3.1 | 22.57 |
| DnCNN | 188803 | 21.84 | 0.837 | 29.3 | 20.26 |
| U-Net | 1925667 | 16.29 | 0.508 | 25.9 | 17.37 |
| MPRNet-lite | 22022 | 23.01 | 0.887 | 4.5 | 24.87 |
| Restormer-lite | 60467 | 22.55 | 0.884 | 10.2 | 24.26 |

**Short read:** MPRNet-lite best on this small run; Restormer close. U-Net weaker — likely needs more training time (bigger net). Numbers are coursework-scale, not SOTA.

---

## Day 10 — submission

- [ ] Report (everyone’s sections, own words)  
- [ ] One group notebook  
- [ ] Cover sheet = 100%  
- [x] DIV2K / academic use noted  
- [x] No secrets in repo  

---

## Cover sheet evidence (draft — agree % together)

| Member | Planned evidence | % |
|--------|------------------|---|
| Jaswanth Ram Sai Lanka | data lead help, U-Net + MPRNet pair, intro / coordination | TBD |
| Ashwini Balasubramanian | data trio, Restormer pair, refs | TBD |
| Pranesh Mohan | data trio, AE / MPRNet / Restormer pairs | TBD |
| Karishma RAMESH | U-Net + DnCNN pairs | TBD |
| AGARAMUTHALVAN PUVANASIGAMANI | QA, DnCNN, metrics | TBD |
| Jayasuriya Asirvatham | QA, Autoencoder, comparison write-up | TBD |
| **Total** | | **100** |