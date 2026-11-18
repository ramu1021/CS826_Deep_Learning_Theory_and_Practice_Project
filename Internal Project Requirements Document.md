# Group 10 CS826 — Internal Project Requirements Document

> **Note:** Internal planning / **not** the assessed report. Assessed deliverables remain **student-produced**.

## Download the finalized PRD

The complete internal project-head / client-style PRD has been prepared as a **DOCX** (with PDF export). This markdown file is a **summary** of what was finalized; operational templates live in the full document.

---

## What has been finalized

### Project title and experiment

**Blind All-in-One Image Restoration Under Single and Compound Degradations**

Central experiment: a controlled comparison of five architecture families:

1. Convolutional Autoencoder  
2. DnCNN-style residual CNN  
3. U-Net restorer  
4. MPRNet-lite  
5. Restormer-lite  

Subject to the **Day-2 distinctness** and **compute-feasibility** gate.

MPRNet-lite and Restormer-lite are **educational compact adaptations** — not claims of full paper reproduction. MPRNet emphasizes progressive multi-stage restoration, supervised attention, and cross-stage feature exchange. Restormer targets efficient transformer-based high-resolution restoration.

### Benchmark scope

**Core degradations:** noise, blur, synthetic low-light (not rain in core scope).

| Evaluation bucket | Description |
|-------------------|-------------|
| Single degradation | One corruption type per sample |
| Seen compound | Combinations represented in train/val |
| Held-out compound | **Low-light + blur** — excluded from train/val |
| Inference | **Blind** — no degradation labels or oracle selectors |

Aligned with all-in-one restoration literature (AirNet, PromptIR, OneRestore, UniRestorer, etc.) at a **student comparison** level.

### Concepts evaluated (without forcing every lecture topic into the main matrix)

The PRD maps coursework concepts — GANs/Pix2Pix, VAEs, diffusion, transfer learning, meta-learning, supervised vs unsupervised, encoder-decoders, residuals, skips, attention, transformers — to **design choices and report discussion**.

- **Pix2Pix:** outside core five (conditional GAN + U-Net generator overlap).  
- **VAE, diffusion, meta-learning:** high complexity; not required for the primary five-model comparison.

---

## Execution plan and team structure

### Milestones (Day 1–10)

| Milestone | Day |
|-----------|-----|
| Feasibility / lecturer gate | **2** |
| Training freeze | **7** |
| Analysis + one-notebook consolidation | **8** |
| Student-authored report assembly | **9** |
| QA / submission buffer | **10** |

Schedule uses **Day N** labels — not fixed calendar dates or assumed GPU tiers.

### Collaboration model

- **Data trio:** Jaswanth Ram Sai Lanka, Ashwini Balasubramanian, Pranesh Mohan  
- **U-Net pair:** Jaswanth Ram Sai Lanka, Karishma RAMESH  
- **Review / test / QA from start:** AGARAMUTHALVAN PUVANASIGAMANI, Jayasuriya Asirvatham  

Also includes: five model-building groups, rotating reviewer pairs, RACI-lite matrix, handoff rules, merge protocol, **15-minute daily sync**, escalation rules, contribution-evidence controls, shared-learning mechanism.

### Coursework controls (CS826)

| Requirement | Detail |
|-------------|--------|
| Architectures | ≥ **5 distinct** algorithms (not 5 configs of one model) |
| Report | **10–15 pages** including references |
| Abstract | **150–200 words** |
| Notebook | **Single** Colab/Jupyter notebook |
| Cover sheet | Contribution **%** totaling **100%** |
| Deadline | **Week 11** — confirm on Myplace |

**Marking focus:** Methodology (**30**) + Results and comparative study (**30**) — dataset prep, justified models, controlled experiments, metrics, curves, meaningful comparison and analysis.

---

## Data, evaluation, and integrity controls

### Datasets

| Dataset | Role |
|---------|------|
| **DIV2K** (clean HR) | **Core** — synthetic paired benchmark; academic research only; retain provenance/license record |
| GoPro_Large | Optional sanity check (CC BY 4.0) |
| SIDD | Optional sanity check (MIT) |
| LOL | **HOLD** — verify license before any use |

### Metrics

PSNR, SSIM, runtime, parameter count, training/validation curves, fixed qualitative examples, subgroup-level metrics; **LPIPS** optional.

### Anti-leakage procedure

1. Split clean **image identities** before patches/corruptions.  
2. Freeze corruption **seeds**.  
3. Forbid held-out **low-light + blur** in train and validation manifests.  
4. Select checkpoints on **validation** only.  
5. Use the **same frozen test benchmark** for all five models.

### Generative AI

Current written CS826 policy: GenAI must **not** generate submitted report, implementation code, results, interpretations, or research conclusions. Debugging student-written code is permitted subject to student verification. This document is labeled **internal planning** throughout.

---

## Document verification (full PRD package)

The DOCX includes document control, structured tables, acceptance criteria, risk register, decision log, model/experiment matrices, architecture workflow, traceability matrix, and templates.

Visual QA: **24 rendered pages** — no clipping, overlapping tables, broken headers/footers, or missing pages observed in PDF export review.

### Appendices (blank templates — no fabricated results)

- Daily status update  
- Experiment log  
- Model run card  
- Model comparison table  
- Dataset provenance / license record  
- QA sign-off  
- Final submission checklist  

---

## Related files in this repository

- [`README.md`](README.md) — team onboarding (beginner-friendly)  
- [`deep-research-report.md`](deep-research-report.md) — condensed 10-day playbook  
- [`CONTRIBUTING.md`](CONTRIBUTING.md) — merge protocol and ownership table  
- [`docs/README.md`](docs/README.md) — PRD link slot + [`docs/templates/`](docs/templates/) (appendix templates in markdown)  