# Your guide — Jayasuriya Asirvatham

Read [`README.md`](../README.md), then this file. **Internal only — not for submission.**

---

## Your role in one sentence

You connect **logic, testing, and story**: you **QA-test U-Net** (Jaswanth + Karishma), **build Autoencoder** with Pranesh, and you lead the **comparison and discussion** in the report — especially the **held-out dark + blur** results.

---

## Project idea (how you should think about it)

We ask: *If we train on several damage types, which network design generalises best when a **new combination** of damages appears at test time?*

That is why **low-light + blur together** is kept out of training — it is the fairest test of “all-in-one” behaviour.

Your comparison writing should explain **what we tested**, **what we saw**, and **why** — not just “model A won.”

---

## Five models — your role on each

| Model | You |
|-------|-----|
| **Autoencoder** | **Build with Pranesh Mohan** |
| DnCNN | **QA lead** — test Karishma + AGARAMUTHALVAN |
| **U-Net** | **QA lead** — test Jaswanth + Karishma (from Day 1) |
| MPRNet-lite | **Review** PRs with Ashwini |
| Restormer-lite | **QA** with AGARAMUTHALVAN |

---

## U-Net QA (your main testing job)

**Builders:** Jaswanth Ram Sai Lanka, Karishma RAMESH  
**Branch:** `model/unet`

**What “QA” means for you:**

1. Stay in touch from **Day 1** — do not wait until Day 9.
2. Every time they open a PR, run smoke tests (see AGARAMUTHALVAN’s guide — same steps).
3. Save **2–3 fixed images** for qualitative before/after — same images for all models later.
4. If output is blurry mush or unchanged, report **with batch info** so they can debug.

You are **not** failing them — you are protecting the group’s marks.

---

## Autoencoder build (with Pranesh)

- **Folder:** `src/models/autoencoder/`
- **Branch:** `model/autoencoder`
- **QA after you build:** AGARAMUTHALVAN PUVANASIGAMANI

**Good split with Pranesh:**

- Pranesh: more code / training loop.
- You: logic checks, shapes, writing clear comments, explaining blocks for your own learning.

**Autoencoder idea:** encode to bottleneck → decode — simplest restoration baseline.

---

## Data collection (Days 1–2)

Help the **data trio** with:

- Download organisation (folders, naming).
- Optional: list paths for GoPro/SIDD **only if** group decides to use them — verify license first.
- Do **not** add LOL without written license approval.

You + AGARAMUTHALVAN audit manifests on **Day 2** for held-out leakage.

---

## Workstream 6 — comparison (with AGARAMUTHALVAN)

- Subgroup metrics: noise-only, blur-only, low-light-only, seen compounds, **held-out dark+blur**.
- Day 8: draft interpretation bullets → Day 9 report.

**Questions your discussion should answer (if data supports it):**

- Which architecture is best on **average**?
- Which fails on **compound** tests?
- Did anyone overfit (train great, val poor)? point to curves.

---

## Your week — day by day

| Day | You |
|-----|-----|
| **1–2** | Autoencoder with Pranesh; start U-Net QA; help data listing |
| **2** | Sign U-Net + DnCNN QA logs; leakage audit |
| **3–7** | Keep testing U-Net; QA DnCNN; notes for comparison |
| **8** | Held-out compound analysis + qualitative figure picks |
| **9** | **Comparison & discussion** (your words) |
| **10** | Joint QA sign-off with AGARAMUTHALVAN |

---

## How to write comparison (Day 9 tips)

1. Start from the **table** AGARAMUTHALVAN verified — never invent numbers.
2. One paragraph per model family: strength / weakness **on our benchmark**.
3. One paragraph on **held-out dark+blur** — this is your distinctive experiment.
4. Mention **limitations** (lite models, short training, Colab GPU) — markers respect honesty.

---

## What others do

| Person | Main job |
|--------|----------|
| Jaswanth | Lead; U-Net partner; notebook glue |
| Ashwini | Data provenance; Restormer with Pranesh |
| Pranesh | Data + autoencoder partner + more models |
| Karishma | U-Net partner; DnCNN |
| AGARAMUTHALVAN | DnCNN; metrics; results QA |

Ask **Karishma** methodology questions; ask **Ashwini** for citation format.

---

## Git branches you use

- `model/autoencoder` (build)
- Review on `model/unet` (read/test)
- Comments on `model/dncnn` QA

---

## Checklist

- [ ] U-Net has continuous QA notes  
- [ ] Autoencoder smoke with Pranesh done Day 2  
- [ ] Fixed qualitative image IDs chosen  
- [ ] Comparison outline by Day 8  

**Also read:** [`CONTRIBUTING.md`](../CONTRIBUTING.md) · [`CHECKLISTS.md`](CHECKLISTS.md)