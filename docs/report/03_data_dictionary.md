# Data dictionary

## Dataset

| Field | Value |
|-------|-------|
| Name | DIV2K |
| Use | Academic research only |
| Official site | https://data.vision.ee.ethz.ch/cvl/DIV2K/ |
| Download date (first pass) | 2026-12-02 |
| What we used | **DIV2K valid HR** — 100 PNG images |
| Why not full train set | Full train HR zip (~3.5GB) was too slow on home wifi; we used valid HR and split it ourselves |
| Stored where | Local `data/div2k/` (not committed to git) |

## Split (by image ID first)

| Split | Image IDs | Count | Share |
|-------|-----------|-------|-------|
| Train | 0801–0870 | 70 | 70% |
| Val | 0871–0885 | 15 | 15% |
| Test | 0886–0900 | 15 | 15% |

Rule: split IDs **before** cropping patches or adding damage.

## Patch / loading

| Setting | Value |
|---------|-------|
| Patch size | 128 × 128 RGB |
| Values | [0, 1] |
| Manifest version | v1.0 |

## Random seeds (fixed)

| Name | Seed |
|------|------|
| Global | 82610 |
| Noise | 82611 |
| Blur | 82612 |
| Low-light | 82613 |

## Synthetic damages (on clean patches)

| Name | What it does (simple) |
|------|------------------------|
| noise | Add Gaussian noise |
| blur | Gaussian blur |
| low_light | Darken with gamma (~1.8) |
| combinations | e.g. noise+blur, noise+low_light |

## Held-out compound (important)

| Rule | Detail |
|------|--------|
| Combo | **low_light + blur** together |
| Train | **0** rows |
| Val | **0** rows |
| Test | **1** row — sample `te_015`, DIV2K id `0900` |
| Leak check | Script reported PASS for v0.1 and v1.0 |

## Why the dataset is small (say this in the report)

1. Download / storage limit at home  
2. CPU laptop training time  
3. Need a fair first compare for the whole group quickly  

### Effect on models (especially Restormer)

Small data often hurts large / attention models more. Restormer-lite may not show its full power here. Smaller multi-stage CNNs (like MPRNet-lite) can look stronger under short training. This is a **limitation**, not a claim that transformers are bad.

## Data trio

Jaswanth + Ashwini + Pranesh (others may re-check).