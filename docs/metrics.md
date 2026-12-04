# MOT17 跟踪指标（YOLOv8s + ByteTrack）

> 评估集：MOT17-FRCNN train 全 7 序列（官方基准集，共 5316 帧）
> 检测器：yolov8s（COCO 预训练，**未在 MOT 上微调**）
> 关联器：ByteTrack（ultralytics 内置默认配置）
> 评估工具：官方 trackeval（HOTA / CLEAR / Identity 三套指标）
> 复现命令：`python tools/eval_mot.py && python tools/run_trackeval.py`

## 汇总指标

| 指标 | 数值 |
| --- | --- |
| MOTA | 22.57 |
| MOTP | 80.33 |
| IDF1 | 44.05 |
| HOTA | 37.81 |
| DetA / AssA | 31.25 / 46.33 |
| IDSW（全序列） | 548 |
| Frag | 1310 |

## 说明与后续路线（面试可讲点）

- 本结果是无任何微调的**基线**：检测器直接用 COCO 权重，行人检测质量（DetRe 38%）是 MOTA 的主要瓶颈；
- 已发表方法（如 ByteTrack 原论文）在 MOT 微调检测器后 MOTA 可达 80+，差距来源就是检测器训练域；
- **提升路线（roadmap）**：① 用 MOT17 train 标注微调 yolov8s（ultralytics 支持）→ ② 调 ByteTrack 的 track_thresh/match_thresh → ③ 换 BoT-SORT 对比。预计 MOTA 提升 30~50 点。
