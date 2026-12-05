# -*- coding: utf-8 -*-
"""YOLOv8 + ByteTrack 在 MOT17 序列上跑跟踪推理，输出 MOTChallenge 格式结果。

用法:
    python tools/eval_mot.py --data-root D:/datasets/MOT17/train --out runs/mot_eval/results/ByteTrack/data
"""
import argparse
from pathlib import Path

from ultralytics import YOLO


def main():
    ap = argparse.ArgumentParser(description="MOT17 跟踪推理 -> MOT 格式")
    ap.add_argument("--weights", default="yolov8s.pt")
    ap.add_argument("--data-root", default=r"D:\datasets\MOT17\train")
    ap.add_argument("--out", default="runs/mot_eval/results/ByteTrack/data")
    ap.add_argument("--tracker", default="bytetrack.yaml")
    ap.add_argument("--imgsz", type=int, default=640)
    ap.add_argument("--conf", type=float, default=0.1)
    ap.add_argument("--min-submit-conf", type=float, default=0.0,
                    help="提交级置信度阈值：只写入分数不低于该值的检测框（MOTChallenge 标准分数消融）")
    args = ap.parse_args()

    model = YOLO(args.weights)
    seqs = sorted(Path(args.data_root).glob("MOT17-*-FRCNN"))
    if not seqs:
        raise SystemExit(f"{args.data_root} 下没有序列")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    for seq in seqs:
        img_dir = seq / "img1"
        frames = sorted(img_dir.glob("*.jpg"))
        out_file = out_dir / (seq.name + ".txt")
        lines = []
        results = model.track(source=str(img_dir), tracker=args.tracker, imgsz=args.imgsz,
                              conf=args.conf, stream=True, persist=True, verbose=False)
        for r in results:
            if r.boxes is None or r.boxes.id is None:
                continue
            frame = int(Path(r.path).stem)
            xywh = r.boxes.xywh.cpu().numpy()
            ids = r.boxes.id.int().cpu().numpy()
            confs = r.boxes.conf.cpu().numpy()
            for i in range(len(ids)):
                if confs[i] < args.min_submit_conf:
                    continue
                x, y, w, h = xywh[i]
                # MOT 格式要求左上角坐标 (ultralytics xywh 是中心点, 需转换)
                # frame, id, x_tl, y_tl, w, h, conf, -1, -1, -1
                x_tl, y_tl = x - w / 2, y - h / 2
                lines.append(f"{frame},{ids[i]},{x_tl:.2f},{y_tl:.2f},{w:.2f},{h:.2f},{confs[i]:.4f},-1,-1,-1")
        out_file.write_text("\n".join(lines), encoding="utf-8")
        print(f"{seq.name}: {len(frames)} 帧, {len(lines)} 条轨迹框 -> {out_file}")


if __name__ == "__main__":
    main()
