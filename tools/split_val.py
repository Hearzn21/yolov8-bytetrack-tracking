# -*- coding: utf-8 -*-
"""MOT17-yolo 数据集划分 val (10%) 并生成带 val 的 data.yaml。"""
import random
from pathlib import Path

ROOT = Path(r"D:\datasets\MOT17-yolo")
random.seed(42)

imgs = sorted((ROOT / "images" / "train").glob("*.jpg"))
n_val = max(1, int(len(imgs) * 0.1))
val_set = set(random.sample(imgs, n_val))

for split, plist in (("val", val_set), ("train", set(imgs) - val_set)):
    (ROOT / "images" / split).mkdir(parents=True, exist_ok=True)
    (ROOT / "labels" / split).mkdir(parents=True, exist_ok=True)
    for p in plist:
        p.rename(ROOT / "images" / split / p.name)
        lbl = ROOT / "labels" / "train" / (p.stem + ".txt")
        if lbl.exists():
            lbl.rename(ROOT / "labels" / split / (p.stem + ".txt"))

(ROOT / "data.yaml").write_text(
    f"path: {ROOT.as_posix()}\ntrain: images/train\nval: images/val\nnc: 1\nnames:\n  0: pedestrian\n",
    encoding="utf-8",
)
print(f"train: {len(imgs) - n_val}, val: {n_val}")
