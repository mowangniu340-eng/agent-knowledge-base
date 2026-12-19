#!/usr/bin/env python3
"""Build Agent 知识库 static site from source markdown in ~/workspace/your_files/."""
import json, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path.home() / "workspace/your_files"

DOCS = [
    # (section, slug, file, short title)
    ("土豆姐", "poteto-tutorial", "poteto-tutorial.md", "土豆姐教程 0–9 课"),
    ("土豆姐", "poteto-playbook", "poteto-playbook.md", "土豆姐深度实战版"),
    ("土豆姐", "poteto-methodology", "poteto-methodology.md", "土豆姐方法论宝典"),
    ("技术原理书", "muse-design-principles", "muse-design-principles.md", "Muse 设计技术原理书"),
    ("技术原理书", "grok-bot-design-principles", "grok-bot-design-principles.md", "Grok Bot 设计技术原理书"),
    ("技术原理书", "openai-dots-design-principles", "openai-dots-design-principles.md", "OpenAI Dots 设计技术原理书"),
    ("技术原理书", "agent-three-way-insights", "agent-three-way-insights.md", "Muse × Grok Bot × Dots 三家对比"),
    ("技术原理书", "muse-clones-analysis", "muse-clones-analysis.md", "仿 Muse 开源项目拆解"),
    ("技术原理书", "grok-bot-handbook", "grok-bot-handbook.md", "Grok Bot 应用宝典手册"),
    ("技术原理书", "astra-prompt-methodology", "astra-prompt-methodology.md", "GPT-6.3 Astra 提示词方法论"),
    ("技术原理书", "agent-design-methodology", "agent-design-methodology.md", "Agent 设计方法论"),
    ("技术原理书", "agent-build-playbook", "agent-build-playbook.md", "控制 AI 落地 Agent 应用实战手册"),
]

def chapters(text):
    lines = text.splitlines()
    title = ""
    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
        lines = lines[1:]
    parts, cur_title, cur = [], "导读", []
    for ln in lines:
        if ln.startswith("## "):
            if any(x.strip() for x in cur):
                parts.append((cur_title, "\n".join(cur).strip()))
            cur_title, cur = ln[3:].strip(), []
        else:
            cur.append(ln)
    if any(x.strip() for x in cur):
        parts.append((cur_title, "\n".join(cur).strip()))
    return title, parts

data = []
total_chars = 0
for section, slug, fname, short in DOCS:
    text = (SRC / fname).read_text(encoding="utf-8")
    total_chars += len(text)
    shutil.copyfile(SRC / fname, ROOT / "docs" / fname)
    title, parts = chapters(text)
    data.append({
        "section": section, "slug": slug, "file": fname,
        "title": title or short, "short": short, "chars": len(text),
        "chapters": [{"t": t, "md": md} for t, md in parts],
    })
    print(f"{fname}: {len(text)} chars, {len(parts)} chapters")

TEMPLATE=(ROOT/"tools/template.html").read_text(encoding="utf-8")
payload = json.dumps(data, ensure_ascii=False).replace("</script", "<\\/script")
html = TEMPLATE.replace("/*__DATA__*/", payload).replace("__TOTAL__", f"{total_chars:,}")
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"total {total_chars} chars, {sum(len(d['chapters']) for d in data)} chapters, index.html {(ROOT/'index.html').stat().st_size} bytes")
