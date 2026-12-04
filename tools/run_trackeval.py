# -*- coding: utf-8 -*-
"""用官方 trackeval 计算 MOTA / IDF1 / HOTA（MOT17-FRCNN train 序列）。

用法:
    python tools/run_trackeval.py
前置:
    pip install trackeval
    目录结构（runs/mot_eval/）:
      data/gt/mot_challenge/MOT17-train/<seq>/gt/gt.txt   (junction 指向数据集)
      data/gt/mot_challenge/seqmaps/MOT17-train.txt      (序列名列表)
      results/ByteTrack/data/<seq>.txt                   (eval_mot.py 产出)
"""
from pathlib import Path

import trackeval


def main():
    base = Path("runs/mot_eval")
    seqmap_file = base / "data" / "gt" / "mot_challenge" / "seqmaps" / "MOT17-train.txt"
    seqs = [line.strip() for line in seqmap_file.read_text(encoding="utf-8").splitlines() if line.strip()]
    print(f"评估序列 ({len(seqs)}): {seqs}")

    eval_config = trackeval.Evaluator.get_default_eval_config()
    eval_config.update({
        "DISPLAY_LESS_PROGRESS": True,
        "PRINT_RESULTS": True,
        "PRINT_CONFIG": False,
        "PRINT_ONLY_COMBINED": True,
        "OUTPUT_SUMMARY": True,
        "OUTPUT_DETAILED": False,
        "TIME_PROGRESS": False,
    })

    dataset_config = trackeval.datasets.MotChallenge2DBox.get_default_dataset_config()
    dataset_config.update({
        "GT_FOLDER": str(base / "data" / "gt" / "mot_challenge"),
        "TRACKERS_FOLDER": str(base / "results"),
        "SEQMAP_FOLDER": str(base / "data" / "gt" / "mot_challenge" / "seqmaps"),
        "SPLIT_TO_EVAL": "MOT17-train",
        "SEQ_INFO": None,
        "CLASSES_TO_EVAL": ["pedestrian"],
        "BENCHMARK": "MOT17",
        "DO_PREPROC": False,
    })

    metrics = [trackeval.metrics.HOTA(), trackeval.metrics.CLEAR(), trackeval.metrics.Identity()]
    evaluator = trackeval.Evaluator(eval_config)
    evaluator.evaluate([trackeval.datasets.MotChallenge2DBox(dataset_config)], metrics)


if __name__ == "__main__":
    main()
