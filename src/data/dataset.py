from pathlib import Path

import torch
from torch.utils.data import DataLoader, Dataset

from .config import MANIFEST_DIR, PATCH_SIZE, SEED_GLOBAL
from .corruptions import apply_degradations
from .div2k import dataset_available, load_center_patch
from .manifest_io import load_jsonl


class ManifestSyntheticDataset(Dataset):
    def __init__(self, manifest_path, patch_size=PATCH_SIZE, seed=SEED_GLOBAL):
        self.rows = load_jsonl(manifest_path)
        self.patch_size = patch_size
        self.base_seed = seed
        self._use_div2k = dataset_available()

    def __len__(self):
        return len(self.rows)

    def _clean_patch(self, index, row):
        div2k_id = row.get("div2k_id")
        if self._use_div2k and div2k_id:
            try:
                return load_center_patch(div2k_id, self.patch_size, crop_index=index)
            except FileNotFoundError:
                pass
        sid = row.get("sample_id", str(index))
        g = torch.Generator().manual_seed(self.base_seed + hash(sid) % (2**30))
        return torch.rand(3, self.patch_size, self.patch_size, generator=g)

    def __getitem__(self, index):
        row = self.rows[index]
        clean = self._clean_patch(index, row)
        degs = row.get("degradations", [])
        g = torch.Generator().manual_seed(self.base_seed + index)
        degraded = apply_degradations(clean, degs, generator=g)
        return degraded, clean


def smoke_dataloader(split="train", batch_size=2):
    path = Path(MANIFEST_DIR) / f"{split}.jsonl"
    ds = ManifestSyntheticDataset(path)
    return DataLoader(ds, batch_size=batch_size, shuffle=True)