# -*- coding: utf-8 -*-
"""为 MOT17 序列生成 seqinfo.ini（trackeval 必需）。"""
from pathlib import Path

import cv2

ROOT = Path(r"D:\datasets\MOT17\train")
FPS = {"02": 30, "04": 30, "05": 14, "09": 30, "10": 30, "11": 30, "13": 25}

for seq in sorted(ROOT.glob("MOT17-*-FRCNN")):
    img1 = seq / "img1"
    frames = sorted(img1.glob("*.jpg"))
    if not frames:
        print(f"{seq.name}: 无图片, 跳过")
        continue
    img = cv2.imread(str(frames[0]))
    h, w = img.shape[:2]
    num = seq.name.split("-")[1]
    ini = seq / "seqinfo.ini"
    ini.write_text(
        "[Sequence]\n"
        f"name={seq.name}\n"
        "imDir=img1\n"
        f"frameRate={FPS.get(num, 30)}\n"
        f"seqLength={len(frames)}\n"
        f"imWidth={w}\n"
        f"imHeight={h}\n"
        "imExt=.jpg\n",
        encoding="utf-8",
    )
    print(f"{seq.name}: {w}x{h}, {len(frames)} 帧, fps={FPS.get(num, 30)} -> seqinfo.ini")
