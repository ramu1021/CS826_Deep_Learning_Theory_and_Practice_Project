# Jaswanth Ram Sai Lanka — personal guide

Internal only. Do not paste into the assessed report.

## Role

Help keep the group on track. Work in the **data trio** (with Ashwini, Pranesh). Build **U-Net** with Karishma and **MPRNet-lite** with Pranesh.

Because time was short, a first shared train/compare was run on one laptop so the repo works for everyone. That is group scaffolding — **not** “I own all five models.”

## Your main jobs

- Data lists, seeds, leak check (with trio)  
- U-Net + MPRNet-lite (with your pairs)  
- Help intro / abstract later  
- Help merge the final notebook  

Report notes for everyone: [`report/`](report/README.md)

## Commands

```
.\.venv\Scripts\python -m src.data.audit_leakage
.\.venv\Scripts\python -m src.train.smoke unet
.\.venv\Scripts\python -m src.train.train_lite unet --manifest v1.0 --save checkpoints/unet_v1.pt
```

## Still open

- [ ] QA comments on GitHub  
- [ ] Pair check with Karishma / Pranesh  
- [ ] Write intro/abstract yourself (no GenAI for submit)  
- [ ] Final notebook with the group  

More: [`CHECKLISTS.md`](CHECKLISTS.md) · [`../PROJECT.md`](../PROJECT.md)