# yolov8-bytetrack-tracking

基于 YOLOv8 检测 + ByteTrack 关联的多目标跟踪项目（**进行中**）。

> 仓库：https://github.com/Hearzn21/yolov8-bytetrack-tracking（待推送）
> 环境：复用 P1 项目 venv（`D:\cv\steel-defect-detection\.venv`）
> 评估数据：[MOT17](https://motchallenge.net/data/MOT17/)（HF 镜像 ling1016/MOT17）

## Roadmap

- [ ] 街景视频跟踪 demo（YOLOv8s + ByteTrack）
- [ ] MOT17 验证集 MOTA / IDF1 指标
- [ ] ByteTrack vs BoT-SORT 关联器对比
- [ ] demo gif 与 README 定稿
- [ ] 推送 GitHub

## 快速开始

```bash
# 1. 下载 demo 视频（yt-dlp，走代理）
.venv\Scripts\python.exe -m yt_dlp --proxy http://127.0.0.1:7897 \
    -f "mp4[height<=720]/best[height<=720]" -o assets/demo_input.mp4 \
    "ytsearch1:pedestrian crossing street"

# 2. 跟踪（复用 P1 venv）
D:\cv\steel-defect-detection\.venv\Scripts\python.exe tools/track_video.py \
    --source assets/demo_input.mp4 --save assets/track_demo.mp4

# 3. MOT17 下载（HF 镜像，后台跑）
D:\cv\steel-defect-detection\.venv\Scripts\python.exe tools/download_mot17.py --out D:/datasets/MOT17
```
