## What this is (simple)

Check the data trio did **not** accidentally put **dark + blurry** images in **train or val**. That combo is for **test only** — our special generalisation experiment.

**Pair:** AGARAMUTHALVAN PUVANASIGAMANI + Jayasuriya Asirvatham  
**Help from trio:** Jaswanth, Ashwini, Pranesh answer questions  

---

## Subtasks

### A. Files to open
- [ ] Get manifest v0.1 paths from #8 PR
- [ ] Open train list and val list

### B. Audit (both sign)
- [ ] Run trio’s script OR grep: “low_light+bblur” tag in train/val → **zero rows**
- [ ] Test set **may** contain held-out combo — document in comment
- [ ] Tick leakage section in `docs/CHECKLISTS.md`

### C. If leak found
- [ ] **Stop** all training; reply on #8; trio fixes together before #16

### D. Report
- [ ] Comment on this issue: “Audit pass” or “Leak found → …”
- [ ] Link #16 gate only after pass

---

**Blocked by:** #8  
**Blocks:** #16

**Assignees:** @Agaran14 @jayasuriya12