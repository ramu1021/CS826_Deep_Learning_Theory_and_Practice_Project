# Method notes (facts for the report)

## Task

Blind image restoration: input is a damaged RGB patch, output should look like the clean patch.  
At test time the model does **not** get a label like “this is blur”.

Damage types we make ourselves (on clean DIV2K patches):

- **noise** — Gaussian noise  
- **blur** — Gaussian blur  
- **low_light** — darken with gamma  
- sometimes two of those together  
- **low_light + blur together** only in **test** (not in train/val)

## Data

- Dataset: **DIV2K** (academic research only)  
- Official site: https://data.vision.ee.ethz.ch/cvl/DIV2K/  
- First pass: we used **valid HR** (100 images) because the full train zip was too big/slow on home wifi  
- Split by **image ID** first: 70 train / 15 val / 15 test (IDs 0801–0900)  
- Patch size: **128×128**  
- Seeds: 82610 (global), 82611 noise, 82612 blur, 82613 low_light  
- Manifest files: `src/data/manifests/v1.0/`  
- Leak check: no train/val row has both low_light and blur

## Models (five different designs)

| Name in code | Idea (simple) | Pair |
|--------------|---------------|------|
| autoencoder | compress then rebuild | Pranesh, Jayasuriya |
| dncnn | predict residual and add back | Karishma, AGARAMUTHALVAN |
| unet | down / up paths + skip concat | Jaswanth, Karishma |
| mprnet | two small stages | Jaswanth, Pranesh |
| restormer | small channel-attention blocks | Pranesh, Ashwini |

“Lite” = smaller than the full papers, so it runs on a laptop / Colab.

## Training (first shared run)

- Loss: L1  
- Optimiser: Adam, lr 1e-3  
- Batch size 2, 8 epochs  
- Device: CPU  
- Pick checkpoint with best **validation** loss (not test)  
- Same frozen test for all five

Commands used:

```
python -m src.data.audit_leakage
python -m src.train.smoke gate
python -m src.train.run_all
python -m src.eval.compare
```