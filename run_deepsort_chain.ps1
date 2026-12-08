# P2 DeepSORT 链：推理 -> trackeval 全评（四关联器同表）
$env:NO_PROXY = "*"
$env:HTTP_PROXY = ""
$env:HTTPS_PROXY = ""
$py = "D:\cv\steel-defect-detection\.venv\Scripts\python.exe"
Set-Location "D:\cv\yolov8-bytetrack-tracking"
Write-Output "[1/2] DeepSORT MOT17 推理 (约 10~30 分钟) ..."
& $py tools/eval_deepsort.py
if ($LASTEXITCODE -ne 0) { Write-Output "DEEPSORT FAILED"; exit 1 }
Write-Output "[2/2] trackeval 全评 + 解析 ..."
& $py tools/parse_trackeval.py --out docs/metrics_all.md
& $py tools/parse_log.py
Write-Output "DEEPSORT CHAIN DONE"