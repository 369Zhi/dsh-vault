# -*- coding: utf-8 -*-
"""校验知识库：双链可解析、frontmatter 完整、Mermaid 围栏成对。"""
import re, sys
from pathlib import Path

VAULT = Path(__file__).resolve().parents[1]
md = [p for p in VAULT.rglob("*.md") if ".obsidian" not in p.as_posix()]
by_path = {p.relative_to(VAULT).with_suffix("").as_posix(): p for p in md}
by_stem = {}
for k, v in by_path.items():
    by_stem.setdefault(Path(k).name, v)

bad_links, bad_fm, bad_fence = [], [], []
for p in md:
    t = p.read_text(encoding="utf-8", errors="ignore")
    rel = p.relative_to(VAULT).as_posix()
    scan = re.sub(r"```.*?```", "", t, flags=re.S)          # 跳过围栏代码
    scan = re.sub(r"`[^`]*`", "", scan)                      # 跳过行内代码
    for m in re.finditer(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", scan):
        tgt = m.group(1).strip()
        tgt = re.sub(r"\.md$", "", tgt)
        if tgt not in by_path and Path(tgt).name not in by_stem:
            bad_links.append((rel, tgt))
    if t.startswith("---"):
        head = t.split("---", 2)[1]
        for k in ("id:", "type:", "tags:"):
            if k not in head:
                bad_fm.append((rel, k))
    if t.count("```mermaid") != t.count("```") - t.count("```mermaid") + t.count("```mermaid"):
        pass
    fences = t.count("```")
    if fences % 2:
        bad_fence.append(rel)

print(f"笔记数: {len(md)}")
print(f"坏双链: {len(bad_links)}")
for r, t in bad_links[:15]:
    print("  ", r, "->", t)
print(f"缺 frontmatter 字段: {len(bad_fm)}")
for r, k in bad_fm[:10]:
    print("  ", r, "缺", k)
print(f"围栏不成对: {len(bad_fence)} {bad_fence[:5]}")
sys.exit(1 if (bad_links or bad_fm or bad_fence) else 0)
