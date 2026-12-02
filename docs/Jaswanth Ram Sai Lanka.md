# Your guide — Jaswanth Ram Sai Lanka

Internal only — do not paste into the assessed report.

---

## Role

Help the group stay on track, co-build **U-Net** and **MPRNet-lite**, and work in the **data trio** with Ashwini and Pranesh.

Because time is tight, you also ran a **first shared train/compare** on CPU so everyone has something to pull. That is scaffolding for the team — not “I did all five models alone.” Pairs still own their nets; QA still reviews.

---

## Your main ownership

| Area | With |
|------|------|
| Data manifests / seeds / leak check | Ashwini, Pranesh |
| U-Net | Karishma (QA: Jayasuriya) |
| MPRNet-lite | Pranesh (QA: AGARAMUTHALVAN) |
| Intro + abstract help (Day 9) | whole group |
| Glue final notebook (Day 8) | whole group |

Other models (AE, DnCNN, Restormer): support / review — owners are the assigned pairs.

---

## Useful commands

```
.\.venv\Scripts\python -m src.data.audit_leakage
.\.venv\Scripts\python -m src.train.smoke gate
.\.venv\Scripts\python -m src.train.train_lite unet --manifest v1.0 --save checkpoints/unet_v1.pt
.\.venv\Scripts\python -m src.eval.compare
```

Logs and table: [`CHECKLISTS.md`](CHECKLISTS.md) · [`runs/comparison.csv`](../runs/comparison.csv)

---

## Still open for you

- [ ] QA comments on GitHub for U-Net / MPRNet  
- [ ] Pair sessions with Karishma / Pranesh if they want changes  
- [ ] Day 8 notebook merge  
- [ ] Write intro/abstract **yourself** (no GenAI for submission)

**Also:** [`CONTRIBUTING.md`](../CONTRIBUTING.md) · [`PROJECT.md`](../PROJECT.md)