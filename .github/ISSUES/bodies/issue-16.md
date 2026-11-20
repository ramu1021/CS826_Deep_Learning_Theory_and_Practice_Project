## What this is (simple)

**Day 2 GATE:** Every model must prove it **runs** (not good results yet). **Whole team** — each **pair** codes, each **QA** comments.

**Chair:** Jaswanth Ram Sai Lanka (short call, 15–20 min)

---

## Subtasks per model (pair + QA)

| Model | Pair do together | QA person | Issue |
|-------|------------------|-----------|-------|
| Autoencoder | Pranesh + Jayasuriya | AGARAMUTHALVAN | #10 |
| DnCNN | Karishma + AGARAMUTHALVAN | Jayasuriya | #11 |
| U-Net | Jaswanth + Karishma | Jayasuriya | #12 |
| MPRNet-lite | Jaswanth + Pranesh | AGARAMUTHALVAN | #13 |
| Restormer-lite | Pranesh + Ashwini | both QAs | #14 |

### Each pair checklist
- [ ] Forward pass OK
- [ ] Backward pass OK
- [ ] ~10–50 training steps (any tiny loss is fine)
- [ ] QA comment **Pass** or **Fail** on the model PR

### Gate chair (Jaswanth)
- [ ] #15 audit done
- [ ] All 5 QA passes **or** fallback written in CHECKLISTS (smaller model)
- [ ] Post “Gate passed” on this issue → unlock #17

### Everyone attends
- [ ] All six on call — learn how each model’s IO works

---

**Blocked by:** #10–#15  
**Blocks:** #17 (v1.0) and all training

**Assignees:** all six collaborators