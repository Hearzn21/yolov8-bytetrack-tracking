# -*- coding: utf-8 -*-
"""MOT17 (MOTChallenge gt.txt) -> YOLO 检测格式（用于检测器微调）。

用法:
    python tools/mot2yolo.py --src D:/datasets/MOT17/train --out D:/datasets/MOT17-yolo
说明:
    - 仅保留 class 1 (pedestrian) 的有效标注;
    - 输出文件名 <序列>_<帧号>.jpg/.txt, 可直接用于 ultralytics 训练。
"""
import argparse
import shutil
from pathlib import Path

import cv2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=r"D:\datasets\MOT17\train")
    ap.add_argument("--out", default=r"D:\datasets\MOT17-yolo")
    args = ap.parse_args()

    out_img = Path(args.out) / "images" / "train"
    out_lbl = Path(args.out) / "labels" / "train"
    out_img.mkdir(parents=True, exist_ok=True)
    out_lbl.mkdir(parents=True, exist_ok=True)

    seqs = sorted(Path(args.src).glob("MOT17-*-FRCNN"))
    total = 0
    for seq in seqs:
        gt = seq / "gt" / "gt.txt"
        if not gt.exists():
            print(f"{seq.name}: 无 gt.txt, 跳过")
            continue
        frame_boxes = {}
        for line in gt.read_text(encoding="utf-8").splitlines():
            parts = line.strip().split(",")
            if len(parts) < 8:
                continue
            frame = int(parts[0])
            x, y, w, h = float(parts[2]), float(parts[3]), float(parts[4]), float(parts[5])
            cls = int(parts[7])
            if cls != 1 or parts[6] == "0":
                continue
            frame_boxes.setdefault(frame, []).append((x, y, w, h))

        for frame, boxes in frame_boxes.items():
            stem = f"{seq.name}_{frame:06d}"
            src_img = seq / "img1" / f"{frame:06d}.jpg"
            if not src_img.exists():
                continue
            im = cv2.imread(str(src_img))
            if im is None:
                continue
            H, W = im.shape[:2]
            shutil.copy(src_img, out_img / f"{stem}.jpg")
            lines = []
            for x, y, w, h in boxes:
                cx = (x + w / 2) / W
                cy = (y + h / 2) / H
                lines.append(f"0 {cx:.6f} {cy:.6f} {w / W:.6f} {h / H:.6f}")
            (out_lbl / f"{stem}.txt").write_text("\n".join(lines), encoding="utf-8")
            total += 1
        print(f"{seq.name}: {len(frame_boxes)} 帧有标注")

    print(f"完成: {total} 张带标注图片 -> {args.out}")
    yaml = Path(args.out) / "data.yaml"
    yaml.write_text(
        f"path: {Path(args.out).as_posix()}\n"
        "train: images/train\n"
        "nc: 1\n"
        "names:\n  0: pedestrian\n",
        encoding="utf-8",
    )
    print("data.yaml 已生成")


if __name__ == "__main__":
    main()
