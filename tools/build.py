#!/usr/bin/env python3
"""Build the Agent 知识库 static site from the markdown sources in docs/.

The repository is self-contained: sources live in docs/01-ai-figures/poteto,
docs/02-principles and docs/03-playbooks; comic textbooks live in comics/
(vol1/vol2, page images + PDF, referenced by relative path). Running this
script regenerates index.html (repo root, Cloudflare Pages output).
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


# 04 · 漫画教本 — (slug, dir under comics/, title, desc, pdf filename, page titles)
# Page files are pages/cover.webp, pages/lesson-00..09.webp, pages/cheatsheet.webp.
COMICS = [
    ("comic-vol1", "vol1", "漫画教本第一册 · 土豆姐方法论",
     "0–9 课四格漫画：信任先于规模，验证是一切。土豆老师、阿杰与小圆机器人，把方法论讲成故事。",
     "poteto-comic-textbook.pdf",
     ["封面", "第 0 课 · 总纲：信任问题", "第 1 课 · 意图对齐：先复述再动手",
      "第 2 课 · 读词典与知识的诅咒", "第 3 课 · pstack 三件套",
      "第 4 课 · 验证是一切", "第 5 课 · 原型与判死", "第 6 课 · 并行与串行",
      "第 7 课 · 毒舌评分与 5 秒反馈", "第 8 课 · 纠正消灭",
      "第 9 课 · 四步建信任与自动化", "速查页 · 贴在墙上"]),
    ("comic-vol2", "vol2", "漫画教本第二册 · Agent 技术原理",
     "三家产品，一条链路：从问题到结果。Muse / Grok Bot / Dots 的隔离、记忆、审批与验证。",
     "agent-principles-comic-vol2.pdf",
     ["封面", "第 0 课 · 全貌链路", "第 1 课 · Muse：信任放在运行时",
      "第 2 课 · Grok Bot：隔离在人，不在角色", "第 3 课 · Dots：刹车装在外面",
      "第 4 课 · 三家对比：信任放在哪里", "第 5 课 · 隔离",
      "第 6 课 · 记忆", "第 7 课 · 审批", "第 8 课 · 验证",
      "第 9 课 · 失败与恢复", "速查页 · 贴在墙上（原理版）"]),
]
PAGE_FILES = ["cover"] + [f"lesson-{i:02d}" for i in range(10)] + ["cheatsheet"]


def comics_data():
    out = []
    for slug, vol, title, desc, pdf, titles in COMICS:
        base = ROOT / "comics" / vol
        pages = []
        for fname, t in zip(PAGE_FILES, titles):
            rel = f"comics/{vol}/pages/{fname}.webp"
            if not (ROOT / rel).exists():
                raise SystemExit(f"missing comic page: {rel}")
            pages.append({"t": t, "src": rel})
        if not (base / pdf).exists():
            raise SystemExit(f"missing comic pdf: comics/{vol}/{pdf}")
        out.append({"slug": slug, "title": title, "desc": desc,
                    "pdf": f"comics/{vol}/{pdf}", "pages": pages})
        print(f"comics/{vol}: {len(pages)} pages + {pdf}")
    return out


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
comics = json.dumps(comics_data(), ensure_ascii=False).replace("</script", "<\\/script")
html = (template.replace("/*__DATA__*/", payload)
        .replace("/*__COMICS__*/", comics)
        .replace("__TOTAL__", f"{total_chars:,}"))
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"total {total_chars} chars, {sum(len(d['chapters']) for d in data)} chapters, "
      f"index.html {(ROOT / 'index.html').stat().st_size} bytes")
