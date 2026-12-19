# Agent 知识库

土豆姐（Lauren Tan @poteto）方法论 + Agent 技术原理书，12 部文档全文收录的静态网站。

总纲：不要让 Agent 产出更多，要让产出可信——信任先于规模，验证是一切，纠正必须消灭。

## 内容

### 土豆姐板块
- 土豆姐教程 0–9 课（`docs/poteto-tutorial.md`）
- 土豆姐深度实战版（`docs/poteto-playbook.md`）
- 土豆姐方法论宝典（`docs/poteto-methodology.md`）

### 技术原理书板块
- Muse 设计技术原理书（`docs/muse-design-principles.md`）
- Grok Bot 设计技术原理书（`docs/grok-bot-design-principles.md`）
- OpenAI Dots 设计技术原理书（`docs/openai-dots-design-principles.md`）
- Muse × Grok Bot × Dots 三家对比（`docs/agent-three-way-insights.md`）
- 仿 Muse 开源项目拆解（`docs/muse-clones-analysis.md`）
- Grok Bot 应用宝典手册（`docs/grok-bot-handbook.md`）
- GPT-6.3 Astra 提示词方法论（`docs/astra-prompt-methodology.md`）
- Agent 设计方法论（`docs/agent-design-methodology.md`）
- 控制 AI 落地 Agent 应用实战手册（`docs/agent-build-playbook.md`）

## 使用

- 直接打开 `index.html` 即可阅读（自包含单文件，无外部依赖）：两大板块、目录导航、全文搜索高亮、章节阅读、标已读、继续阅读、代码块一键复制，中文手机可读。
- 部署：把仓库根目录作为静态站发布即可（Cloudflare Pages / GitHub Pages 均可，无构建命令，输出目录为根目录）。

## 重新构建

源文档更新后运行：

```bash
python3 tools/build.py
```

脚本从 `~/workspace/your_files/` 读取 12 份源文档，同步到 `docs/` 并重新生成 `index.html`。页面模板在 `tools/template.html`。
