#!/usr/bin/env bash
# 每 3 天自动刷新 Obsidian vault：重新生成 → 校验 → 本地 git 提交 → 有 remote 就推送
# 由 Windows 计划任务 "DSH-Vault-Refresh" 调起（schtasks，每 3 天 03:30）
# 日志：tools/logs/refresh-<时间>.log（只保留最近 20 份，脚本末尾自清）

set -u
VAULT="D:/warehouse/Zhi369--warehouse"
LOG_DIR="$VAULT/tools/logs"
mkdir -p "$LOG_DIR"
LOG="$LOG_DIR/refresh-$(date +%Y%m%d-%H%M%S).log"
exec >>"$LOG" 2>&1

echo "== vault refresh start: $(date '+%F %T') =="
cd "$VAULT" || { echo "FATAL: cannot cd $VAULT"; exit 3; }

# 1) 重新生成 74 篇生成笔记（手写笔记由 gen 的 KEEP 白名单保护）
python3 tools/gen_vault.py || { echo "FATAL: gen_vault.py failed"; exit 4; }

# 2) 校验：坏双链/缺字段/围栏失衡，任一非零即中止（宁可不更新，不发布坏数据）
python3 tools/check_vault.py || { echo "FATAL: check_vault.py failed — 本次不提交"; exit 5; }

# 3) 本地 git：首次运行会 init；之后有变化才提交
if [ ! -d .git ]; then
  git init -q
  git config user.name  "369Zhi"
  git config user.email "369Zhi@users.noreply.github.com"
  echo "git: initialized"
fi
git add -A
if git diff --cached --quiet; then
  echo "git: no changes"
else
  git commit -q -m "auto: vault refresh $(date +%F)"
  echo "git: committed $(git rev-parse --short HEAD)"
fi

# 4) 有 remote 才推送；网络断了只留本地提交（GitHub 依赖 Watt 加速器）
if [ -n "$(git remote 2>/dev/null)" ]; then
  if timeout 30 git push -q 2>&1; then
    echo "git: pushed to $(git remote get-url origin 2>/dev/null)"
  else
    echo "git: PUSH FAILED（网络/鉴权），已保留本地提交，下次重试"
  fi
else
  echo "git: no remote configured — 仅本地提交（设置 remote 后自动升级为上传）"
fi

# 5) 日志裁剪：只留最近 20 份
ls -1t "$LOG_DIR"/refresh-*.log 2>/dev/null | tail -n +21 | xargs -r rm -f

echo "== vault refresh done: $(date '+%F %T') =="
exit 0