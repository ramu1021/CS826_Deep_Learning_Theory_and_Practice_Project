# Source code layout

Implement models and shared utilities here. Import from the consolidated notebook or run small smoke scripts locally.

| Package | Purpose |
|---------|---------|
| `data/` | DIV2K indexing, synthetic degradations, manifest I/O |
| `models/` | Five architecture modules |
| `train/` | Shared training helpers (optional) |
| `eval/` | PSNR, SSIM, timing, comparison exports |

**Data trio** owns changes under `data/` — coordinate via PR + manifest version.