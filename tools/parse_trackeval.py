# -*- coding: utf-8 -*-
"""运行 trackeval 并把所有 tracker 的 COMBINED 指标解析成汇总表。

用法:
    python tools/parse_trackeval.py --out docs/metrics_all.md
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="docs/metrics_all.md")
    ap.add_argument("--log", default="runs/mot_eval/trackeval.log")
    args = ap.parse_args()

    r = subprocess.run([sys.executable, "tools/run_trackeval.py"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    Path(args.log).write_text(r.stdout + "\n" + r.stderr, encoding="utf-8")
    text = r.stdout + "\n" + r.stderr
    if r.returncode != 0:
        print("trackeval 失败, 日志已存", args.log)
        sys.exit(r.returncode)

    # 提取每个 tracker 的 COMBINED 行
    rows = {}
    order = []
    for m in re.finditer(r"(HOTA|CLEAR|Identity):\s*(\S+)-pedestrian\s+([\d\-\.%]+)\s+", text):
        metric, tracker, value = m.group(1), m.group(2), m.group(3)
        rows.setdefault(tracker, {})[metric] = value
        if tracker not in order:
            order.append(tracker)

    # 解析 MOTA/IDF1/HOTA 更精确的列
    def parse_cols(tracker, metric):
        pat = rf"{metric}:\s*{re.escape(tracker)}-pedestrian\s+([^\n]+)"
        m = re.search(pat, text)
        if not m:
            return None
        return m.group(1).split()

    lines = ["# MOT17 全方案对比（trackeval COMBINED）", ""]
    if order:
        header = ["tracker", "MOTA", "IDF1", "HOTA"]
        lines.append("| " + " | ".join(header) + " |")
        lines.append("|" + "---|" * len(header))
        for t in order:
            mota = parse_cols(t, "CLEAR")
            idf = parse_cols(t, "Identity")
            hota = parse_cols(t, "HOTA")
            v_mota = mota[1] if mota and len(mota) > 1 else "?"
            v_idf = idf[1] if idf and len(idf) > 1 else "?"
            v_hota = hota[1] if hota and len(hota) > 1 else "?"
            lines.append(f"| {t} | {v_mota} | {v_idf} | {v_hota} |")
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"\n已写入 {args.out}（完整日志 {args.log}）")


if __name__ == "__main__":
    main()
