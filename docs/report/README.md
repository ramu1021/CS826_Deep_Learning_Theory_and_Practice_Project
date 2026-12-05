# Group 10 — Report dictionary (use ONLY this folder)

Everything you need to write the assessed report is **inside `docs/report/`**.  
You do **not** need to open other repo folders for facts. Write the final report in **your own words** using the course rules in `01_coursework_rules.md`.

**Title:** Blind All-in-One Image Restoration Under Single and Compound Degradations  
**Module:** CS826 · Group 10 · 6 students

---

## How to use (simple)

1. Read [`00_start_here.md`](00_start_here.md)  
2. Use the numbered files below as a dictionary while writing  
3. Put figures from [`figures/`](figures/) into the Word/PDF report  
4. Copy numbers from [`tables/`](tables/) — do not invent results  

---

## Dictionary index

| File | What it has |
|------|-------------|
| [`00_start_here.md`](00_start_here.md) | One-page overview of the whole project |
| [`01_coursework_rules.md`](01_coursework_rules.md) | Full CS826 report rules (sections, marks, submit, integrity, licenses) |
| [`02_team_and_roles.md`](02_team_and_roles.md) | Who owns what |
| [`03_data_dictionary.md`](03_data_dictionary.md) | DIV2K, split, seeds, corruptions, why data is small |
| [`04_models_dictionary.md`](04_models_dictionary.md) | All five models in plain words + params |
| [`05_training_and_eval.md`](05_training_and_eval.md) | Loss, epochs, metrics, fair test rules |
| [`06_results_first_pass.md`](06_results_first_pass.md) | Main comparison table (8 epochs, all 5) |
| [`07_followup_unet_dncnn.md`](07_followup_unet_dncnn.md) | Longer U-Net / DnCNN runs + figure notes |
| [`08_observations.md`](08_observations.md) | What we saw / discussion points |
| [`09_limits.md`](09_limits.md) | Honest limits (incl. transformers + small data) |
| [`10_outline.md`](10_outline.md) | Report section order |
| [`11_abstract_plan.md`](11_abstract_plan.md) | Abstract checklist (150–200 words) |
| [`12_intro_plan.md`](12_intro_plan.md) | Intro bullet plan |
| [`13_who_writes_what.md`](13_who_writes_what.md) | Draft split for the group |
| [`14_references.md`](14_references.md) | Full IEEE refs + BibTeX (DIV2K, 5 models, SSIM, PyTorch) |
| [`15_cover_sheet.md`](15_cover_sheet.md) | Contribution % draft |
| [`16_glossary.md`](16_glossary.md) | Simple word list |
| [`17_experiment_log.md`](17_experiment_log.md) | Run IDs and what happened |
| [`18_submission.md`](18_submission.md) | What to upload on MyPlace |

### Tables (numbers)

| File | Content |
|------|---------|
| [`tables/first_pass_comparison.csv`](tables/first_pass_comparison.csv) | All 5 models, first CPU pass |
| [`tables/first_pass_comparison.json`](tables/first_pass_comparison.json) | Same, JSON |
| [`tables/first_pass_subgroups.csv`](tables/first_pass_subgroups.csv) | Per-degradation subgroups (#23) |
| [`tables/first_pass_loss_curves.csv`](tables/first_pass_loss_curves.csv) | AE / MPRNet / Restormer 8-ep curves |
| [`tables/followup_loss_curves.csv`](tables/followup_loss_curves.csv) | U-Net 25 ep + DnCNN 15 ep losses |

### Figures (for the report)

| File | Content |
|------|---------|
| [`figures/loss_curves_all5.png`](figures/loss_curves_all5.png) | First-pass L1: AE + MPRNet + Restormer (U-Net/DnCNN → follow-up fig) |
| [`figures/loss_curves_unet_dncnn.png`](figures/loss_curves_unet_dncnn.png) | Longer U-Net/DnCNN curves |
| [`figures/qual_all5.png`](figures/qual_all5.png) | Qual: all 5 on te_001 / te_004 / te_015 |
| [`figures/qual_unet_dncnn.png`](figures/qual_unet_dncnn.png) | Follow-up U-Net/DnCNN qual |

---

## Submission files (outside this folder but needed)

| Upload | Path |
|--------|------|
| Notebook (code) | `notebooks/CS826_Group10_coursework.ipynb` |
| Report PDF | Write using this dictionary → export with MyPlace template |
| Cover sheet | Fill from `15_cover_sheet.md` |

## Reminder

This folder is a **fact pack** for drafting. Numbers in the MyPlace PDF must match `tables/` / `figures/`.  
Notebook = runnable demo of the method. Full DIV2K results stay in the report tables.