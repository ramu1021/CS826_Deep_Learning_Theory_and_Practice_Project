# CS826 Group 10 — Project brief (module + scope)

**Internal planning only — not the assessed report.** Everything you submit must be **student-authored**.

## Title

**Blind All-in-One Image Restoration Under Single and Compound Degradations**

Compare **five** restoration architectures on synthetic **noise**, **blur**, and **low-light**, including a held-out **low-light + blur** compound. Models are **blind** (no degradation label at test time).

| # | Model | Note |
|---|--------|------|
| 1 | Convolutional Autoencoder | Baseline encoder–decoder |
| 2 | DnCNN-style residual CNN | Residual learning |
| 3 | U-Net | Skip connections |
| 4 | MPRNet-lite | Compact; not full paper scale |
| 5 | Restormer-lite | Compact; not full paper scale |

**Not core five:** Pix2Pix (optional), full diffusion/VAE/meta-learning (discussion only unless lecturer agrees).

**Day 2:** All five must smoke-test on Colab/local GPU. Shrink lite models or use fallback if OOM.

## What we are *not* claiming

Fair MSc **comparison + generalisation analysis**, not a new SOTA “all-in-one” paper.

## Coursework (verify on Myplace)

| Item | Spec |
|------|------|
| Architectures | ≥ **5 distinct** (not five configs of one net) |
| Report | **10–15 pages** + references |
| Abstract | **150–200 words** |
| Notebook | **One** Colab/Jupyter notebook |
| Cover sheet | **100%** total contribution |
| Deadline | **Week 11** |
| Marking | Methodology **30** + Results/comparison **30** |

## Data & licenses (you must verify)

| Dataset | Use |
|---------|-----|
| **DIV2K** | **Core** — [academic research](https://data.vision.ee.ethz.ch/cvl/DIV2K/); keep provenance record in [`docs/CHECKLISTS.md`](docs/CHECKLISTS.md) |
| GoPro | Optional sanity — **CC BY 4.0** (re-check source) |
| SIDD | Optional sanity — **MIT** (re-check source) |
| LOL | **Do not use** until license confirmed |
| Personal/sensitive data | **Forbidden** |

## Anti-leakage (non-negotiable)

1. Split image **IDs** before patches/corruptions.  
2. Fixed **seeds** for corruptions.  
3. **Low-light + blur** held-out pair → **never** in train/val.  
4. Checkpoints from **validation** only.  
5. **Same frozen test** for all five models.

## Metrics

PSNR, SSIM, runtime, parameter count, train/val curves, fixed qualitative examples, subgroup metrics; LPIPS optional.

## Generative AI (CS826)

No GenAI for submitted report, code, results, interpretation, or conclusions. Debugging **your** code with verification is OK.

## Extra PRD material

If the group has a longer DOCX/PDF plan, store the link in meeting notes or a shared Drive — not required for daily work. Day-to-day: [`README.md`](README.md) + [`CONTRIBUTING.md`](CONTRIBUTING.md).