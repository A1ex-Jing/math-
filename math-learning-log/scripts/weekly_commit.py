#!/usr/bin/env python3
"""每周学习记录提交助手。

在仓库根运行：
    python scripts/weekly_commit.py
    python scripts/weekly_commit.py -m "weekly: 2026-W01 学习记录"
    python scripts/weekly_commit.py --no-push

做三件事：
1. 检查工作区改动（没有改动就退出，不产生空提交）；
2. git add -A 并提交，默认消息 `weekly: YYYY-Www 学习记录`（按周一到周日记 ISO 周）；
3. 如果配置了 git remote，则 git push；没有配置就提示如何配置。
"""
from __future__ import annotations

import argparse
import datetime as dt
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def run(args: list[str], check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=str(REPO),
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=check,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="每周学习记录：暂存、提交、推送")
    parser.add_argument("-m", "--message", default=None, help="提交消息（默认按 ISO 周自动生成）")
    parser.add_argument("--no-push", action="store_true", help="只提交，不推送")
    args = parser.parse_args()

    if run(["rev-parse", "--is-inside-work-tree"]).stdout.strip() != "true":
        print("当前目录不是 git 仓库。先运行：git init", file=sys.stderr)
        return 1

    status = run(["status", "--porcelain"]).stdout.strip()
    if not status:
        print("工作区干净，没有需要提交的改动。")
        return 0

    print("将提交以下改动：")
    print(status)
    print()

    iso = dt.date.today().isocalendar()
    week = f"{iso.year}-W{iso.week:02d}"
    message = args.message or f"weekly: {week} 学习记录"

    add = run(["add", "-A"])
    if add.returncode != 0:
        print(add.stderr, file=sys.stderr)
        return add.returncode

    commit = run(["commit", "-m", message])
    if commit.returncode != 0:
        print(commit.stdout)
        print(commit.stderr, file=sys.stderr)
        return commit.returncode
    print(commit.stdout.strip())

    remotes = run(["remote"]).stdout.strip()
    if args.no_push:
        print("已按 --no-push 跳过推送。")
        return 0
    if not remotes:
        print("未配置 git remote，只做了本地提交。")
        print("配置后首次推送：git remote add origin <url> && git push -u origin main")
        return 0

    push = run(["push"])
    if push.stdout.strip():
        print(push.stdout.strip())
    if push.stderr.strip():
        print(push.stderr.strip())
    return push.returncode


if __name__ == "__main__":
    sys.exit(main())
