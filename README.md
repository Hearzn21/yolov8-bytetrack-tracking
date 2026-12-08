# yolov8-bytetrack-tracking

基于 YOLOv8 检测 + ByteTrack 关联的多目标跟踪项目（demo 与 MOT17 官方指标已完成）。

> 仓库：https://github.com/Hearzn21/yolov8-bytetrack-tracking
> 环境：复用 P1 项目 venv（`D:\cv\steel-defect-detection\.venv`）
> 评估数据：[MOT17](https://motchallenge.net/data/MOT17/)（HF 镜像 ling1016/MOT17）

## 结果速览

| 方案 | MOTA | IDF1 | HOTA |
| --- | --- | --- | --- |
| COCO 预训练 + ByteTrack（基线） | 22.6 | 44.1 | 37.8 |
| MOT 域微调 + ByteTrack | 67.2 | 66.5 | 57.7 |
| **MOT 域微调 + BoT-SORT（最优）** | **68.9** | **69.7** | **60.4** |
| MOT 域微调 + ByteTrack（阈值 0.40） | 67.9 | 66.8 | 57.8 |
| MOT 域微调 + DeepSORT | 66.9 | 64.7 | 55.8 |

> 完整数字与消融分析见 docs/metrics.md（官方 trackeval 工具评估，MOT17-FRCNN 全 7 序列）。

## Roadmap

- [x] 街景视频跟踪 demo（YOLOv8s + ByteTrack）
- [x] MOT17 官方 trackeval 指标（四关联器对比，见 docs/metrics.md）
- [x] 检测器 MOT 微调：MOTA 22.6 → 67.2（+45 点）
- [x] ByteTrack vs BoT-SORT：BoT-SORT 更优（MOTA 68.8 / IDF1 70.0）
- [x] demo gif 与 README
- [x] 推送 GitHub
- [x] 第三关联器 OC-SORT 对比（✅ 完成：BoT-SORT 最优 MOTA 68.9，见 docs/metrics.md）
- [x] 检测置信度阈值消融（✅ 完成：提交阈值 0.40 最优 67.94）
- [x] 轨迹可视化 demo（✅ 完成：assets/track_trails.mp4/gif）
- [x] DeepSORT 第四关联器对比（✅ 完成：MOTA 66.9 垫底，运动模型优于外观模型，见 docs/metrics.md）

## 目录结构

```
yolov8-bytetrack-tracking/
├─ tools/
│  ├─ download_mot17.py      # MOT17 下载（HF 镜像）
│  ├─ mot2yolo.py            # MOT gt 转 YOLO 训练格式（仅行人、左上角转中心坐标）
│  ├─ split_val.py           # 划分检测器微调的训练/验证集
│  ├─ make_seqinfo.py        # 批量生成 trackeval 所需的 seqinfo.ini
│  ├─ eval_mot.py            # MOT17 推理 → MOTChallenge 提交格式（含提交级分数过滤）
│  ├─ eval_deepsort.py       # DeepSORT（ReID）推理 → MOT 格式
│  ├─ ablation.py            # 关联器 × 提交阈值组合推理
│  ├─ run_trackeval.py       # MOTChallenge 官方 trackeval 评估
│  ├─ parse_trackeval.py     # 指标汇总成表
│  ├─ track_video.py         # 视频跟踪 demo
│  ├─ track_traj_video.py    # ID 轨迹线可视化
│  └─ make_gif.py            # 视频转 gif
├─ configs/MOT17.yaml        # 检测器微调配置
├─ docs/metrics.md           # 全部指标与消融分析（权威数字）
├─ assets/                   # demo 视频与 gif
└─ run_ablation_chain.ps1    # 一键消融链
```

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

# 4. 检测器 MOT 微调（MOTA 22.6 -> 67.2 的关键）
yolo train model=yolov8s.pt data=configs/MOT17.yaml epochs=80

# 5. 四关联器 + 阈值消融推理，然后官方评估出全表
D:\cv\steel-defect-detection\.venv\Scripts\python.exe tools/ablation.py
D:\cv\steel-defect-detection\.venv\Scripts\python.exe tools/eval_deepsort.py
D:\cv\steel-defect-detection\.venv\Scripts\python.exe tools/parse_trackeval.py
```
