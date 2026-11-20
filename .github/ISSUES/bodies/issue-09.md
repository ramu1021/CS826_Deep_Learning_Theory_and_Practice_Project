## What this is (simple)

Later we compare five models with **PSNR** and **SSIM**. This issue sets up **one shared way** to score every model so results are fair.

**Pair:** AGARAMUTHALVAN PUVANASIGAMANI + Jayasuriya Asirvatham  
**Guide:** `docs/AGARAMUTHALVAN PUVANASIGAMANI.md` · `docs/Jayasuriya Asirvatham.md`

Can start **in parallel** with #8 (does not need models yet).

---

## Subtasks

### A. Plan (30 min call)
- [ ] Branch: `eval/metrics`
- [ ] Agree: torch vs skimage for SSIM (pick one for whole project)
- [ ] Write function idea: `score(pred, clean) → {psnr, ssim}`

### B. Minimal code
- [ ] Create `src/eval/` with stub that runs on random tensors
- [ ] Add README comment in PR: how squads will call this on Day 8

### C. Fair test list (outline only today)
- [ ] Note in PR: “One frozen test manifest — same files for all 5 models” (fill path on Day 3)

### D. Learning
- [ ] Both read what PSNR/SSIM mean in `README.md` glossary (2 sentences each in PR comment)

---

**Blocked by:** nothing  
**Blocks:** #23 (full metrics), #25 (notebook needs scores)

**Assignees:** @Agaran14 @jayasuriya12