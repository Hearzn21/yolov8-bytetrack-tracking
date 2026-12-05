# -*- coding: utf-8 -*-
"""P2 消融（提交级置信度阈值 × 关联器）：MOTChallenge 标准分数消融。

用法:
    python tools/ablation.py
"""
import shutil
import subprocess
import sys
from pathlib import Path

COMBOS = [
    ("ByteTrack-sub010", "bytetrack.yaml", 0.10),
    ("ByteTrack-sub025", "bytetrack.yaml", 0.25),
    ("ByteTrack-sub040", "bytetrack.yaml", 0.40),
    ("BoTSORT-sub025", "botsort.yaml", 0.25),
    ("OCSORT-sub025", "ocsort.yaml", 0.25),
]
FT = r"D:\cv\steel-defect-detection\runs\detect\runs\mot-ft\weights\best.pt"
DATA_ROOT = r"D:\datasets\MOT17\train"
OUT_BASE = Path(r"runs\mot_eval\results\MOT17-MOT17-train")


def main():
    # 清理旧 conf 消融目录（无效实验）
    for old in list(OUT_BASE.glob("*-ft-conf*")) + list(OUT_BASE.glob("*-sub*")):
        shutil.rmtree(old, ignore_errors=True)
    for name, tracker, sub_conf in COMBOS:
        out = str(OUT_BASE / name / "data")
        print(f"===== {name} (tracker={tracker}, min-submit-conf={sub_conf}) =====")
        r = subprocess.run([sys.executable, "tools/eval_mot.py",
                            "--weights", FT, "--data-root", DATA_ROOT,
                            "--tracker", tracker, "--conf", "0.05",
                            "--min-submit-conf", str(sub_conf), "--out", out])
        if r.returncode != 0:
            print(f"{name} 失败, exit={r.returncode}")
            sys.exit(1)
    print("全部推理完成, 运行 tools/parse_trackeval.py 汇总指标")


if __name__ == "__main__":
    main()
