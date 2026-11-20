## What this is (simple)

**Convolutional Autoencoder** = squeeze image to a small code, then expand back to full image. Easiest baseline.

**Build together:** Pranesh Mohan + Jayasuriya Asirvatham (same screen)  
**QA after PR:** AGARAMUTHALVAN PUVANASIGAMANI  
**Merge reviewers:** Karishma RAMESH + Jaswanth Ram Sai Lanka  

**Guide:** `docs/Pranesh Mohan.md` · `docs/Jayasuriya Asirvatham.md`

---

## Subtasks (Day 1–2)

### A. Setup
- [ ] Branch `model/autoencoder`
- [ ] Folder: `src/models/autoencoder/`
- [ ] Agree input size with data trio (#8) — e.g. 128×128 RGB

### B. Simple network
- [ ] Encoder: conv layers that shrink width/height
- [ ] Decoder: grows back to input size
- [ ] Output same shape as input clean image

### C. Smoke test (Day 2)
- [ ] Load **one batch** from manifest **v0.1**
- [ ] **Forward:** no shape errors
- [ ] **Backward:** loss decreases a few steps
- [ ] Open PR; tag QA @Agaran14

### D. What you are **not** doing yet
- [ ] No full training until #17 (manifest v1.0)

---

**Blocked by:** #8 (manifest v0.1)  
**Blocks:** #16 (team smoke gate)

**Assignees:** @pranesh112 @jayasuriya12