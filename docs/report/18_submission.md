# MyPlace submission (what to upload)

One member uploads. Confirm the exact Week 11 date on MyPlace.

## Upload these 3 things

| # | File | Where it is / how to make it |
|---|------|------------------------------|
| 1 | **Report PDF** (10–15 pages, MyPlace template) | Write from this `docs/report/` folder → export PDF |
| 2 | **Code** | `notebooks/CS826_Group10_coursework.ipynb` (self-contained; Run All works with torch + matplotlib) |
| 3 | **Cover sheet** | Fill % from `15_cover_sheet.md` (must total **100%**) |

Optional but useful: also zip the notebook, or include a short `requirements.txt` (torch, matplotlib).

Do **not** need to upload DIV2K images or `checkpoints/` (large / local only).

---

## Report numbers vs notebook numbers

| Thing | Use in report |
|-------|----------------|
| Main tables / figures | `tables/` + `figures/` in this folder (DIV2K first-pass + follow-up) |
| Notebook | Shows the same **method** (5 models, held-out dark+blur). It uses **small synthetic patches** so it runs on Colab without DIV2K. Say that clearly in Methodology. |

Do not mix notebook synthetic scores into the DIV2K result table.

---

## Pre-upload checklist

- [ ] PDF uses official template  
- [ ] Title + all 6 names, student IDs, emails  
- [ ] Abstract 150–200 words, no citations  
- [ ] Sections: Intro → Method → Results → Comparison → Discussion → Refs  
- [ ] Five architectures described as **lite**  
- [ ] DIV2K academic-use stated  
- [ ] Anti-leakage stated (held-out only in test)  
- [ ] Figures from `figures/` pasted into PDF with captions  
- [ ] Numbers match `tables/first_pass_comparison.csv`  
- [ ] Cover sheet % = 100%  
- [ ] Notebook opens and Run All works (torch + matplotlib)  
- [ ] Week 11 deadline checked on MyPlace  

Rules detail → `01_coursework_rules.md`
