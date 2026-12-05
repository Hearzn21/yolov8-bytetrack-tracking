# P2 消融链路（GPU 空闲后执行）: 五组合推理 -> trackeval 全评 -> 汇总表
$env:NO_PROXY = "*"
$env:HTTP_PROXY = ""
$env:HTTPS_PROXY = ""
$py = "D:\cv\steel-defect-detection\.venv\Scripts\python.exe"
Set-Location "D:\cv\yolov8-bytetrack-tracking"
Write-Output "[1/3] 五组合 MOT17 推理 (约 1.5~2 小时) ..."
& $py tools/ablation.py
if ($LASTEXITCODE -ne 0) { Write-Output "ABLATION FAILED"; exit 1 }
Write-Output "[2/3] trackeval 全评 + 汇总 ..."
& $py tools/parse_trackeval.py --out docs/metrics_all.md
if ($LASTEXITCODE -ne 0) { Write-Output "PARSE FAILED"; exit 1 }
Write-Output "[3/3] 轨迹可视化 demo ..."
& $py tools/track_traj_video.py --source assets/demo_input.mp4 --save assets/track_trails.mp4
& $py tools/make_gif.py --video assets/track_trails.mp4 --out assets/track_trails.gif --step 15
Write-Output "P2 CHAIN DONE"