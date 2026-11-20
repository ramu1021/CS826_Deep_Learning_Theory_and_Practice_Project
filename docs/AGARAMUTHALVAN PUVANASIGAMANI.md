# Your guide — AGARAMUTHALVAN PUVANASIGAMANI

Read [`README.md`](../README.md) first, then this guide. **Internal planning only.**

---

## Your role in one sentence

You are the group’s **quality and comparison hub**: you **co-build DnCNN** with Karishma, **QA-test** other people’s models so bugs are found early, and you lead **metrics, tables, and results checking** plus **Day 10 sign-off**.

---

## What the project needs from you

Markers give **30 marks** for results and comparison. Someone must prove:

- Every model used the **same test images**.
- Metrics were computed **the same way**.
- Failures and smaller models (lite) are reported **honestly**.

That someone is mainly **you**, with Jayasuriya on analysis narrative.

---

## Five models — your touch on each

| Model | You… |
|-------|------|
| Autoencoder | **QA lead** — test Pranesh + Jayasuriya’s code |
| **DnCNN** | **Build with Karishma RAMESH** |
| U-Net | Review PRs (with Pranesh); not primary builder |
| MPRNet-lite | **QA lead** — test Jaswanth + Pranesh |
| Restormer-lite | **QA lead** (with Jayasuriya) — test Pranesh + Ashwini |

**QA lead does not mean “criticise”.** It means: run smoke tests, check shapes, try to break training, log results in [`CHECKLISTS.md`](CHECKLISTS.md).

---

## DnCNN build squad (with Karishma)

- **Folder:** `src/models/dncnn/`
- **Branch:** `model/dncnn`
- **QA for your own squad:** Jayasuriya Asirvatham (he tests what you two build)
- **Review before merge:** Jaswanth, Pranesh

**Division of labour inside the pair:**

- Karishma: often drives architecture / layers.
- You: drive **tests**, assert shapes, compare output to input, note parameter count.

---

## QA workflow (how to test someone else’s model)

Do this **on Day 2** for every model, then spot-checks until Day 7.

1. Checkout their branch or pull PR locally / Colab.
2. **Forward pass:** random tensor or one real batch — note input/output shapes.
3. **Backward pass:** one loss step — no NaN.
4. **Short train:** 10–50 iterations — loss should move (not necessarily converge).
5. **Manifest check:** confirm their dataloader uses **v1.0** and not held-out combo in train.
6. Comment on GitHub PR with pass/fail and screenshot.
7. Copy one line to CHECKLISTS experiment log.

### Day 2 — special duty (with Jayasuriya)

**Audit data** with Jaswanth’s trio: search train/val lists for **low-light + blur** — count must be **0**.

---

## Workstream 6 — metrics & eval (all six, you lead)

- **Folder:** `src/eval/`
- **Branch:** e.g. `eval/metrics`

**Your tasks:**

1. Implement or wire **PSNR** and **SSIM** (torch or skimage — team agrees once).
2. Function: same API for all five models → `(pred, target) → numbers`.
3. Time **inference** on fixed image count → ms per image.
4. Count **parameters** (`sum(p.numel() for p in model.parameters())`).
5. Day 8: fill comparison table in CHECKLISTS from **frozen test**.

**Rule:** Do not run different test sets per model. One test manifest file for everyone.

---

## Your week — day by day

| Day | You |
|-----|-----|
| **1** | Start `src/eval/` stub; DnCNN stub with Karishma |
| **2** | QA **all five** smokes; data audit with Jayasuriya |
| **3–7** | DnCNN training; QA autoencoder & MPRNet; Restormer checks |
| **8** | Finalise metrics; verify notebook numbers |
| **9** | **Results tables** QA — every number matches notebook |
| **10** | Lead QA sign-off in CHECKLISTS with Jayasuriya |

---

## What teammates do (who sends you what)

| Person | Sends you… |
|--------|------------|
| Jaswanth | U-Net/MPRNet PRs; manifest decisions |
| Ashwini | Restormer PRs; dataset text to verify against reality |
| Pranesh | Autoencoder/MPRNet/Restormer builds; pipeline questions |
| Karishma | DnCNN pair work; U-Net for Jayasuriya’s QA not yours |
| Jayasuriya | U-Net QA results; shared comparison writing |

When you find a bug, **file it kindly** with steps to reproduce — that is professional QA.

---

## Report (Day 9)

**Lead:** Results tables and sanity-check everyone’s numbers.

- Tables must match notebook outputs **exactly**.
- Include **subgroup** results (single degradations vs compound vs held-out dark+blur).
- Do not hide a model that failed — explain why in discussion (Jayasuriya helps prose).

---

## Code analysis skills — use them here

- Read others’ PRs for hard-coded paths, wrong split files, test leakage.
- Check that checkpoint selection uses **validation**, not test.
- Flag if someone trains on full-res without memory plan on Colab.

---

## Checklist

- [ ] All 5 models have your Day 2 QA comment  
- [ ] eval PSNR/SSIM runs on one example batch  
- [ ] DnCNN merged with Karishma  
- [ ] Day 10 QA section in CHECKLISTS signed  

**Also read:** [`CONTRIBUTING.md`](../CONTRIBUTING.md) · [`PROJECT.md`](../PROJECT.md)