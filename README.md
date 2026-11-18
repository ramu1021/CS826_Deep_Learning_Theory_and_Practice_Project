# CS826 Group 10 — Blind All-in-One Image Restoration

**Module:** CS826 Deep Learning Theory and Practice  
**Team size:** 6 students  
**Status:** Internal planning repo (not the assessed report)

This repository holds the **shared plan** for our coursework project. Everyone on the team should read this page first, even if you have never worked on image restoration or deep learning before.

---

## What are we trying to do? (Plain English)

**Goal:** Train and compare **five different neural networks** that take a **damaged photo** and try to output a **cleaner version** — without being told *what kind* of damage happened.

| Idea | Meaning |
|------|---------|
| **Image restoration** | Fix problems in images (noise, blur, darkness) using a model. |
| **Blind restoration** | At test time we do **not** give the model a label like “this is blurry” or “this is noisy.” |
| **All-in-one** | One model family should cope with **several** degradation types, not only one specialist task. |
| **Compound degradation** | More than one problem at once (e.g. dark **and** blurry). |

We are **not** claiming to beat state-of-the-art papers. Our value is a **fair, documented comparison** of five architectures on a **controlled synthetic benchmark**, plus analysis of how well they generalize — especially to a **held-out** compound case: **low-light + blur**.

---

## The five models (your “five distinct algorithms”)

Coursework requires **at least five distinct** deep learning architectures (five hyperparameter sweeps of one model do **not** count).

| # | Model | Beginner mental model |
|---|--------|------------------------|
| 1 | **Convolutional Autoencoder** | Squeeze the image through a narrow “bottleneck,” then reconstruct. |
| 2 | **DnCNN-style residual CNN** | Predict the **noise/damage** to subtract from the input (residual learning). |
| 3 | **U-Net restorer** | Encoder–decoder with **skip connections** so fine details are preserved. |
| 4 | **MPRNet-lite** | **Compact** multi-stage restoration inspired by MPRNet (progressive stages + attention ideas). |
| 5 | **Restormer-lite** | **Compact** transformer-style restorer for high-res tasks (efficient attention). |

**Important:** `MPRNet-lite` and `Restormer-lite` are **education-sized** versions for Colab-style compute — not full paper reproductions.

**Not in the core five:** Pix2Pix / conditional GAN (optional only — often overlaps U-Net architecturally). VAE, full diffusion, and meta-learning are discussed in planning but are **out of scope** for the main experiment unless the lecturer agrees otherwise.

**Day 2 gate:** All five must pass shape check, forward/backward pass, and a short smoke train. If lite models are too heavy, use the **fallback** in the full PRD (shrink or swap per decision log).

---

## Degradations we use

**In scope (core benchmark):**

- Synthetic **noise**
- **Blur**
- Synthetic **low-light**

**Evaluation splits (conceptual):**

1. Single degradation (one problem at a time)  
2. **Seen** compound degradations (combinations used in training/validation)  
3. **Held-out** compound: **low-light + blur** — must **never** appear in train/val manifests  
4. (Stretch) held-out severity levels if time allows  

**Out of scope for core project:** rain removal; degradation-aware “oracle” selectors at inference.

**Stretch / optional sanity datasets (not core train):** GoPro (blur, CC BY 4.0), SIDD (denoise, MIT). **LOL dataset: HOLD** until license is verified in writing.

---

## Data pipeline (everyone should understand this)

