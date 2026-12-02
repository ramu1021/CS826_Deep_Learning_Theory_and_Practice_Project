# Copy-paste checklists (one file)

Use during the 10 days. **Do not** invent results — fill as you go.

---

## Daily standup (15 min)

- **Yesterday:** set up manifest v0.1, U-Net and MPRNet smoke on laptop (CPU)
- **Today:** push code, tell Karishma/Pranesh to pull; wait on DIV2K unzip from Ashwini
- **Blockers:** DIV2K zip not on my machine yet — still on random patches (fine for smoke)
- **Manifest version:** v1.0 copied from v0.1 (trio will grow ID lists later)
- Held-out low-light+blur out of train/val: **Yes** (audit script)

---

## Meeting #1 decisions

- [x] Five architectures OK with lecturer (lite variants)  
- [x] Train/val/test split ratio — **70 / 15 / 15**  
- [x] Colab vs local — **both** (I use local for now, Colab if GPU needed)  
- [x] Squad assignment OK  
- [ ] Week 11 deadline on Myplace *(check with lecturer)*

---

## Dataset provenance (DIV2K)

| Field | Value |
|-------|-------|
| Source | https://data.vision.ee.ethz.ch/cvl/DIV2K/ |
| Download date | pending — Ashwini leading download, academic use only |
| Verified by | me + Ashwini + Pranesh (when zip is here) |
| Manifest version | **v0.1** smoke, **v1.0** frozen copy in repo |
| Seeds | **82610 / 82611 / 82612 / 82613** in `src/data/config.py` |
| Split ratio | 70% / 15% / 15% |
| Optional GoPro/SIDD | No |

**Integrity:** split image IDs first · same seeds · low_light+blur only in test jsonl row `te_004`

---

## Experiment log

**Run j01 · 2026-12-02 · U-Net · main · seed 82610 · manifest v1.0 · no ckpt · smoke OK on CPU**

**Run j02 · 2026-12-02 · MPRNet-lite · main · seed 82610 · manifest v1.0 · no ckpt · smoke OK**

**Run j03 · 2026-12-02 · U-Net · train_lite 5 ep · val PSNR 11.04 · ckpt `checkpoints/jaswanth_unet_v1.pt` (synthetic patches)**

**Run j04 · 2026-12-02 · MPRNet-lite · same · val PSNR 14.05 · `checkpoints/jaswanth_mprnet_v1.pt`**

---

## Model smoke / run (Day 2+)

| Model | Forward | Backward | Short train | Notes |
|-------|---------|----------|-------------|-------|
| U-Net | yes | yes | yes | `python -m src.train.smoke unet` |
| MPRNet-lite | yes | yes | yes | `python -m src.train.smoke mprnet` |

**QA sign-off:** waiting on Jayasuriya (U-Net) and AGARAMUTHALVAN (MPRNet) on GitHub PR — I ran it locally first.

**Gate chair:** `python -m src.train.smoke gate` passed on my laptop (all 5 models + audit).

---

## Comparison table (after Day 7, same frozen test)

| Model | Params | PSNR | SSIM | ms/img |
|-------|--------|------|------|--------|
| U-Net | TBD | | | |
| MPRNet-lite | TBD | | | |

---

## Day 10 — submission

- [ ] Report 10–15 pp · abstract 150–200 words *(write yourself — no GenAI text)*  
- [ ] One notebook runs end-to-end  
- [ ] Cover sheet = 100%  
- [ ] DIV2K/license mentioned  
- [ ] No secrets in repo/notebook  

---

## Cover sheet evidence (Day 9)

| Member | Evidence (PRs / sections) | % |
|--------|---------------------------|---|
| Jaswanth Ram Sai Lanka | data manifests + audit, U-Net + MPRNet-lite code, smoke/gate, intro draft bullets, checklist | TBD with group |
| Ashwini Balasubramanian | | |
| Pranesh Mohan | | |
| Karishma RAMESH | | |
| AGARAMUTHALVAN PUVANASIGAMANI | | |
| Jayasuriya Asirvatham | | |
| **Total** | | **100** |