# Start here — whole project in one page

## What we built

We take clean photos, add artificial damage (noise, blur, darkness), and train neural nets to fix them.  
At test time the model does **not** get a label like “this is blurry”. That is **blind** restoration.

We compare **five different** network designs on the **same** frozen test set.  
Extra hard test: **dark + blur together**, never seen in training or validation.

## The five models

1. Conv Autoencoder — squeeze and rebuild  
2. DnCNN-lite — predict residual and add back  
3. U-Net — down/up paths + skip connections  
4. MPRNet-lite — two small stages  
5. Restormer-lite — small attention-style blocks  

“Lite” means smaller than the full research papers (fits laptop/Colab).

## Data (short)

- Dataset: **DIV2K** (academic research only)  
- First pass used **100 valid-HR images** (full train zip was too slow at home)  
- Split: 70 train / 15 val / 15 test by image ID  
- Patch size 128×128  
- Seeds fixed (see data dictionary)

## Main first-pass result (CPU, 8 epochs)

Best overall on the shared table: **MPRNet-lite** (PSNR ≈ 23.0, SSIM ≈ 0.89).  
Restormer-lite close. U-Net weaker on this short run (improved later with more epochs — see follow-up file).

## What the report should stress

Fair method + clear comparison + honest limits — **not** “we beat SOTA.”

## Notebook (for MyPlace code upload)

File: `notebooks/CS826_Group10_coursework.ipynb`  
Self-contained (no `src` folder needed). Uses small synthetic patches so it runs anywhere.  
**Report tables still use DIV2K numbers** from `tables/` — say both in Methodology.

## Submit

See `18_submission.md` for exact MyPlace uploads.

## Next files to open

- Rules → `01_coursework_rules.md`  
- Data detail → `03_data_dictionary.md`  
- Numbers → `06_results_first_pass.md`  
- Writing plan → `10_outline.md`  
- Submit list → `18_submission.md`