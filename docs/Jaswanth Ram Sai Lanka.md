# Your guide — Jaswanth Ram Sai Lanka

Read this after the team [`README.md`](../README.md). It is **for you only** (internal — do not paste into the assessed report).

---

## Your role in one sentence

you help the group stay on track, co-build **U-Net** and **MPRNet-lite**, and lead the **data trio** with Ashwini and Pranesh so everyone trains on fair, leak-free data.

---

## What the whole project is (simple)

We take **clean photos** from DIV2K, artificially **damage** them (noise, blur, or dark), and train neural networks to **fix** them. At test time the network does **not** get a label like “this is blurry” — that is **blind** restoration.

We compare **five different network designs**. The marker cares about **fair comparison** and **clear methodology**, not who gets the highest PSNR number.

The hardest rule: **low-light + blur together** must appear only in the **final test**, never in training or validation. You must guard this as lead.

---

## The five models (you should know all five)

| Model | Simple idea | Your involvement |
|-------|-------------|------------------|
| Autoencoder | Squeeze image → small code → expand back | Review PRs |
| DnCNN | Predict “dirt” and subtract it | Review PRs |
| **U-Net** | Down-up paths + **skip connections** | **You build with Karishma** |
| **MPRNet-lite** | Few stages, one after another (small version) | **You build with Pranesh** |
| Restormer-lite | Attention-based (small version) | Review when needed |

**Lite** = smaller so Colab GPU can run it — not copying full research papers.

---

## Your squads

### 1) Data trio (with Ashwini + Pranesh)

You share **one job**: prepare data **once** for everyone.

**What the trio does:**

1. Download DIV2K only for **academic research** (see [DIV2K site](https://data.vision.ee.ethz.ch/cvl/DIV2K/)).
2. Split **which image IDs** go to train / val / test **before** cropping or corrupting.
3. Apply noise, blur, low-light with **fixed random seeds** (write seeds in [`CHECKLISTS.md`](CHECKLISTS.md)).
4. Build file lists (manifests) in `src/data/manifests/`.
5. **Double-check** that **low-light + blur** is **not** in train or val lists.

**How to work:** use video call or shared screen; **no one** changes manifests alone after Day 3 without a trio PR.

### 2) U-Net (with Karishma RAMESH)

- **Folder:** `src/models/unet/`
- **Branch:** `model/unet`
- **QA tester:** Jayasuriya Asirvatham (he tests while you build — that is normal)
- **Reviewers before merge:** AGARAMUTHALVAN PUVANASIGAMANI, Pranesh Mohan

**U-Net in plain words:** encode (shrink) the image, decode (grow) it, but **copy** fine details from the encoder via **skip connections** so edges are not lost.

### 3) MPRNet-lite (with Pranesh Mohan)

- **Folder:** `src/models/mprnet_lite/`
- **Branch:** `model/mprnet-lite`
- **QA:** AGARAMUTHALVAN PUVANASIGAMANI
- **Reviewers:** Jayasuriya, Ashwini

**MPRNet-lite in plain words:** restore in **stages** — each stage refines the image a bit (we use a **small** version for time/GPU).

### 4) Everyone — notebook & metrics (Day 8)

You **glue** the final single Colab/Jupyter notebook: each squad adds cells; you make sure the story flows and the same test set is used everywhere.

---

## Your week — day by day

| Day | What **you** should do |
|-----|-------------------------|
| **1** | With data trio: agree split ratio, seeds, Colab vs local. Create branches `model/unet`, `model/mprnet-lite`, `data/`*. |
| **2** | Run smoke tests on U-Net and MPRNet with your partners. **Chair the meeting:** all 5 models pass forward/backward + few training steps. |
| **3** | Start real training only after manifest **v1.0** is frozen. |
| **4–6** | Code sessions with Karishma (U-Net) and Pranesh (MPRNet). Review others’ PRs when asked. |
| **7** | Stop training. Pick **best validation** checkpoint for your two models — no new experiments. |
| **8** | Lead notebook merge in `notebooks/`. |
| **9** | Write **introduction**, help **abstract** (150–200 words), connect everyone’s report parts. |
| **10** | Final checklist, Myplace upload with the group. |

---

## How to do your main tasks (steps)

### Smoke test (Day 2) — you do this with each model partner

1. Load one tiny batch from manifest v0.1.
2. Run **forward**: input shape → output shape matches target.
3. Run **backward**: loss goes down for a few steps (no need for good results yet).
4. Screenshot or log in [`CHECKLISTS.md`](CHECKLISTS.md).
5. Ask **QA person** to comment on the PR.

### Pull request (with your pair)

1. `git checkout main` → `git pull` → `git checkout -b model/unet` (or mprnet).
2. Code **together** (call / pair program).
3. Push and open PR; tag reviewers and Jayasuriya (U-Net QA) or AGARAMUTHALVAN (MPRNet QA).
4. Wait for approval → merge.

### If MPRNet or Restormer runs out of GPU memory

Make the model smaller (fewer channels/layers), document in CHECKLISTS, re-run smoke — do **not** hide the failure; markers like honest methodology.

---

## What your teammates do (simple)

| Person | Main job | How you help them |
|--------|----------|-------------------|
| **Ashwini** | Data trio, references, Restormer with Pranesh | Agree dataset wording; review her PRs on Restormer |
| **Pranesh** | Data trio + 3 models | Sync manifests daily in trio; MPRNet pair with you |
| **Karishma** | U-Net + DnCNN | Your U-Net partner; review her DnCNN work as reviewer |
| **AGARAMUTHALVAN PUVANASIGAMANI** | QA + DnCNN + metrics | Listen when he says a test failed; fix before training more |
| **Jayasuriya** | U-Net QA + Autoencoder + comparison text | Give him early U-Net builds to test |

---

## Report (Day 9) — your part

- **Lead:** Introduction, overall story, abstract coordination.
- Use **your own words**; CS826 does not allow GenAI to write the submission.
- Pull facts from the **notebook** and [`PROJECT.md`](../PROJECT.md) for dataset rules.

---

## Words you will hear

| Term | Meaning |
|------|---------|
| PSNR / SSIM | Numbers that measure how close the output is to the clean image |
| Validation set | Used to pick the best checkpoint — **not** the final test |
| Manifest | A list of which files are train/val/test |
| PR | Pull request on GitHub — how we merge code |

---

## Before you train anything — checklist

- [x] Data trio agreed seeds and splits (see CHECKLISTS — DIV2K zip still pending)  
- [x] Held-out **low-light + blur** checked (`python -m src.data.audit_leakage`)  
- [x] DIV2K noted in [`CHECKLISTS.md`](CHECKLISTS.md)  
- [ ] Jayasuriya or AGARAMUTHALVAN signed Day 2 smoke on GitHub PR  

**Also read:** [`CONTRIBUTING.md`](../CONTRIBUTING.md) · [`PROJECT.md`](../PROJECT.md)