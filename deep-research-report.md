# Group 10 CS826 — Internal PRD and 10-Day Execution Playbook

> **Note:** Internal planning document only. It is **not** the assessed coursework report.

## Project direction

The project scope is **Blind All-in-One Image Restoration Under Single and Compound Degradations**: compare five distinct restoration architectures on three core degradation families — synthetic **noise**, **blur**, and **low-light** — while treating rain removal and degradation-aware conditioning as **stretch** work.

This scope fits the **10-day** execution window, the requirement for **at least five distinct** deep-learning approaches, and marking emphasis on **methodology** and **comparative results**.

The technical framing is evidence-based rather than novelty-driven. Prior work (e.g. AirNet, OneRestore, UniRestorer, FIT) already studies unknown or composite degradations. **Our MSc value** comes from a **controlled comparison** and **generalisation analysis**, not from claiming to invent all-in-one restoration.

---

## Recommended five-model set

| Model | Role in the comparison |
|-------|-------------------------|
| Convolutional Autoencoder | Simple bottleneck reconstruction baseline |
| DnCNN-style residual CNN | Classic residual denoising/restoration CNN |
| U-Net restorer | Multi-scale CNN with skip connections |
| MPRNet-lite | Compact multi-stage + attention-inspired design |
| Restormer-lite | Compact efficient-transformer restorer |

This progression runs from simple reconstruction → residual CNN → U-Net → progressive stages → transformer attention.

**Pix2Pix** is **optional**, not one of the core five: conditional GAN training often uses a U-Net generator, which blurs the “five distinct architectures” rule. Confirm borderline cases with the lecturer.

---

## Data and experimental design

**Core data:** DIV2K clean images → controlled **paired synthetic** degradations.

- DIV2K is for **academic research**; image copyrights remain with owners.
- **GoPro** (CC BY 4.0) and **SIDD** (MIT) — optional external sanity checks only.
- **LOL** — **do not use** until exact license terms are confirmed from a primary source.

**Four scientifically distinct test settings:**

1. Blind **single-degradation** restoration  
2. **Seen** compound degradation  
3. One truly **held-out** compound combination (**low-light + blur**)  
4. (If feasible) held-out **severity**  

Do **not** describe a held-out **combination** as an “unseen degradation **type**” if the individual types were seen during training.

**Integrity:** Split identities before patches; freeze seeds; keep the held-out pair out of train/val; shared frozen test benchmark for all models.

---

## Team and ten-day execution plan

Collaboration uses **overlapping pairs/trios**, not solo silos.

| Area | Members |
|------|---------|
| Data pipeline | Jaswanth Ram Sai Lanka, Ashwini Balasubramanian, Pranesh Mohan |
| U-Net (pair) | Jaswanth Ram Sai Lanka, Karishma RAMESH |
| Review, evaluation, QA from Day 1 | AGARAMUTHALVAN PUVANASIGAMANI, Jayasuriya Asirvatham |

Each model is built by one pair and reviewed by another. See the full PRD for rotation, RACI-lite, handoffs, and merge protocol.

**Day 2 — hard gate:** shape test, forward/backward, short smoke run for **all five**. If MPRNet-lite or Restormer-lite exceed Colab limits, shrink or use the documented **fallback** immediately (GPU type, runtime, and quotas are not guaranteed on Colab).

| Phase | Days | Activity |
|-------|------|----------|
| Setup + gate | 1–2 | Data contract, stubs, feasibility |
| Training | 3–7 | Experiment matrix; **freeze training** by Day 7 |
| Analysis | 8 | Metrics, plots, **one** consolidated notebook |
| Writing | 9 | Student-authored report assembly |
| QA buffer | 10 | Reproducibility, compliance, submission |

---

## Coursework compliance

| Item | Spec |
|------|------|
| Report | 10–15 pages including references |
| Abstract | 150–200 words |
| Notebook | Single Colab/Jupyter notebook |
| Cover sheet | Contribution % summing to 100% |
| Deadline | **Week 11** — verify exact date on Myplace |

**Marking:** Methodology (30) + Results/comparative study (30) = 60 marks combined — prioritize fair experiments, curves, metrics, and honest analysis over “winner picking.”

**Generative AI policy:** Do not use GenAI for submitted report, code, results, interpretations, or conclusions. Debugging existing student code with verification is permitted. This playbook does not override module policy.

---

## What the full PRD contains (reference)

Glossary, scope, research questions, model-selection rationale, concept map (transfer learning, VAE/GAN/diffusion, attention, transformers, etc.), dataset licensing decisions, leakage-safe pipeline, experiment matrix, metrics, notebook layout, daily milestones, acceptance criteria, fallback strategy, risk register, coursework checklist, literature links, and a one-page decision sheet for the first group meeting.

For a readable team entry point, see the repository [`README.md`](README.md).