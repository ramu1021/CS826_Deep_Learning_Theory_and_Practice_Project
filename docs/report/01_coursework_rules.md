# CS826 report rules (university + coursework)

Use this while writing. Confirm exact dates/template on **MyPlace**.  
This file is the report-writing checklist for Group 10.

---

## Module aims (what markers look for)

- Show you understand DNN training challenges and how architectures address them  
- Show you can build and train models in Python (PyTorch / TensorFlow / Keras)  
- Show research process: design → experiment → fair comparison → analysis  

**Learning outcomes to hit in the report:** experience doing DL research with an application; tools used for experiments; clear design / experiment / comparison.

---

## Hard submission rules

| Item | Requirement |
|------|-------------|
| Group size | 4–6 students (we are 6) |
| Architectures | **≥ 5 distinct** designs (not five configs of one net) |
| Report length | **10–15 pages** (+ references outside that count if template allows — stay inside MyPlace guidance) |
| Abstract | **150–200 words** |
| Template | Use the **official MyPlace template** |
| Format | Final report as **PDF** |
| Code | Upload **Python** code with the report |
| Cover sheet | Contribution % for every member; **must total 100%** |
| Uploader | **One** group member uploads everything on MyPlace |
| Notebook | **One** Colab/Jupyter notebook demonstrating the pipeline |
| Weight | Coursework ≈ **40%** of module mark |
| Deadline | **Week 11** (exact date on MyPlace) |
| Late / incomplete | Late penalty may apply; missing code → treated as incomplete until fixed |

---

## Required report sections (course brief)

Write in this order. Markers grade against these.

### 1. Title page block
- Project title  
- Group members: **full name, student ID, email** for each person  

### 2. Abstract (150–200 words)
- Short summary of: problem, objective, method, main results, conclusion  
- **Do not cite references** in the abstract  
- No tables/figures in the abstract  

### 3. Introduction
Include, in prose (not bullet lists as the final text):
- Overall **problem statement**  
- **Research questions**  
- **Significance** of the study  
- Short **literature** summary (what others did)  
- Why this application matters and why your group chose it  

### 4. Methodology (~high mark weight)
Must cover:
- Dataset (source, license/use terms, size, splits)  
- Definitions / task setup (blind restoration, degradations, held-out compound)  
- Each of the **five** models (idea + how yours differs from full papers if lite)  
- Framework / pipeline steps (corrupt → train → select ckpt → frozen test)  
- Training setup (loss, optimiser, epochs, batch, hardware)  
- Evaluation metrics  

### 5. Results
Present:
- Model summaries / parameter counts  
- Hyperparameter settings  
- Graphs: **loss (and accuracy if used) vs epochs**  
- Final metrics (PSNR / SSIM / runtime as used)  
- Tables, plots, flowcharts where helpful  
- Fixed qualitative examples (same images across models)  

### 6. Comparison study (separate section — course requirement)
- Compare the five algorithms fairly on the **same** test  
- Discuss hyperparameter / design differences  
- Tables + comparison graphs  
- Explain *why* performances differ (interesting discussion expected)  

### 7. Discussion and future work
- Implications of findings  
- Limits of the study  
- Sensible next steps for this problem  

### 8. References
Cite:
- Papers for each architecture family  
- Dataset (DIV2K)  
- Libraries / packages used (PyTorch, etc.)  

---

## Official grading criteria (100)

| Criteria | Marks |
|----------|------:|
| Abstract and Introduction | 20 |
| Methodology | 20 |
| Results | 20 |
| Comparison Study | 20 |
| Discussion and future work | 15 |
| Structure and layout of final report | 5 |
| **Total** | **100** |

**Note from brief:** You do **not** need SOTA accuracy. Clear problem, right data/objective, correct algorithms, and a meaningful comparison matter more than chasing high numbers.

Our internal planning also stresses methodology + results/comparison as the core of the mark — match the table above when allocating page space.

---

## Academic integrity (non-AI rules)

- Produce **your own** work as a group  
- **Plagiarism / collusion** checks will be run  
- Do **not** submit copied open-source project code or example notebooks as your implementation  
- Inspiration from papers is fine; **copying code or reproducing a paper’s results as if they were yours is not**  
- Implement algorithms yourselves and make meaningful experimental choices (dataset, protocol, comparison)  
- Cite every paper, dataset, and major library you rely on  
- Contribution sheet must be honest (percentages sum to 100%)  

---

## Code / implementation rules (course)

- Implement with Keras, TensorFlow, **or** PyTorch (we use PyTorch)  
- Dataset may be open-source (e.g. Kaggle / academic sources); we use **DIV2K** under academic research terms  
- ≥ 5 algorithms; comparison study is mandatory  
- Meaningful changes vs “run someone else’s repo” (lite models, our corruption protocol, held-out compound, shared seed/test)  

---

## Data & license rules (report must be honest)

| Dataset | Status |
|---------|--------|
| DIV2K | Core — **academic research only**; cite + say this |
| GoPro | Optional — CC BY 4.0 (re-check if used) |
| SIDD | Optional — MIT (re-check if used) |
| LOL | Do **not** use until license is clear |
| Personal / sensitive photos | **Forbidden** |

---

## Anti-leakage rules (state clearly in Methodology)

1. Split by **image ID** before cropping / corrupting  
2. Fixed random **seeds** for damages  
3. **low_light + blur** never in train or val  
4. Pick checkpoints from **validation** only  
5. Same **frozen test** for all five models  

---

## Writing / layout rules (structure & layout = 5 marks)

- Follow the **MyPlace template** (fonts, margins, headings)  
- Stay within **10–15 pages** for the main report body  
- Academic tone; third person or neutral “we” — consistent either way  
- One idea per paragraph; section headings match the required structure  
- Every figure/table: number, caption, and **mentioned in text**  
- Axes labelled; units clear; same test set named when comparing  
- Do not dump raw logs; summarise in tables  
- Spell out acronyms once (PSNR, SSIM, …)  
- Page count: prefer cutting fluff over cutting Methodology / Comparison  
- References: consistent style (IEEE or Harvard — match template)  
- Proofread for typos, broken figure refs, wrong numbers vs `tables/`  

---

## What this project is *not* claiming (put in Discussion)

Fair MSc **comparison and generalisation analysis** — not a new state-of-the-art all-in-one paper.  
Say when models are **lite** / smaller than the original papers.

---

## Page budget suggestion (fit 10–15)

| Section | Rough pages |
|---------|-------------|
| Abstract | ~0.5 |
| Introduction + short literature | 2–3 |
| Methodology | 3–4 |
| Results | 2–3 |
| Comparison study | 2–3 |
| Discussion + future work + conclusion | 1.5–2 |
| References | as needed (per template) |

---

## Pre-submit checklist

- [ ] Template used; PDF builds cleanly  
- [ ] Names, IDs, emails on title block  
- [ ] Abstract 150–200 words, no citations  
- [ ] All eight required sections present  
- [ ] Five architectures described and compared  
- [ ] Numbers match `tables/` (no invented metrics)  
- [ ] Figures from `figures/` included with captions  
- [ ] Anti-leakage and DIV2K academic-use stated  
- [ ] References complete (papers + data + packages)  
- [ ] Cover sheet % = 100%; one uploader  
- [ ] Code + notebook included on MyPlace  
- [ ] Week 11 deadline confirmed on MyPlace  