1. **Source:** [DIV2K](https://data.vision.ee.ethz.ch/cvl/DIV2K/) clean high-resolution images — **academic research use**; copyrights stay with image owners. Keep a **provenance/license record** in the repo or notebook.  
2. **Synthetic pairs:** From clean images, apply controlled corruptions with **fixed random seeds** for reproducibility.  
3. **Anti-leakage rules (non-negotiable):**  
   - Split **image identities** before creating patches or corruptions.  
   - Freeze corruption seeds.  
   - **Exclude** the low-light + blur held-out combo from training and validation.  
   - Pick checkpoints using **validation** only; run the **same frozen test set** for all five models.

---

## How we measure success

| Metric | What it tells you |
|--------|-------------------|
| **PSNR** | Pixel-level similarity (higher is usually better). |
| **SSIM** | Structural similarity (edges, patterns). |
| **Runtime / params** | Practical cost on Colab GPU. |
| **Train/val curves** | Overfitting, stability, fairness of training. |
| **Fixed qualitative examples** | Visual comparison on the same images. |
| **Subgroup metrics** | Performance per degradation type / compound group. |
| **LPIPS** (optional) | Learned perceptual similarity. |

Marking puts heavy weight on **methodology (30)** and **results/comparative study (30)** — not on “we picked the highest number.” Document **failures**, controls, and **why** conclusions follow from evidence.

---

## Team roles (starting point — see PRD for full RACI)

Names match the internal PRD; adjust in sync if roles shift.

| Members | Primary focus |
|---------|----------------|
| **Jaswanth Ram Sai Lanka**, **Ashwini Balasubramanian**, **Pranesh Mohan** | **Data trio** — DIV2K, splits, synthetic degradations, manifests, leakage checks |
| **Jaswanth Ram Sai Lanka** + **Karishma RAMESH** | **U-Net** implementation |
| **AGARAMUTHALVAN PUVANASIGAMANI**, **Jayasuriya Asirvatham** | Testing, comparison, methodology evidence, QA / review from **Day 1** (not last-minute) |
| Remaining model pairs | Per PRD rotation: each architecture owned by a **pair**, reviewed by another **pair** |

**Ways of working:** 15-minute daily sync, documented handoffs, merge protocol, contribution evidence for the cover sheet (percentages must sum to **100%**).

---

## 10-day execution timeline

| Day | Focus |
|-----|--------|
| **1** | Repo setup, data contract, model stubs, experiment matrix agreed |
| **2** | **Feasibility gate** — all models smoke-tested; lecturer/distinctness check |
| **3–7** | Training + controlled experiment matrix (**training freeze** by Day 7) |
| **8** | Analysis + **one consolidated** Jupyter/Colab notebook |
| **9** | **Student-authored** report draft (template), abstract, figures/tables |
| **10** | Reproducibility QA, coursework checklist, submission buffer |

**Deadline:** Week 11 — confirm exact date on **Myplace**.

---

## Coursework deliverables (assessed — student-produced)

| Deliverable | Requirement |
|-------------|-------------|
| Academic report | **10–15 pages** including references; **150–200 word** abstract; use supplied template |
| Notebook | **Single** Colab/Jupyter notebook |
| Cover sheet | Contribution **%** totaling **100%** |
| This GitHub plan | **Internal only** — helps coordination; does **not** replace your report |

---

## Academic integrity and generative AI

Per current CS826 written policy (verify on Myplace if updated):

- **Do not** use generative AI to produce submitted **report text**, **implementation code**, **results**, **interpretations**, or **conclusions**.
- **Allowed (with your verification):** debugging help on code you wrote, explaining errors.

Treat files labeled **internal planning** as coordination aids only.

---

## Repository guide

```
CS826_Deep_Learning_Theory_and_Practice_Project/
├── README.md                 ← start here
├── CONTRIBUTING.md           ← branches, PRs, model ownership table
├── deep-research-report.md   ← 10-day playbook
├── Internal Project Requirements Document.md
├── requirements.txt          ← pin after Day 1 env sync
├── docs/
│   ├── README.md             ← PRD link + template index
│   └── templates/            ← daily log, QA, provenance, etc.
├── src/
│   ├── data/   models/   train/   eval/
├── notebooks/                ← single assessed notebook (Day 8)
└── LICENSE
```

| File | Purpose |
|------|---------|
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How we merge code safely |
| [`docs/README.md`](docs/README.md) | Paste **DOCX/PDF PRD link** + template list |
| [`docs/templates/`](docs/templates/) | Blank operational forms (no fake results) |

The full **24-page PRD (DOCX/PDF)** with diagrams may stay on OneDrive — add the shared link in [`docs/README.md`](docs/README.md) at meeting #1.

---

## Glossary (quick reference)

| Term | Meaning |
|------|---------|
| **Degradation** | The corruption applied to a clean image (noise, blur, low-light). |
| **Paired data** | Input (degraded) + target (clean or pseudo-clean) for supervised training. |
| **Encoder / decoder** | Network that compresses then expands spatial resolution (U-Net adds skips). |
| **Residual learning** | Predict the corruption residual instead of the full clean image. |
| **Attention** | Lets the model weigh important regions or features (MPRNet / Restormer ideas). |
| **Held-out combination** | A compound degradation **not** seen in training — not the same as a wholly new degradation *type* if components were seen separately. |

---

## First steps for new teammates

1. Read this README end-to-end.  
2. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and fill the **model ownership** table on Day 1.  
3. Skim [`deep-research-report.md`](deep-research-report.md) for the day-by-day plan.  
4. Open [`Internal Project Requirements Document.md`](Internal%20Project%20Requirements%20Document.md) for dataset rules and submission checklist details.  
5. Join the data trio’s channel for **split + seed** decisions before training anything.  
6. Install nothing locally until the group agrees on **Colab vs local**; assume **variable GPU** on Colab.  
7. Before Day 2, your model pair should run: `forward` → `backward` → ~few steps on a tiny batch.

---

## Questions to resolve in meeting #1

- Lecturer sign-off on five architectures (especially lite variants vs full papers).  
- Exact Week 11 submission time on Myplace.  
- Where the authoritative PRD DOCX/PDF and experiment templates live.  
- Fallback if Restormer-lite/MPRNet-lite fail Day 2 smoke tests.  
- LOL / any extra dataset — only after license confirmation.

---

*Group 10 — CS826 — Blind All-in-One Image Restoration Under Single and Compound Degradations*