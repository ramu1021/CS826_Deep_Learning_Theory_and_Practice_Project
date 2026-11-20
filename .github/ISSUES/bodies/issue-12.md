## What this is (simple)

**U-Net** = down path + up path + **skip connections** so edges are not lost. Main restoration workhorse.

**Build together:** Jaswanth Ram Sai Lanka + Karishma RAMESH  
**QA from Day 1:** Jayasuriya Asirvatham (tests your PRs early — normal)  
**Merge:** AGARAMUTHALVAN + Pranesh  

**Guide:** `docs/Jaswanth Ram Sai Lanka.md` · `docs/Karishma RAMESH.md` · `docs/Jayasuriya Asirvatham.md`

---

## Subtasks

### A. Setup
- [ ] Branch `model/unet` → `src/models/unet/`
- [ ] Sketches on paper: encoder / decoder / where skips concat

### B. Minimal U-Net
- [ ] 2–3 down blocks, 2–3 up blocks
- [ ] Skip connections wired (concat or add — document which)

### C. Smoke (Day 2)
- [ ] v0.1 batch; forward/backward/short train
- [ ] Jayasuriya comments pass/fail **on the PR** same day
- [ ] Save 1 screenshot for later report qual examples

### D. Communication
- [ ] Tell Jayasuriya when you push — he is QA lead for U-Net

---

**Blocked by:** #8  
**Blocks:** #16

**Assignees:** @ramu1021 @16-karishma