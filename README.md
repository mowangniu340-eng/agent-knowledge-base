# Agent 知识库

> 不要让 Agent 产出更多，要让产出可信。信任先于规模，验证是一切，纠正必须消灭而不是重复。

**Agent 知识库**是一套面向「用 AI 做 Agent 应用」的人的中文知识库：从方法论（怎么让 Agent 的产出可信），到技术原理（主流 Agent 产品为什么这样设计），再到实战手册（怎么控制 AI 把自己的想法快速落地）。土豆姐方法论是其中第一个板块，不是全部。

- 在线阅读：https://damengagent.us.ci （Cloudflare Pages 部署，推送 `main` 自动发布）
- 规模：12 部文档、198 章、约 20.9 万字符，外加漫画教本两册（每册 12 页，含 PDF 下载），支持全文搜索、目录导航、阅读进度、模板一键复制

## 仓库结构

```
agent-knowledge-base/
├── README.md                  # 本文件：定位、结构、内容地图、阅读路径
├── index.html                 # 构建产物：自包含单文件站点（勿手改，由 tools/build.py 生成）
├── docs/                      # 全部源文档（Markdown 原文，站点内容的唯一来源）
│   ├── 01-ai-figures/poteto/             # 板块一 · 土豆姐方法论（3 部）
│   │   ├── poteto-tutorial.md        # 0–9 课教程
│   │   ├── poteto-playbook.md        # 深度实战版
│   │   └── poteto-methodology.md     # 方法论宝典
│   ├── 02-principles/         # 板块二 · 技术原理书（5 部）
│   │   ├── muse-design-principles.md        # Muse 设计技术原理书
│   │   ├── grok-bot-design-principles.md    # Grok Bot 设计技术原理书
│   │   ├── openai-dots-design-principles.md # OpenAI Dots 设计技术原理书
│   │   ├── agent-three-way-insights.md      # Muse × Grok Bot × Dots 三家对比
│   │   └── muse-clones-analysis.md          # 仿 Muse 开源项目拆解
│   └── 03-playbooks/          # 板块三 · 实战手册（4 部）
│       ├── grok-bot-handbook.md         # Grok Bot 应用宝典手册
│       ├── astra-prompt-methodology.md  # GPT-6.3 Astra 提示词方法论
│       ├── agent-design-methodology.md  # Agent 设计方法论
│       └── agent-build-playbook.md      # 控制 AI 落地 Agent 应用实战手册
├── comics/                    # 板块四 · 漫画教本（逐页图片 + PDF，站点相对路径引用）
│   ├── vol1/                  # 第一册 · 土豆姐方法论（pages/ 12 页 + poteto-comic-textbook.pdf）
│   └── vol2/                  # 第二册 · Agent 技术原理（pages/ 12 页 + agent-principles-comic-vol2.pdf）
└── tools/
    ├── build.py               # 构建脚本：docs/ 原文 → index.html
    └── template.html          # 站点页面模板（样式与前端逻辑）
```

## 内容地图

### 01 · AI 名人 `docs/01-ai-figures/poteto/`

Lauren Tan（@poteto，Grok Bot 客户端负责人）的方法论：不让 Agent 产出更多，而是让产出可信。

| 文档 | 内容 | 适合 |
|---|---|---|
| [0–9 课教程](docs/01-ai-figures/poteto/poteto-tutorial.md) | 从信任阶梯到验证闭环的完整学习路径，每课带练习 | 第一次接触这套方法论 |
| [深度实战版](docs/01-ai-figures/poteto/poteto-playbook.md) | pstack 三件套、并行分工、纠正消灭的实战打法与案例 | 已在用 Agent 写代码、想提速提质 |
| [方法论宝典](docs/01-ai-figures/poteto/poteto-methodology.md) | 原理与方法论的完整归纳沉淀 | 查阅与复盘 |

### 02 · 技术原理书 `docs/02-principles/`

拆解主流 Agent 产品的设计原理：隔离、权限、记忆、验证分别放在哪一层，信任锚点在哪里。

| 文档 | 内容 |
|---|---|
| [Muse 设计技术原理书](docs/02-principles/muse-design-principles.md) | 状态机、任务生命周期、并行调度与失败模式 |
| [Grok Bot 设计技术原理书](docs/02-principles/grok-bot-design-principles.md) | 一人一台 microVM；Bot 是角色边界，不是安全边界 |
| [OpenAI Dots 设计技术原理书](docs/02-principles/openai-dots-design-principles.md) | 分权设计：主动研究只读、审查在 Agent 环境之外 |
| [三家对比洞察书](docs/02-principles/agent-three-way-insights.md) | Muse × Grok Bot × Dots：竞争的是信任放在哪里 |
| [仿 Muse 开源项目拆解](docs/02-principles/muse-clones-analysis.md) | 开源平替盘点：没有等价复刻，护城河在托管隔离与默认安全姿态 |

