# -*- coding: utf-8 -*-
"""轨迹可视化：跟踪结果叠加目标历史轨迹线，输出视频。

用法:
    python tools/track_traj_video.py --source assets/demo_input.mp4 --save assets/track_trails.mp4
"""
import argparse
from collections import defaultdict, deque

import cv2
from ultralytics import YOLO


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", default=r"D:\cv\steel-defect-detection\runs\detect\runs\mot-ft\weights\best.pt")
    ap.add_argument("--source", default=r"assets\demo_input.mp4")
    ap.add_argument("--save", default="assets/track_trails.mp4")
    ap.add_argument("--tracker", default="bytetrack.yaml")
    args = ap.parse_args()

    model = YOLO(args.weights)
    trails = defaultdict(lambda: deque(maxlen=30))  # 最近 30 帧轨迹
    writer = None
    n = 0
    for r in model.track(source=args.source, tracker=args.tracker, imgsz=640, conf=0.25,
                         stream=True, persist=True, verbose=False):
        frame = r.orig_img.copy()
        if r.boxes is not None and r.boxes.id is not None:
            ids = r.boxes.id.int().tolist()
            xywh = r.boxes.xywh.tolist()
            for i, tid in enumerate(ids):
                cx, cy = int(xywh[i][0]), int(xywh[i][1])
                trails[tid].append((cx, cy))
                x1, y1 = cx - int(xywh[i][2] / 2), cy - int(xywh[i][3] / 2)
                x2, y2 = cx + int(xywh[i][2] / 2), cy + int(xywh[i][3] / 2)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, str(tid), (x1, max(0, y1 - 6)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        for pts in trails.values():
            for i in range(1, len(pts)):
                cv2.line(frame, pts[i - 1], pts[i], (255, 0, 0), 1)
        if writer is None:
            h, w = frame.shape[:2]
            writer = cv2.VideoWriter(args.save, cv2.VideoWriter_fourcc(*"mp4v"), 25, (w, h))
        writer.write(frame)
        n += 1
        print(f"帧 {n}", end="\r")
    writer.release()
    print(f"\n完成: {n} 帧 -> {args.save}")


if __name__ == "__main__":
    main()
