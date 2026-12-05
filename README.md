# yolov8-bytetrack-tracking

基于 YOLOv8 检测 + ByteTrack 关联的多目标跟踪项目（demo 与 MOT17 官方指标已完成）。

> 仓库：https://github.com/Hearzn21/yolov8-bytetrack-tracking
> 环境：复用 P1 项目 venv（`D:\cv\steel-defect-detection\.venv`）
> 评估数据：[MOT17](https://motchallenge.net/data/MOT17/)（HF 镜像 ling1016/MOT17）

## Roadmap

- [x] 街景视频跟踪 demo（YOLOv8s + ByteTrack）
- [x] MOT17 官方 trackeval 指标（三方对比，见 docs/metrics.md）
- [x] 检测器 MOT 微调：MOTA 22.6 → 67.2（+45 点）
- [x] ByteTrack vs BoT-SORT：BoT-SORT 更优（MOTA 68.8 / IDF1 70.0）
- [x] demo gif 与 README
- [x] 推送 GitHub
- [ ] 第三关联器 OC-SORT 对比（进行中）
- [ ] 检测置信度阈值消融（0.10/0.25/0.40，进行中）
- [ ] 轨迹可视化 demo（进行中）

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
