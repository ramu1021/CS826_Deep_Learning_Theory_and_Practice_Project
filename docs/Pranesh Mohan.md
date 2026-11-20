# Your guide — Pranesh Mohan

Start with [`README.md`](../README.md), then read this. **Internal planning only.**

---

## Your role in one sentence

You are a **core builder and data engineer**: with Jaswanth and Ashwini you build the **corruption pipeline**, and you code **three models** in pairs — **Autoencoder**, **MPRNet-lite**, and **Restormer-lite**.

---

## Project in plain language

1. Start from **clean** DIV2K images.  
2. Create **paired** data: damaged image → clean target.  
3. Train five **different** network shapes on the **same** splits.  
4. Test fairly on a **frozen** test set including **dark + blurry** images the models never saw **together** in training.

Because you touch **data + many models**, always ask the data trio before changing file lists.

---

## Five models — your place in each

| Model | Your role |
|-------|-----------|
| **Autoencoder** | **Build with Jayasuriya** — good first model to implement |
| DnCNN | Reviewer on PRs (with Jaswanth) — learn their code |
| U-Net | Reviewer with AGARAMUTHALVAN — support if asked |
| **MPRNet-lite** | **Build with Jaswanth** |
| **Restormer-lite** | **Build with Ashwini** |

---

## Squad details

### Data trio (Jaswanth, Ashwini, **you**)

**You often lead:** Python code for noise, blur, low-light; generating manifests; loaders in `src/data/`.

**Steps:**

1. Implement corruptions with **numpy/PIL/torch** (team choice).
2. Use **one seed file** everyone documents.
3. Export CSV or JSON lists: `train.txt`, `val.txt`, `test.txt`.
4. Script a check: “does any train/val row contain both low-light AND blur?” → must be **zero**.

### Autoencoder + Jayasuriya Asirvatham

- **Path:** `src/models/autoencoder/`
- **Branch:** `model/autoencoder`
- **QA:** AGARAMUTHALVAN PUVANASIGAMANI
- **Review:** Karishma, Jaswanth

**Build steps (Day 1–2):**

1. Simple encoder: conv layers → smaller spatial size → bottleneck.
2. Decoder: upsample back to input size.
3. Loss: usually L1 or L2 between output and clean image.
4. Smoke: batch size 1–2 on small crops.

### MPRNet-lite + Jaswanth

- **Path:** `src/models/mprnet_lite/`
- **Branch:** `model/mprnet-lite`

Keep stages **few** and channels **small** for Day 2 gate.

### Restormer-lite + Ashwini

- **Path:** `src/models/restormer_lite/`
- **Branch:** `model/restormer-lite`

Pair program — explain blocks to Ashwini; she helps doc and report.

---

## Your week — day by day

| Day | Focus |
|-----|--------|
| **1** | Data corruption skeleton + autoencoder stub with Jayasuriya |
| **2** | Smoke: data loader + autoencoder; help MPRNet smoke with Jaswanth |
| **3** | Training on manifest v1.0 only |
| **4–6** | Rotate: MPRNet sessions, Restormer sessions, fix data bugs if any |
| **7** | Freeze checkpoints for your three models |
| **8** | Notebook: **implementation / pipeline** cells |
| **9** | Report: **implementation** section (your words) |
| **10** | Re-run one notebook section to prove reproducibility |

---

## How to code as a pair (not solo)

1. Agree input size (e.g. 128×128 patches) with data trio **once**.
2. Driver/navigator: swap every 30 minutes.
3. One PR per model feature when possible.
4. QA comment required before merge.

### Git branches you will use often

- `data/manifests` or `data/corruptions`
- `model/autoencoder`
- `model/mprnet-lite`
- `model/restormer-lite`

---

## What others do

| Person | Main work |
|--------|-----------|
| Jaswanth | Lead, data trio, U-Net, MPRNet partner, notebook glue |
| Ashwini | Provenance, Restormer partner, references |
| Karishma | U-Net, DnCNN builder |
| AGARAMUTHALVAN PUVANASIGAMANI | QA your autoencoder & MPRNet; builds DnCNN |
| Jayasuriya | Autoencoder partner; tests U-Net; comparison text |

When **AGARAMUTHALVAN** or **Jayasuriya** fails your model in QA, fix together — that counts as good methodology in the report.

---

## Report (Day 9)

**Lead:** Implementation and data pipeline — how corruptions were applied, loader design, training loop (high level).

---

## Learning topics worth a short evening read

- Convolutional encoder–decoder (for autoencoder + U-Net context).
- Residual learning idea (helps when reading DnCNN squad).
- What “blind” means in restoration papers (no degradation ID at test).

---

## Your checklist

- [ ] Corruption seeds written in CHECKLISTS  
- [ ] Autoencoder smoke passed with Jayasuriya  
- [ ] No train/val leak on held-out combo  
- [ ] Three model folders have code before Day 4  

**Also read:** [`CONTRIBUTING.md`](../CONTRIBUTING.md) · [`CHECKLISTS.md`](CHECKLISTS.md)