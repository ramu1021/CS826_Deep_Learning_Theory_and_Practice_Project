# Your guide — Ashwini Balasubramanian

Read the team [`README.md`](../README.md) first, then this file. **Internal only** — not for the assessed report.

---

## Your role in one sentence

You are the group’s **data and references person**: with Jaswanth and Pranesh you make sure the dataset is **legal, documented, and leak-free**, and you co-build **Restormer-lite** with Pranesh while leading **related work and dataset** writing on the report.

---

## What the project is (for you)

We use **DIV2K** clean images, create **synthetic** blurry/noisy/dark versions, and train five networks to recover the clean image **without** telling the network the damage type.

Your strength fits **dataset provenance** (who owns the data, can we use it for MSc?), **organising splits**, and **turning results into clear report text with proper references**.

---

## Five models — what each is (so you are not lost in meetings)

| Model | One-line explanation |
|-------|---------------------|
| Autoencoder | Compress then reconstruct — simplest baseline |
| DnCNN | Learns to predict noise and remove it |
| U-Net | Popular restoration shape with skip connections |
| MPRNet-lite | Several refinement stages (small version) |
| **Restormer-lite** | Uses attention (transformer idea) — **you help build this** |

You do **not** need to be the strongest coder on every model — on Restormer you work **with Pranesh** and learn step by step.

---

## Your squads

### Data trio — Jaswanth, **you**, Pranesh

**Your special leads:**

1. **License & provenance** — read DIV2K terms; fill the provenance table in [`CHECKLISTS.md`](CHECKLISTS.md) (download date, who verified).
2. **Documentation** — write short notes so the report dataset section is accurate.
3. **LOL dataset:** **do not use** until the group finds a clear license (PROJECT rule).

**Shared trio tasks (all three):**

- Split train / val / test **image IDs** first.
- Confirm **low-light + blur together** is **only** in test, not train/val.
- Version manifests: **v0.1** (Day 1–2 smoke), **v1.0** (Day 3 freeze).

**How to work:** trio calls; every change to `src/data/` goes through a PR all three acknowledge.

### Restormer-lite — with Pranesh Mohan

- **Folder:** `src/models/restormer_lite/`
- **Branch:** `model/restormer-lite`
- **QA:** AGARAMUTHALVAN PUVANASIGAMANI and Jayasuriya Asirvatham
- **Reviewers:** Karishma RAMESH, Jaswanth

**Restormer-lite simply:** the network looks at **relationships** between image regions (attention) to fix damage — we use a **lite** size for Colab.

**Your job in the pair:** follow Pranesh on coding sessions, document hyperparameters, test that you can explain what each major block does in **your own words** for the report.

---

## Your week — day by day

| Day | What **you** should do |
|-----|-------------------------|
| **1** | With trio: start provenance in CHECKLISTS; read DIV2K license. |
| **2** | Sign off license row; help audit manifests for held-out combo. Review MPRNet PR (you are on review pair). |
| **3** | Manifest v1.0 frozen — no solo edits after this. |
| **4–7** | Regular Restormer pair sessions with Pranesh; bibliography for related papers. |
| **8** | Add notebook cells: **dataset + how corruptions were made**. |
| **9** | Draft **related work**, **dataset**, **references**; help **cover sheet %** with evidence. |
| **10** | Check report mentions DIV2K permission correctly. |

---

## How to do your tasks (simple steps)

### Provenance record

1. Open [`CHECKLISTS.md`](CHECKLISTS.md) → Dataset provenance section.
2. Record URL, date, who verified (your name).
3. If group uses GoPro/SIDD optionally, re-check license on official pages — do not trust second-hand notes only.

### Learning Restormer while building

1. With Pranesh, draw a box diagram of input → output on paper.
2. After each PR, write 3 bullets: what changed, why, what metric to watch.
3. Attend **two** other squads’ PR reviews (Days 3–6) — CONTRIBUTING rule — to learn.

### Report references

1. Start a shared reference list (Zotero/Word) early.
2. Cite papers for **each** architecture you use (Autoencoder, DnCNN, U-Net, MPRNet, Restormer) — even short MSc reports need honest citations.
3. Never copy GenAI text into the submission.

---

## What teammates do (so you know who to ask)

| Person | They mainly… | You ask them when… |
|--------|----------------|-------------------|
| **Jaswanth** | Lead, U-Net, MPRNet, data glue | Manifest policy, notebook structure |
| **Pranesh** | Data code, Autoencoder, MPRNet, **Restormer pair** | Implementation details, training bugs |
| **Karishma** | U-Net, DnCNN, methodology | Architecture explanations |
| **AGARAMUTHALVAN PUVANASIGAMANI** | QA, metrics | Restormer fails tests |
| **Jayasuriya** | U-Net QA, comparison | Held-out test interpretation |

---

## Report (Day 9) — your lead sections

- Related work (restoration, all-in-one blind setting).
- Dataset: DIV2K, synthetic degradations, splits, license.
- Help coordinate cover sheet with evidence from your PRs and report parts.

---

## Metrics (you should understand, not derive)

- **PSNR** — higher often means closer pixels to clean image.
- **SSIM** — higher often means structure (edges) preserved.
- Group will fill tables in CHECKLISTS after Day 7 — your job is **accurate description**, not winning every metric.

---

## Quick checklist for you

- [ ] DIV2K provenance filled  
- [ ] Trio signed manifest v1.0  
- [ ] Restormer branch active with Pranesh  
- [ ] References started before Day 5  

**Also read:** [`CONTRIBUTING.md`](../CONTRIBUTING.md) · [`PROJECT.md`](../PROJECT.md)