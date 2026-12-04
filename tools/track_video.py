# -*- coding: utf-8 -*-
"""YOLOv8 + ByteTrack 视频多目标跟踪 demo。

用法:
    python tools/track_video.py --source demo_input.mp4 --save assets/track_demo.mp4
    python tools/track_video.py --source 0 --tracker botsort.yaml   # 摄像头, 换关联器
"""
import argparse
from pathlib import Path

import cv2
from ultralytics import YOLO


def main():
    ap = argparse.ArgumentParser(description="多目标跟踪 demo")
    ap.add_argument("--weights", default="yolov8s.pt")
    ap.add_argument("--source", required=True, help="视频路径或摄像头编号")
    ap.add_argument("--save", default="assets/track_demo.mp4")
    ap.add_argument("--tracker", default="bytetrack.yaml", help="bytetrack.yaml / botsort.yaml")
    ap.add_argument("--imgsz", type=int, default=640)
    ap.add_argument("--conf", type=float, default=0.25)
    args = ap.parse_args()

    Path(args.save).parent.mkdir(parents=True, exist_ok=True)
    model = YOLO(args.weights)

    writer = None
    n_frames = 0
    results = model.track(source=args.source, tracker=args.tracker, imgsz=args.imgsz,
                          conf=args.conf, stream=True, persist=True, verbose=False)
    for r in results:
        frame = r.plot()
        if writer is None:
            h, w = frame.shape[:2]
            writer = cv2.VideoWriter(args.save, cv2.VideoWriter_fourcc(*"mp4v"), 25, (w, h))
        writer.write(frame)
        n_frames += 1
        n_ids = 0
        if r.boxes is not None and r.boxes.id is not None:
            n_ids = len(r.boxes.id.unique().tolist())
        print(f"帧 {n_frames}: 跟踪中 {n_ids} 个目标", end="\r")

    writer.release()
    print(f"\n完成: {n_frames} 帧 -> {args.save}（tracker={args.tracker}）")


if __name__ == "__main__":
    main()
