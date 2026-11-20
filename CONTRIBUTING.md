# How we work (Group 10)

MSc teamwork: **pairs code together**, everyone learns across data / models / eval / report.  
Assessed work = **your** report, notebook, results ([`PROJECT.md`](PROJECT.md) for module rules).

## Repo map

```
README.md              → team overview
docs/README.md         → link to your personal guide (read this early)
docs/<your name>.md    → your tasks explained simply
PROJECT.md             → CS826 requirements & data rules
CONTRIBUTING.md        → squads, git, 10 days
docs/CHECKLISTS.md     → standup, logs, submission ticks
src/models/<name>/ → one folder per model squad
notebooks/         → single coursework notebook (Day 8)
```

**GitHub:** all six are contributors · update `.github/CODEOWNERS` with real usernames on Day 1.

## Squads (work in pairs, not alone)

**Five models** for coursework + **workstream 6** (metrics + notebook) = all six people.

| Model | Code together | QA | Review PR | Branch |
|-------|---------------|-----|-----------|--------|
| Autoencoder | Pranesh Mohan, Jayasuriya Asirvatham | AGARAMUTHALVAN PUVANASIGAMANI | Karishma RAMESH, Jaswanth | `model/autoencoder` |
| DnCNN | Karishma RAMESH, AGARAMUTHALVAN PUVANASIGAMANI | Jayasuriya Asirvatham | Jaswanth, Pranesh | `model/dncnn` |
| U-Net | Jaswanth Ram Sai Lanka, Karishma RAMESH | Jayasuriya Asirvatham | AGARAMUTHALVAN PUVANASIGAMANI, Pranesh | `model/unet` |
| MPRNet-lite | Jaswanth, Pranesh | AGARAMUTHALVAN PUVANASIGAMANI | Jayasuriya, Ashwini | `model/mprnet-lite` |
| Restormer-lite | Pranesh, Ashwini Balasubramanian | AGARAMUTHALVAN PUVANASIGAMANI, Jayasuriya | Karishma, Jaswanth | `model/restormer-lite` |
| **Data** | Jaswanth, Ashwini, Pranesh | AGARAMUTHALVAN + Jayasuriya (Day 2 audit) | `data/*` |
| **Eval / notebook** | Everyone | AGARAMUTHALVAN + Jayasuriya lead | `eval/*`, `notebook/*` |

Use **full names** in logs (e.g. AGARAMUTHALVAN PUVANASIGAMANI).

### Who leans on what (planning only — not for the report)

| Person | Main focus |
|--------|------------|
| Jaswanth Ram Sai Lanka | Lead · U-Net, MPRNet · data integration |
| Ashwini Balasubramanian | Data trio · refs/report · Restormer with Pranesh |
| Pranesh Mohan | Data trio · Autoencoder, MPRNet, Restormer |
| Karishma RAMESH | U-Net, DnCNN · methodology writing |
| AGARAMUTHALVAN PUVANASIGAMANI | QA · DnCNN build · metrics · results check |
| Jayasuriya Asirvatham | U-Net QA · Autoencoder · comparison writing |

Everyone: help on data Days 1–2, sit in on **two** other squads’ PR reviews (Days 3–6).

## Git (simple)

1. Branch from `main` → work as a **pair** → open PR.  
2. **QA lead** comments (forward/backward/smoke).  
3. **Review pair** approves; **data trio** ack if `data/` changed.  
4. Merge to `main`; note in standup ([`docs/CHECKLISTS.md`](docs/CHECKLISTS.md)).

**No:** DIV2K in git, `.env` keys, GenAI-generated assessed code.

## 10 days — everyone

| Day | Team focus |
|-----|------------|
| **1** | Branches, data trio manifest **v0.1**, model stubs |
| **2** | **Gate:** forward/backward/smoke × 5; leakage audit |
| **3** | Manifest **v1.0** frozen; training starts |
| **4–6** | Train; log runs; observe other PRs |
| **7** | **Stop training**; best val checkpoints |
| **8** | One notebook + comparison table |
| **9** | Report sections (student-written); cover **%** |
| **10** | Rerun notebook; Myplace upload |

## 10 days — your focus (short)

| Person | Highlight |
|--------|-----------|
| **Jaswanth** | D1 data contract · D2 gate chair · D7 U-Net/MPRNet freeze · D8 notebook glue · D9 intro/abstract |
| **Ashwini** | D1–3 provenance · D4–7 Restormer with Pranesh · D9 related work + dataset |
| **Pranesh** | D1–3 corruptions · Autoencoder/MPRNet/Restormer builds · D9 implementation |
| **Karishma** | U-Net + DnCNN builds · D8 curves · D9 methodology |
| **AGARAMUTHALVAN** | D2 QA all models · eval pipeline · D9 results QA · D10 sign-off lead |
| **Jayasuriya** | U-Net QA from D1 · Autoencoder build · D8 held-out analysis · D9 comparison |

## Report sections (Day 9 liaisons)

| Section | Lead |
|---------|------|
| Intro / abstract glue | Jaswanth |
| Related work, refs, dataset | Ashwini |
| Implementation / pipeline | Pranesh |
| Architectures / methodology | Karishma |
| Results tables (from notebook) | AGARAMUTHALVAN PUVANASIGAMANI |
| Comparison & discussion | Jayasuriya Asirvatham |

## When things go wrong

| Problem | Fix |
|---------|-----|
| Lite model OOM Day 2 | Smaller model; log in CHECKLISTS meeting notes |
| Leak suspect | Stop training; data trio + QA audit manifests |
| Architecture not “distinct” | Ask lecturer before counting as #5 |

## Integrity (again)

Same frozen test · val-only checkpoints · **low-light + blur** never in train/val.