# -*- coding: utf-8 -*-
"""从 trackeval.log 按 tracker 名精确解析 COMBINED 指标。"""
import re
from pathlib import Path

log = Path(r"D:\cv\yolov8-bytetrack-tracking\runs\mot_eval\trackeval.log").read_text(encoding="utf-8", errors="replace")
lines = log.splitlines()

rows = {}
order = []
for i, line in enumerate(lines):
    m = re.match(r"(HOTA|CLEAR|Identity):\s*(\S+?)-pedestrian", line)
    if not m:
        continue
    metric, tracker = m.group(1), m.group(2)
    # 向后找最近一条 COMBINED 行
    for j in range(i + 1, min(i + 40, len(lines))):
        if lines[j].startswith("COMBINED"):
            vals = lines[j].split()
            rows.setdefault(tracker, {})[metric] = vals[1] if len(vals) > 1 else "?"
            if tracker not in order:
                order.append(tracker)
            break

print("| 方案 | MOTA | IDF1 | HOTA |")
print("|---|---|---|---|")
for t in order:
    mota = rows[t].get("CLEAR", "?")
    idf = rows[t].get("Identity", "?")
    hota = rows[t].get("HOTA", "?")
    print(f"| {t} | {mota} | {idf} | {hota} |")