### 03 · 实战手册 `docs/03-playbooks/`

把方法论与原理落到自己的项目上：人当产品经理 + 验收官，AI 当工程师，用契约、边界与证据控制交付。

| 文档 | 内容 |
|---|---|
| [Grok Bot 应用宝典手册](docs/03-playbooks/grok-bot-handbook.md) | 场景、用法与案例汇编 |
| [GPT-6.3 Astra 提示词方法论](docs/03-playbooks/astra-prompt-methodology.md) | 先删后加；结果 + 限制 + 完成点；无人值守先声明验证 |
| [Agent 设计方法论](docs/03-playbooks/agent-design-methodology.md) | 从系统框架到软件工程实现、交互设计的完整构思 |
| [控制 AI 落地实战手册](docs/03-playbooks/agent-build-playbook.md) | 七步流程 + 可复制提示词模板，附完整实战案例 |

### 04 · 漫画教本 `comics/`

土豆老师、阿杰与小圆机器人的四格漫画：每课一页，站点内逐页翻看，也可下载整册 PDF。

| 册 | 内容 | 在线看 | PDF |
|---|---|---|---|
| [第一册 · 土豆姐方法论](comics/vol1/storyboard.md) | 0–9 课：信任、验证、纠正消灭——方法论讲成故事 | [封面](comics/vol1/pages/cover.webp) 起逐页 | [poteto-comic-textbook.pdf](comics/vol1/poteto-comic-textbook.pdf) |
| [第二册 · Agent 技术原理](comics/vol2/storyboard.md) | 三家产品一条链路：隔离、记忆、审批、验证、失败恢复 | [封面](comics/vol2/pages/cover.webp) 起逐页 | [agent-principles-comic-vol2.pdf](comics/vol2/agent-principles-comic-vol2.pdf) |

## 阅读路径

- **入门线**（先建立判断力）：土豆姐 0–9 课教程 → 三家对比洞察书 → 控制 AI 落地实战手册
- **原理线**（搞懂产品为什么这样设计）：Muse 原理书 → Grok Bot 原理书 → Dots 原理书 → 仿 Muse 拆解
- **落地线**（马上动手做自己的 Agent）：控制 AI 落地实战手册 → 土豆姐深度实战版 → Astra 提示词方法论 → Agent 设计方法论
- **漫画线**（先看故事建立直觉）：漫画第一册 0–9 课 → 漫画第二册 0–9 课 → 再回对应文档深读

## 部署

- 平台：Cloudflare Pages，连接本仓库，生产分支 `main`
- 构建设置：无构建命令，输出目录为仓库根目录（`index.html` 即站点）
- 域名：https://damengagent.us.ci
- 推送 `main` 后自动部署；本地预览直接用浏览器打开 `index.html` 即可

## 更新与贡献

源文档在 `docs/` 下按板块存放，站点由构建脚本生成，不要直接编辑 `index.html`。

1. 新增或修改文档：放入对应板块目录（新板块按 `docs/04-xxx/` 编号顺延）
2. 在 `tools/build.py` 的 `DOCS` 清单里登记（板块名、slug、相对路径、短标题），顺序即站点展示顺序
3. 重建站点：`python3 tools/build.py`（输出每部文档的字符数与章数，并生成 `index.html`）
4. 本地打开 `index.html` 检查目录、搜索与排版后，提交并推送 `main`

漫画更新：页图放 `comics/volN/pages/`（`cover`、`lesson-00`–`lesson-09`、`cheatsheet`，WebP 宽约 1000px），PDF 与 `storyboard.md` 放册目录，在 `tools/build.py` 的 `COMICS` 清单登记后重建；构建会校验每页与 PDF 是否存在。

写作约定：机制层深度优先，带真实案例；数字（字数、章数）以构建脚本实测为准；引用他人观点标注出处，自报数据标注未独立验证。

## About

Agent 知识库：土豆姐方法论 × Agent 技术原理书 × 落地实战手册 × 漫画教本。一套从「让产出可信」到「控制 AI 快速落地自己的 Agent 应用」的中文知识库，12 部文档、198 章全文与漫画两册在线阅读。

<!-- GitHub About 设置建议
Description: Agent 知识库：土豆姐方法论、技术原理书与落地实战手册，在线阅读 damengagent.us.ci
Website: https://damengagent.us.ci
Topics: ai-agent, knowledge-base, methodology, llm, agent-design
-->
