#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""下载并校验《科学七下》课件源码包，解压到 ./source。

用法：
    python3 tools/fetch_source.py            # 下载 → 校验 → 解压
    python3 tools/fetch_source.py --check    # 只校验现有压缩包
"""
import argparse
import hashlib
import os
import sys
import urllib.request
import zipfile

URL = "https://aka.doubaocdn.com/s/AhkFtcn8SW"
SHA256 = "0342f9d62a7d51f05d9a15cb0a2722f4f48164c18f81138a869e35afb9a8ed9a"
NAME = "七年级下册科学课件源码.zip"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "source")


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(dest):
    print(f"下载 {URL}")
    with urllib.request.urlopen(URL, timeout=120) as r, open(dest, "wb") as f:
        f.write(r.read())


def safe_extract(zip_path, dest):
    with zipfile.ZipFile(zip_path) as z:
        for info in z.infolist():
            target = os.path.realpath(os.path.join(dest, info.filename))
            if not target.startswith(os.path.realpath(dest) + os.sep):
                sys.exit(f"压缩包包含非法路径：{info.filename}")
        z.extractall(dest)
    print(f"已解压到 {dest}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只校验已有压缩包")
    args = ap.parse_args()

    zip_path = os.path.join(ROOT, NAME)
    if not args.check and not os.path.exists(zip_path):
        download(zip_path)

    if not os.path.exists(zip_path):
        sys.exit(f"找不到 {NAME}")

    got = digest(zip_path)
    size = os.path.getsize(zip_path)
    print(f"文件 {zip_path}\n大小 {size} 字节\nSHA-256 {got}")
    if got != SHA256:
        sys.exit("校验失败：SHA-256 与预期不一致，请重新下载")
    print("校验通过")

    if not args.check:
        safe_extract(zip_path, OUT)


if __name__ == "__main__":
    main()
