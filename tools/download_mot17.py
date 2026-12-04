# -*- coding: utf-8 -*-
"""从 HF 国内镜像下载 MOT17（ling1016/MOT17，约 2.88GB）。

用法:
    python tools/download_mot17.py --out D:/datasets/MOT17
"""
import argparse
import os

os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=r"D:\datasets\MOT17")
    args = ap.parse_args()

    from huggingface_hub import snapshot_download
    snapshot_download(repo_id="ling1016/MOT17", repo_type="dataset", local_dir=args.out)
    print("MOT17 下载完成:", args.out)


if __name__ == "__main__":
    main()
