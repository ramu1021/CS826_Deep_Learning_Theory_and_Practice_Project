import os
from pathlib import Path

from PIL import Image
from torchvision import transforms

from .config import PATCH_SIZE

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DIV2K_ROOT = ROOT / "data" / "div2k"


def div2k_root():
    return Path(os.environ.get("DIV2K_ROOT", DEFAULT_DIV2K_ROOT))


def hr_path(div2k_id):
    root = div2k_root()
    sid = str(div2k_id).zfill(4)
    if int(sid) <= 800:
        folder = root / "DIV2K_train_HR"
    else:
        folder = root / "DIV2K_valid_HR"
    p = folder / f"{sid}.png"
    return p if p.is_file() else None


def load_center_patch(div2k_id, patch_size=PATCH_SIZE, crop_index=0):
    path = hr_path(div2k_id)
    if path is None:
        raise FileNotFoundError(div2k_id)
    img = Image.open(path).convert("RGB")
    w, h = img.size
    if w < patch_size or h < patch_size:
        img = img.resize((max(patch_size, w), max(patch_size, h)))
        w, h = img.size
    x0 = min((crop_index * 37) % max(1, w - patch_size), w - patch_size)
    y0 = min((crop_index * 53) % max(1, h - patch_size), h - patch_size)
    img = img.crop((x0, y0, x0 + patch_size, y0 + patch_size))
    return transforms.ToTensor()(img)


def dataset_available():
    root = div2k_root()
    train = root / "DIV2K_train_HR"
    valid = root / "DIV2K_valid_HR"
    return (train.is_dir() and any(train.glob("*.png"))) or (
        valid.is_dir() and any(valid.glob("*.png"))
    )