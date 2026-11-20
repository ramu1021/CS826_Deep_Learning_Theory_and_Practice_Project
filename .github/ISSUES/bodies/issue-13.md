## What this is (simple)

**MPRNet-lite** = restore in **small stages** (inspired by MPRNet paper, but **smaller** for Colab GPU).

**Build together:** Jaswanth + Pranesh Mohan  
**QA:** AGARAMUTHALVAN PUVANASIGAMANI  
**Merge review:** Jayasuriya + Ashwini  

**Guide:** `docs/Jaswanth Ram Sai Lanka.md` · `docs/Pranesh Mohan.md`

---

## Subtasks

### A. Setup
- [ ] Branch `model/mprnet-lite` → `src/models/mprnet_lite/`
- [ ] Agree lite size: few channels, 2 stages max for Day 2

### B. Smoke (Day 2)
- [ ] Forward/backward on v0.1
- [ ] If **OOM**: reduce channels — write in CHECKLISTS (honest methodology)
- [ ] PR → @Agaran14 QA

### C. GPU note
- [ ] Colab GPU not guaranteed — smoke on **small** batch first

---

**Blocked by:** #8  
**Blocks:** #16

**Assignees:** @ramu1021 @pranesh112