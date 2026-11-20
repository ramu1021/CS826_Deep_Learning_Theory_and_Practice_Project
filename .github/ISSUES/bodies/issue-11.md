## What this is (simple)

**DnCNN** predicts the **noise/damage** and subtracts it — classic “residual” denoising.

**Build together:** Karishma RAMESH + AGARAMUTHALVAN PUVANASIGAMANI  
**QA:** Jayasuriya Asirvatham  
**Merge:** Jaswanth + Pranesh  

**Guide:** `docs/Karishma RAMESH.md` · `docs/AGARAMUTHALVAN PUVANASIGAMANI.md`

---

## Subtasks

### A. Setup
- [ ] Branch `model/dncnn` → `src/models/dncnn/`
- [ ] Document in PR: input = degraded, target = clean (or residual formula you chose)

### B. Network
- [ ] Stack of conv layers (no need for huge depth on Day 1)
- [ ] Output channels = input channels (residual)

### C. Smoke (Day 2)
- [ ] Forward / backward on v0.1 batch
- [ ] AGARAMUTHALVAN logs test steps in CHECKLISTS
- [ ] PR → Jayasuriya QA @jayasuriya12

### D. Pair habit
- [ ] Swap driver every 30 min (learning rule)

---

**Blocked by:** #8  
**Blocks:** #16

**Assignees:** @16-karishma @Agaran14