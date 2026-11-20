## What this issue is (simple)

Before any model can train, the **data trio** must agree **once** on: which images are train/val/test, how we damage them (noise, blur, dark), and prove we did **not** put **dark + blurry together** in train or val.

**Work as a group:** Jaswanth Ram Sai Lanka + Ashwini Balasubramanian + Pranesh Mohan — same call, same PR.

**Personal guide:** `docs/Jaswanth Ram Sai Lanka.md` · `docs/Ashwini Balasubramanian.md` · `docs/Pranesh Mohan.md`

---

## Subtasks (tick each)

### A. Rules (all three read together)
- [ ] Read DIV2K terms: academic research only — https://data.vision.ee.ethz.ch/cvl/DIV2K/
- [ ] Fill `docs/CHECKLISTS.md` → Dataset provenance (Ashwini leads typing; all three verify)
- [ ] **Do not use LOL** until license is clear (`PROJECT.md`)

### B. Split images (before any corruption)
- [ ] Agree train / val / test **percentages** in standup (write them in PR description)
- [ ] List **image ID numbers** per split in `src/data/manifests/` (e.g. train.txt, val.txt, test.txt)
- [ ] Rule: split **IDs first**, then crop patches — never shuffle after corruption

### C. Synthetic damage (Pranesh often codes; trio reviews)
- [ ] Pick **one random seed** per corruption type; write seeds in CHECKLISTS
- [ ] Implement (together): noise, blur, low-light on clean DIV2K patches
- [ ] For **test only**: add rows where **both** low-light and blur apply (held-out combo)

### D. Manifest v0.1 (enough for Day 2 smoke)
- [ ] Version label: **v0.1** in PR title
- [ ] Tiny loader: model squads can load 2–4 images from v0.1 today
- [ ] Trio runs script: **count train+val rows with low-light AND blur = 0**

### E. Hand off to team
- [ ] Message squad channels: “v0.1 path is … — use this for smoke tests”
- [ ] AGARAMUTHALVAN + Jayasuriya notified for Day 2 audit (#15)

---

**Blocked by:** nothing (this is the first task)  
**Blocks:** issues #10–#14 (model stubs), #15 (audit)

**Assignees:** @ramu1021 @Ashwini-190 @pranesh112