# -*- coding: utf-8 -*-
"""DeepSORT 在 MOT17 序列上的跟踪推理（第四个关联器对比）。

用法:
    python tools/eval_deepsort.py --weights <微调检测器> --data-root D:/datasets/MOT17/train \
        --out runs/mot_eval/results/MOT17-MOT17-train/DeepSORT/data
说明:
    - DeepSORT: 卡尔曼 + 匈牙利 + 外观特征（ReID, 默认 mobilenet/mars-small128）
    - 输出 MOTChallenge 格式（左上角坐标），供 trackeval 与其他三个关联器同口径评估
"""
import argparse
import sys
from pathlib import Path

import cv2
from deep_sort_realtime.deepsort_tracker import DeepSort
from ultralytics import YOLO


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", default=r"D:\cv\steel-defect-detection\runs\detect\runs\mot-ft\weights\best.pt")
    ap.add_argument("--data-root", default=r"D:\datasets\MOT17\train")
    ap.add_argument("--out", default="runs/mot_eval/results/MOT17-MOT17-train/DeepSORT/data")
    ap.add_argument("--imgsz", type=int, default=640)
    ap.add_argument("--conf", type=float, default=0.25)
    ap.add_argument("--min-submit-conf", type=float, default=0.25,
                    help="提交级置信度阈值（与其他关联器同口径）")
    args = ap.parse_args()

    model = YOLO(args.weights)
    seqs = sorted(Path(args.data_root).glob("MOT17-*-FRCNN"))
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    for seq in seqs:
        tracker = DeepSort(max_age=30, n_init=3, nn_budget=100, max_iou_distance=0.7,
                           embedder="mobilenet", bgr=True, embedder_gpu=True, half=True)
        lines = []
        frames = sorted((seq / "img1").glob("*.jpg"))
        for img_path in frames:
            frame = cv2.imread(str(img_path))
            r = model.predict(frame, imgsz=args.imgsz, conf=args.conf, verbose=False)[0]
            dets = []
            if r.boxes is not None and len(r.boxes):
                for box in r.boxes:
                    cls = int(box.cls[0])
                    if cls != 0:  # MOT17 只跟踪行人
                        continue
                    x1, y1, x2, y2 = [float(v) for v in box.xyxy[0].tolist()]
                    conf = float(box.conf[0])
                    if conf < args.min_submit_conf:
                        continue
                    dets.append(([x1, y1, x2 - x1, y2 - y1], conf, "person"))
            tracks = tracker.update_tracks(dets, frame=frame)
            fid = int(img_path.stem)
            for t in tracks:
                if not t.is_confirmed() or t.time_since_update > 1:
                    continue
                x1, y1, x2, y2 = t.to_ltrb()
                w, h = x2 - x1, y2 - y1
                lines.append(f"{fid},{t.track_id},{x1:.2f},{y1:.2f},{w:.2f},{h:.2f},"
                             f"{t.get_det_conf() or 1.0:.4f},-1,-1,-1")
        out_file = out_dir / (seq.name + ".txt")
        out_file.write_text("\n".join(lines), encoding="utf-8")
        print(f"{seq.name}: {len(frames)} 帧, {len(lines)} 条轨迹框 -> {out_file}")
    print("DeepSORT 推理完成, 运行 tools/parse_trackeval.py 汇总")


if __name__ == "__main__":
    main()
