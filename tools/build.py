#!/usr/bin/env python3
"""Build the Agent 知识库 static site from the markdown sources in docs/.

The repository is self-contained: sources live in docs/01-ai-figures/poteto,
docs/02-principles and docs/03-playbooks. Running this script regenerates
the single-file site at index.html (repo root, Cloudflare Pages output).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"

# (section, slug, path relative to docs/, short title)
DOCS = [
    # 01 · AI 名人 — Lauren Tan (@poteto) 的信任与验证方法论
    ("01 · AI 名人", "poteto-tutorial", "01-ai-figures/poteto/poteto-tutorial.md", "土豆姐教程 0–9 课"),
    ("01 · AI 名人", "poteto-playbook", "01-ai-figures/poteto/poteto-playbook.md", "土豆姐深度实战版"),
    ("01 · AI 名人", "poteto-methodology", "01-ai-figures/poteto/poteto-methodology.md", "土豆姐方法论宝典"),
    # 02 · 技术原理书 — 主流 Agent 产品的设计原理与拆解
    ("02 · 技术原理书", "muse-design-principles", "02-principles/muse-design-principles.md", "Muse 设计技术原理书"),
    ("02 · 技术原理书", "grok-bot-design-principles", "02-principles/grok-bot-design-principles.md", "Grok Bot 设计技术原理书"),
    ("02 · 技术原理书", "openai-dots-design-principles", "02-principles/openai-dots-design-principles.md", "OpenAI Dots 设计技术原理书"),
    ("02 · 技术原理书", "agent-three-way-insights", "02-principles/agent-three-way-insights.md", "Muse × Grok Bot × Dots 三家对比"),
    ("02 · 技术原理书", "muse-clones-analysis", "02-principles/muse-clones-analysis.md", "仿 Muse 开源项目拆解"),
    # 03 · 实战手册 — 把方法论落到自己的 Agent 应用
    ("03 · 实战手册", "grok-bot-handbook", "03-playbooks/grok-bot-handbook.md", "Grok Bot 应用宝典手册"),
    ("03 · 实战手册", "astra-prompt-methodology", "03-playbooks/astra-prompt-methodology.md", "GPT-6.3 Astra 提示词方法论"),
    ("03 · 实战手册", "agent-design-methodology", "03-playbooks/agent-design-methodology.md", "Agent 设计方法论"),
    ("03 · 实战手册", "agent-build-playbook", "03-playbooks/agent-build-playbook.md", "控制 AI 落地 Agent 应用实战手册"),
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
for section, slug, rel, short in DOCS:
    text = (DOCS_DIR / rel).read_text(encoding="utf-8")
    total_chars += len(text)
    title, parts = chapters(text)
    data.append({
        "section": section, "slug": slug, "file": rel,
        "title": title or short, "short": short, "chars": len(text),
        "chapters": [{"t": t, "md": md} for t, md in parts],
    })
    print(f"{rel}: {len(text)} chars, {len(parts)} chapters")

template = (ROOT / "tools/template.html").read_text(encoding="utf-8")
payload = json.dumps(data, ensure_ascii=False).replace("</script", "<\\/script")
html = template.replace("/*__DATA__*/", payload).replace("__TOTAL__", f"{total_chars:,}")
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"total {total_chars} chars, {sum(len(d['chapters']) for d in data)} chapters, "
      f"index.html {(ROOT / 'index.html').stat().st_size} bytes")
