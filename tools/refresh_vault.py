#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""每 3 天自动刷新 Obsidian vault（Windows 计划任务 "DSH-Vault-Refresh" 调起）。

流程：gen_vault.py 重新生成 → check_vault.py 校验 → 本地 git 提交 → 有 remote 就推送。
只依赖标准库；校验失败立即中止（宁可不更新，不提交坏数据）。
日志：tools/logs/refresh-<时间>.log，保留最近 20 份。
用法：python refresh_vault.py
"""
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

VAULT = Path(r"D:\warehouse\Zhi369--warehouse")
LOG_DIR = VAULT / "tools" / "logs"
KEEP_LOGS = 20
PUSH_TIMEOUT = 30  # 秒：网络断了不干等


def run(cmd, timeout=None):
    """跑命令并返回 (returncode, 合并输出)。不抛异常，调用方按码判断。"""
    try:
        p = subprocess.run(cmd, cwd=str(VAULT), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout,
                           shell=isinstance(cmd, str))
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {timeout}s: {cmd if isinstance(cmd, str) else ' '.join(cmd)}"
    except Exception as exc:  # noqa: BLE001 - 记录即可，不让计划任务崩
        return 1, f"exception: {exc!r}"


def main():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    log_path = LOG_DIR / f"refresh-{stamp}.log"
    lines = []

    def log(msg):
        lines.append(msg)
        print(msg)

    log(f"== vault refresh start: {datetime.now():%F %T} ==")
    python = sys.executable or "python"

    # 1) 重新生成（手写笔记由 gen 的 KEEP 白名单保护）
    code, out = run([python, str(VAULT / "tools" / "gen_vault.py")])
    log(out.strip()[-2000:])
    if code != 0:
        log("FATAL: gen_vault.py failed")
        log_path.write_text("\n".join(lines), encoding="utf-8")
        return 4
    log("gen: ok")

    # 2) 校验（坏双链/缺字段/围栏失衡任一非零即中止）
    code, out = run([python, str(VAULT / "tools" / "check_vault.py")])
    log(out.strip()[-3000:])
    if code != 0:
        log("FATAL: check_vault.py failed — 本次不提交")
        log_path.write_text("\n".join(lines), encoding="utf-8")
        return 5
    log("check: ok")

    git = shutil.which("git") or "git"

    # 3) 本地 git：首次 init，之后有变化才提交
    if not (VAULT / ".git").exists():
        run([git, "init", "-q"])
        run([git, "config", "user.name", "369Zhi"])
        run([git, "config", "user.email", "369Zhi@users.noreply.github.com"])
        log("git: initialized")

    run([git, "add", "-A"])
    code, _ = run([git, "diff", "--cached", "--quiet"])
    if code == 0:
        log("git: no changes")
    else:
        code, out = run([git, "commit", "-q", "-m", f"auto: vault refresh {datetime.now():%F}"])
        if code == 0:
            code, sha = run([git, "rev-parse", "--short", "HEAD"])
            log(f"git: committed {sha.strip()}")
        else:
            log(f"git: commit failed -> {out.strip()[:500]}")

    # 4) 有 remote 才推送；断网只留本地提交（GitHub 依赖 Watt 加速器）
    code, remotes = run([git, "remote"])
    if remotes.strip():
        code, out = run([git, "push", "-q"], timeout=PUSH_TIMEOUT)
        if code == 0:
            log("git: pushed")
        else:
            log(f"git: PUSH FAILED（网络/鉴权），已保留本地提交，下次重试 -> {out.strip()[:300]}")
    else:
        log("git: no remote configured — 仅本地提交（设置 remote 后自动升级为上传）")

    # 5) 日志保留最近 KEEP_LOGS 份
    logs = sorted(LOG_DIR.glob("refresh-*.log"), key=lambda p: p.stat().st_mtime, reverse=True)
    for old in logs[KEEP_LOGS:]:
        try:
            old.unlink()
        except OSError:
            pass

    log(f"== vault refresh done: {datetime.now():%F %T} ==")
    log_path.write_text("\n".join(lines), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())