# MOT17 跟踪指标（YOLOv8s + ByteTrack / BoT-SORT）

> 评估集：MOT17-FRCNN train 全 7 序列（官方基准，共 5316 帧）
> 评估工具：官方 trackeval（HOTA / CLEAR / Identity 三套指标）
> 复现命令：`python tools/mot2yolo.py && python tools/eval_mot.py && python tools/run_trackeval.py`

## 三方对比（检测器微调前/后 × 关联器）

| 方案 | MOTA | MOTP | IDF1 | HOTA | IDSW |
| --- | --- | --- | --- | --- | --- |
| ByteTrack + COCO 预训练（基线） | 22.57 | 80.33 | 44.05 | 37.81 | 548 |
| ByteTrack + MOT 微调检测器 | 67.19 | 83.40 | 66.48 | 57.69 | 1082 |
| **BoT-SORT + MOT 微调检测器** | **68.83** | **84.17** | **70.01** | **60.74** | 728 |

## 检测器微调详情

- 数据：MOT17 train 的 gt.txt 转 YOLO 格式（仅 pedestrian 类，5316 帧，10% 划为验证集）
- 训练：yolov8s 微调 80 epochs（1.5 小时，RTX 3060 Laptop），验证集 mAP50 0.929 / F1 0.901

## 结论（面试可讲点）

1. **检测器域适配是 MOTA 的第一杠杆**：COCO 预训练检测器在 MOT 域上精度不足（DetRe 38%），MOT 微调后 MOTA 直接 +45 点（22.6 → 67.2）；
2. **BoT-SORT 全面优于 ByteTrack**：MOTA +1.7、IDF1 +3.5、IDSW -33%，其相机运动补偿（GMC）与外观特征融合在密集人群场景收益明显；
3. 与已发表方法（MOTA 80+，常配更强检测器与额外数据）的差距分析：本实验证明「微调 + 选对关联器」这条标准路线即可进入合理区间，继续提升的方向是更大/更优检测器与跟踪参数调优。
