# -*- coding: utf-8 -*-
"""视频转 gif（README 素材）。

用法:
    python tools/make_gif.py --video assets/track_demo.mp4 --out assets/track_demo.gif
"""
import argparse

import cv2
import imageio


def main():
    ap = argparse.ArgumentParser(description="视频转 gif")
    ap.add_argument("--video", default="assets/track_demo.mp4")
    ap.add_argument("--out", default="assets/track_demo.gif")
    ap.add_argument("--step", type=int, default=20, help="每 N 帧取 1 帧")
    args = ap.parse_args()

    cap = cv2.VideoCapture(args.video)
    frames, idx = [], 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if idx % args.step == 0:
            frames.append(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        idx += 1
    cap.release()

    if not frames:
        raise SystemExit("视频没读到帧")
    imageio.mimsave(args.out, frames, duration=0.08, loop=0)
    print(f"完成: {args.out} ({len(frames)} 帧)")


if __name__ == "__main__":
    main()
