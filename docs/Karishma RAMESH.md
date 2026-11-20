# Your guide — Karishma RAMESH

Read [`README.md`](../README.md), then this personal guide. **Internal only.**

---

## Your role in one sentence

You are a **main model developer**: you co-build **U-Net** and **DnCNN** with Jaswanth and AGARAMUTHALVAN PUVANASIGAMANI, and you lead the **methodology / architecture** part of the report because you understand the five designs deeply.

---

## What we are building

**Blind all-in-one restoration:** one training setup should handle multiple damage types, but at test time we never say which damage is present.

You care about **how** each network is shaped (layers, skips, residuals) because that is **30 marks** on methodology.

---

## Five models — your focus

| Model | Your involvement |
|-------|------------------|
| Autoencoder | **Review** PRs (with Jaswanth) |
| **DnCNN** | **Build with AGARAMUTHALVAN PUVANASIGAMANI** |
| **U-Net** | **Build with Jaswanth Ram Sai Lanka** |
| MPRNet-lite | Review when asked; help training shell (workstream 6) |
| Restormer-lite | **Review** PRs (with Jaswanth) |

### DnCNN — simple theory

Input noisy image → CNN predicts **noise residual** → subtract from input → cleaner image. Classic and distinct from autoencoder bottleneck design.

### U-Net — simple theory

**Encoder** path loses resolution; **decoder** path restores it; **skip connections** copy high-resolution features from encoder to decoder so edges survive.

---

## Squad facts

### U-Net (with Jaswanth)

- **Folder:** `src/models/unet/`
- **Branch:** `model/unet`
- **QA:** Jayasuriya Asirvatham — send him builds early
- **Reviewers:** AGARAMUTHALVAN, Pranesh

### DnCNN (with AGARAMUTHALVAN PUVANASIGAMANI)

- **Folder:** `src/models/dncnn/`
- **Branch:** `model/dncnn`
- **QA:** Jayasuriya
- **Reviewers:** Jaswanth, Pranesh

**Tip:** AGARAMUTHALVAN is strong at testing — let him break your code on Day 2; fixing bugs then saves week 2.

---

## Your week — day by day

| Day | You |
|-----|-----|
| **1** | U-Net + DnCNN stubs with partners |
| **2** | Smoke both models; help review autoencoder if time |
| **3–6** | Training; join workstream 6 on shared training helper if useful |
| **7** | Pick best **validation** checkpoints for U-Net and DnCNN |
| **8** | Export **loss curves** to notebook |
| **9** | Write **methodology / five architectures** (student prose) |
| **10** | Help rerun notebook |

---

## How to implement (practical order)

### Day 1–2 U-Net minimum

1. Match input/output channels (RGB in, RGB out).
2. Encoder: 2–3 conv blocks + downsample.
3. Decoder: upsample + conv; **concat** skip tensors.
4. Smoke on 2–4 images.

### Day 1–2 DnCNN minimum

1. Stack of conv layers, residual output channel count = input channels.
2. Output = input − predicted noise (or input + residual per your chosen formulation — **document it**).
3. Same smoke tests.

### Training (Day 3+)

- Same loss across models if possible (fair comparison) — agree in standup.
- Log train **and** val loss every epoch → plots for report.

---

## What teammates do

| Person | Role |
|--------|------|
| Jaswanth | Your U-Net partner, lead, data, MPRNet |
| Pranesh | Data pipelines, other models — ask for loader bugs |
| Ashwini | Dataset docs, Restormer |
| AGARAMUTHALVAN | DnCNN partner + QA on other models |
| Jayasuriya | Tests your U-Net; QA DnCNN; writes comparison |

Attend **two** other squads’ PRs (Days 3–6) to learn Restormer/MPRNet ideas for methodology text.

---

## Report (Day 9) — your lead

- Describe **each** of the five architectures and **why** they are distinct.
- Mention lite variants honestly (educational scale).
- Link design choices to lecture topics (residuals, skips, attention) without padding.

---

## Glossary for your writing

| Term | Use in report |
|------|----------------|
| Blind | No degradation type/level given at inference |
| Compound degradation | Two corruptions applied |
| Held-out combination | dark+blur combo absent from train/val |

---

## Checklist

- [ ] U-Net QA sign-off from Jayasuriya  
- [ ] DnCNN QA from Jayasuriya  
- [ ] Curves saved for both models  
- [ ] Methodology outline started by Day 6  

**Also read:** [`CONTRIBUTING.md`](../CONTRIBUTING.md) · [`PROJECT.md`](../PROJECT.md)