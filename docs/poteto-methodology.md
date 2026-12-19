# 土豆姐设计方法论宝典

## Lauren Tan（@poteto）全网资料盘点与方法提取

> 人物：Lauren Tan，X 账号 @poteto，中文社区称“土豆姐”。公开资料显示她是 Grok Bot 核心/主力工程师，曾在 Meta（React / React Compiler）、Netflix、Cursor 工作，现属 SpaceXSI / SpaceX AI 体系；pstack 作者，Dr Eggbot 创建者。
>
> 本宝典盘点截至 2026-12-16 可公开检索到的长文、演讲、视频、直播、访谈、推文教程与开源技能。数字如 2,500 / 3,000 PR/月、团队 11,000 PR/月、约 0.5% revert 率，均为本人或团队公开自述，未经独立审计；引用时应保留这一限定。
>
> 证据分级：她本人长文/演讲/访谈原话；第三方对一手资料的汇编；整理者迁移应用，不等于她本人案例。poteto.fyi 是第三方一手资料汇编站，不是她本人官网，重要引文应回 X 原帖复核。

---

## 一、一句话总纲

**不要让 Agent 产出更多，要让它的产出可被信任。**

展开就是四句：

1. **信任先于规模**：能交出去多少，等于你能信任多少；信任一步步挣，不靠模型发布一夜获得。
2. **验证是一切**：让 Agent 能自己证明做对了，人就不再是瓶颈。
3. **纠正要消除，不要重复**：每次纠正 Agent，都问怎样让这次纠正永远不再发生——把判断下沉到代码、类型、lint、测试和技能里。
4. **先修内循环，再自动化**：坏循环自动化只会批量生产 slop（劣质产出）；工厂只是“触发器 + 循环”。

来源：[How to be like @poteto](https://thoughtfulbits.ai/how-to-be-like-poteto)；[土豆姐的 Grok Bot 方法论](https://www.sotasync.com/reader/2026-11-03-lauren-tan-grok-bot-methodology/)；[Software factories 直播整理](https://pjfp.com/lauren-tan-software-factories-fix-loop-before-automating/)

---

## 二、全网资料盘点

### 2.1 八篇 X 长文（方法论主线）

第三方档案称其公开 X Articles 共 8 篇，2026 年 1—11 月，构成完整演进线：[All 8 X Articles](https://poteto.fyi/en/articles/)

| 日期 | 长文 | 核心贡献 |
|---|---|---|
| 2026-01-22 | deepcoding | 上下文前置，倒转 vibecoding 的“痛苦金字塔” |
| 2026-01-23 | Coding is Dead, Long Live Engineering | 瓶颈从写语法转到规则、技能、上下文工程 |
| 2026-05-25 | How I Use Cursor | 先深后广；像带新员工一样建信任；pstack 雏形 |
| 2026-06-24 | Loops You Can Trust | 早餐工厂、限制步骤、验证闭环、每步可停线 |
| 2026-08-31 | The Complete Guide to pstack Pt. 1 | 验证技能、agent 友好 CLI、Feature Map |
| 2026-09-09 | The Complete Guide to pstack Pt. 2 | 研究、原型、架构竞技场；监督比你聪明的人 |
| 2026-09-25 | Coding is dead, long live Coding | 手写代码手艺消退的哀悼与新编程形态 |
| 2026-11-18 | Automate Anything with Grok Bot | 面向非工程师：目标 + 过程 + 反馈 + 例行任务 |

逐篇入口：[deepcoding](https://poteto.fyi/en/articles/deepcoding/)；[How I Use Cursor](https://poteto.fyi/en/articles/how-i-use-cursor/)；[Loops You Can Trust](https://poteto.fyi/en/articles/loops-you-can-trust/)（镜像原文：[Thread Navigator](https://threadnavigator.com/thread/2069824386283319343/)）；[pstack Pt. 1](https://poteto.fyi/en/articles/the-complete-guide-to-pstack-pt-1/)；[pstack Pt. 2](https://poteto.fyi/en/articles/the-complete-guide-to-pstack-pt-2/)；[Coding is dead, long live Coding](https://poteto.fyi/en/articles/coding-is-dead-long-live-coding/)；[Automate Anything with Grok Bot](https://poteto.fyi/en/articles/automate-anything-with-grok-bot/)（镜像原文：[Thread Navigator](https://threadnavigator.com/thread/2123159537016533493/)）

另有 39 条推文教程汇编（由 174 条原帖去重合并）：[X Prompt Tutorials & Guides](https://poteto.fyi/en/prompts/)；总档案：[Agent Engineering & Prompt Field Manual](https://poteto.fyi/en/)

### 2.2 公开视频、演讲、直播与访谈

| 日期 | 标题 | 平台/形式 | 关键内容 |
|---|---|---|---|
| 2026-08-13 | Are Agents About to Replace Software Engineering? | MTS 访谈（与 Roshan Sadanani） | Benny 演进为 Grok Bot、幕僚长路由 |
| 2026-09-21 | here's how i shipped 2,500 PRs last month to production（38 分钟） | X 原生视频，原为 Cursor Compile London 准备 | 信任曲线、纠正阶梯、园丁角色；约 477 万观看（自述/整理口径） |
| 2026-09-26/27 | Perfology 访谈 / We Built Grok Bot. Here Are Our 14 Best Bots（45 分钟） | YouTube，Peter Yang 主持，与 Peng Zheng | 14 个 Bot 实演：幕僚长、Dr Eggbot、工程 Bot 团队、旅行助理 |
| 2026-10-03 | LIVE: Poteto on shipping 1,000's of PR's a month at SpaceX（约 66 分钟） | YouTube 直播，Matt Pocock Q&A | 信任阶梯、noodle 起源、Dune、内外循环、抽样审查 |
| 2026-11-11/14 | All Code Is Slop (Except Mine)（17 分钟） | AI Engineer CODE 2026 大会，YouTube 发布 | 倒置信任金字塔、禁 useEffect、禁 99% 注释、11,000 PR |
| 2026-11-20 | Grok Bot Q&A with Lauren Tan（约 87 分钟） | Matt Palmer 直播 | 1.0 发布周答疑：会议、电话、Slack 团队 Bot、技能存 Git |
| 2026-12-03/04 | Why AI Agents Are Turning Into Bots（约 63 分钟） | Latent Space 播客，与 Matt Palmer | 意图瓶颈、in-your-own-words、pstack 将缩小、生产力表演 |
| 2026-12-10/11 | Software factories, the future of engineering, and mindset with Lauren Tan（92 分钟） | X 直播，Matt Palmer YouTube 发布 | 软件工厂批判、金字塔 v2、属性测试、品味与心智 |

视频与整理入口：[2500 PR 演讲档案](https://poteto-vault.vercel.app/raw/2026-09-21-x-poteto-2500-prs-talk)；[14 Best Bots 视频摘要](https://youtubesummary.com/summary/xZ5TEaleUdg)；[Peter Yang 节目页](https://www.mypodcastdata.com/podcast/show/behind-the-craft-peter-yang-h9tTfGJV)；[Matt Pocock 直播分析](https://mwolf.dev/library/live-poteto-creator-of-pstack-on-shipping-1-000-s-of-pr-s-a-month-at-spacex/analysis)；[All Code Is Slop 逐分钟拆解](https://shared.btbytes.com/p/all-code-is-slop-except-mine)；[四层信任解读](https://yonyon.ai/guides/four-floors-of-trust)；[Software factories 视频](https://www.youtube.com/watch?v=7_kbBlaCQ9k)；[Software factories 整理](https://pjfp.com/lauren-tan-software-factories-fix-loop-before-automating/)；[Latent Space 中文整理（腾讯新闻）](https://news.qq.com/rain/a/20261214A0FVCD00)

注：部分访谈日期在不同整理中差 1—3 天（如 Latent Space 12-03/12-04、Matt Pocock 10-02/10-03），以平台发布时间为准。

### 2.3 开源与产品化载体

- **pstack**：她的 Agent 技能栈，源于离职 Meta 后 side project `poteto/noodle`（skills + brain 目录），内部曾称 lauren-mode；可在 Cursor、Claude Code、Grok Bot 安装。核心入口 `/poteto-mode` 按任务选 playbook。整理：[pstack 速查](https://blog.duyet.net/note/pstack.md)；[pstack 心智模型](https://thetokendepartment.com/guides/on-pstack/)；[pstack 深度解读](https://www.fakenerd.ai/pstack-poteto)；[验证与交付指南](https://pstack.ganhai.cloud/en/skills-zh/official-guide/06-verify-and-ship/)
- **Dr Eggbot / Dr Eggbot v2**：她做的“Bot 设计师”，先访谈目标、再访谈过程，生成单职责 Bot，并审计已有 Bot 与例行任务成本。见 Peter Yang 视频与 [14 Best Bots 架构整理](https://theaidrivenmarketer.beehiiv.com/p/how-the-people-who-build-grok-bot-actually-run-it)
- **Samwise**：2026-12-05 打包的定时代码园丁 Bot，跑 pstack 保持仓库确定性、可验证、省 token。见 [代码园艺章](https://yuchao-wang.netlify.app/notes/agent-playbook/poteto/gardening/)
- **Dune**：Grok Bot 内部 Electron 客户端框架（类 Next.js for Electron），把桌面应用教训固化为结构与 lint。见 [All Code Is Slop 解读](https://xiaohu.ai/en/article/lauren-tan-all-code-is-slop/)

### 2.4 二手系统整理（适合通读）

- [How to be like @poteto](https://thoughtfulbits.ai/how-to-be-like-poteto)：按她的方法搭工程 Bot 的实操指南，每点附来源。
- [The poteto Principles for Grok Bot](https://www.nitter.gq/rae1101x/article/2122108077071872129)：从第一个 Bot 到自验证 PR 流水线。
- [土豆姐的 Grok Bot 方法论（SOTA Sync）](https://www.sotasync.com/reader/2026-11-03-lauren-tan-grok-bot-methodology/)；[CSDN 中文长文版](https://blog.csdn.net/weixin_48591454/article/details/171723668)
- [Roadmap：从手写代码到米其林厨房](https://yuchao-wang.netlify.app/notes/agent-playbook/poteto/roadmap/)；[上下文与规划章](https://yuchao-wang.netlify.app/notes/agent-playbook/poteto/planning/)；[代码园艺章](https://yuchao-wang.netlify.app/notes/agent-playbook/poteto/gardening/)
- [Automating Work with Grok Bot](https://www.lzwjava.com/automating-work-with-grok-bot-en)；[Automate Anything 批判性解读](https://semanalia.com/posts/021-automate-anything-with-agents/)；[例行任务避坑](https://swarm.school/guides/grok-bot-routines-that-dont-go-wrong/)
- [Lights-Off Software Factory](https://www.howard86.com/articles/lights-off-software-factory/)；[pstack 验证合并机制](https://developer.tenten.co/pstack-verification-agent-merge)；[Agent 厨房解读](https://bsbarkur.github.io/explainers/poteto-pstack/)；[时间线档案](https://logos52.github.io/wiki/Systems/AI--and--Agentic-Systems/Builders'-Logs/Lauren-Tan/)；[软件工厂论战整理](https://wayne.is-a.dev/blog/poteto-software-factory/)

---

## 三、方法论演进：四阶段

### 阶段一（2026 年 1 月）：上下文前置——deepcoding

Vibecoding 只给终局草图，不给实现与中间步骤，原型快、进生产就掉进“痛苦金字塔”。机制上，模型按上下文窗口里的内容生成：无引导的 grep 把旧 workaround、useEffect 技术债拉进窗口，Agent 就忠实复制坏模式。

解法倒转流程：**先装高信号上下文与边界，再写代码**——像文件顶部 import 知识。搜索噪声隔离到子 Agent，只回蒸馏结论；用交互式 spec builder 提问补齐；没有插件就先用 Plan Mode，价值正在于前置上下文 + 写代码前审一遍。

同期观点：瓶颈已从模型移到规则、技能、内部搜索与上下文工程；工程师像 Factorio 玩家，不再挥镐，而是建自动化 rig，把多年伤疤灌进规则与上下文，做“赛博增强克隆”。

来源：[deepcoding](https://poteto.fyi/en/articles/deepcoding/)；[Roadmap](https://yuchao-wang.netlify.app/notes/agent-playbook/poteto/roadmap/)；[规划章](https://yuchao-wang.netlify.app/notes/agent-playbook/poteto/planning/)

### 阶段二（2026 年 4—5 月）：先深后广——pstack 诞生

十个天真 Agent 并行只会放大 slop、耗尽人的工作记忆；把 CLI 包一层编排器，人就成了编排器。她主张**一次深挖一个问题**：二分调试、TDD、多模型竞技场。

noodle 的 skills + brain 演化为 pstack：`/poteto-mode` 是高阶路由器，按任务类型选 playbook（调查、修 bug、性能、功能、重构、原型、babysit、交付、自主运行等，版本不同 16—23 个），目标不是最多代码行，而是**最少代码、最大影响**。How I Use Cursor 时期称内部每周约 9,000 次调用（自述）。

来源：[How I Use Cursor](https://poteto.fyi/en/articles/how-i-use-cursor/)；[pstack 心智模型](https://thetokendepartment.com/guides/on-pstack/)

### 阶段三（2026 年 6—9 月）：自验证循环——1000+ PR

借 Andy Grove《High Output Management》早餐工厂：三分钟鸡蛋是限制步骤，整条线围绕它排产。软件里“鸡蛋”是**复现与验证**。问四个问题：瓶颈在哪、什么可并行、验证放哪、什么 bug 会漏给用户。

关键转折是 Cursor Agent 窗口性能问题：她成了 Agent 与 Chrome DevTools 之间的“肉身代理”（meat proxy），手动跑 trace、抓 heap。解法 `/control-glass`：让 Agent 以 CDP 启动 dev build，自己点击、读无障碍树、截图录屏、限速、抓 CPU profile 与 heap——**给它和你一样的信号与工具**。

pstack 由此成型：把每个反复出现的失败模式变成技能——先复现、多假设逐一排除、先写失败测试、查 diff 外爆炸半径、先比方案、抓改前改后真实产品。Cursor Automations 把分诊→复现→修复串成流水线，Slack 成控制室。

来源：[Loops You Can Trust](https://poteto.fyi/en/articles/loops-you-can-trust/)；[原文镜像](https://threadnavigator.com/thread/2069824386283319343/)

### 阶段四（2026 年 10—12 月）：结构防 slop + 形式化验证

规模上去后，问题从“单个 Agent 做对”变成“仓库不被复制坏”。她转向：倒置信任金字塔、Dune 框架约束、禁注释、代码园艺、TLA+/Lean/Bombadil 属性测试，并公开质疑“软件工厂”话术——没有用户、内循环没修好，先把这个词静音。

来源：[All Code Is Slop 拆解](https://shared.btbytes.com/p/all-code-is-slop-except-mine)；[软件工厂整理](https://wayne.is-a.dev/blog/poteto-software-factory/)

---

## 四、核心心智模型

### 4.1 米其林厨房（不是工厂）

主厨定菜单与出品标准，厨师有工位、工具、动线。所有人在同一处绊倒，改厨房，不逐个训厨师。代码库、工具、技能、验证系统就是厨房；工程师从做菜的人变成设计厨房、定标准、尝菜的人。质检员不能尝每一道，但**绝不能一道不尝**。

管理原则借 Netflix 式 “Context, not control”：给足业务背景，让 Bot 理解目标；Bot 像能力强但不熟业务、且失忆的新员工，先入职培训。

来源：[SOTA Sync](https://www.sotasync.com/reader/2026-11-03-lauren-tan-grok-bot-methodology/)；[Agent 厨房](https://bsbarkur.github.io/explainers/poteto-pstack/)

### 4.2 信任阶梯

1. **一个 Agent**：先建验证环，给它手和眼。不要一上来下载一堆插件、写 AGENTS.md——原话 “start with nothing”，按证据加技能。
2. **1—3 个**：意图对齐。语音倾倒 + 复述确认；缺词用 /reframe，太泛用 /sharpen。
3. **持续迭代**：每次纠正上移进环境（架构/类型/lint/测试）。
4. **几十到几百**：云 Agent 并行沙箱 + 过夜契约（可测验收、决策日志、卡住退出条件）。
5. **数千 PR/月**：外循环自治，Bot 盯 Slack/X/会议/工单，派云 Agent 复现修复，验证过可自合并，人做抽样与定方向。

前提顺序不可跳：验证 → 受约束环境 → 连接循环 → 合并权限。跳过验证去并行，只是更快生产 slop。

来源：[Field Manual](https://poteto.fyi/en/)；[Lights-Off](https://www.howard86.com/articles/lights-off-software-factory/)

### 4.3 倒置信任金字塔（poteto pyramid）

投入按确定性与成本排序，宽顶最值得投：

1. **代码库与架构**（最确定）：好 API、领域建模、框架约束、持续重构。让错误写法结构上不可能，让最容易的路就是正确的路。
2. **静态分析**：类型、lint、编译器、测试、CI。把观察到的坏模式变成规则。
3. **运行时与形式化验证**：复现、截图录屏、属性测试、TLA+ 模型检查、Lean 证明。查不变量与意图是否对齐。
4. **散文规则**：AGENTS.md、技能、文档。只留需要判断的东西。
5. **人工审查**（最窄最贵）：只处理真正需要判断的。

v2 补充成本账：技能描述注入每次对话，散文按 token 持续付费，新模型还要重跑 eval；人工审查按工资付费。所以散文与审查在昂贵底部。

实证案例（Dune）：产品代码禁 `useEffect`（需微妙判断的东西易生 slop，只许框架 API 内用）；Electron renderer/main 顶层目录分离 + 依赖图 lint 禁跨导入；禁约 99% 代码注释——注释会过期、人不看、零执行力，还给 Agent 绕过正解的借口；指导改写进 lint 诊断信息。早期八个万行 god file 经 600+ PR 重构上 Dune，每功能一目录 + 自动注册表，唯一正道即最短路径。

来源：[XiaoHu 解读](https://xiaohu.ai/en/article/lauren-tan-all-code-is-slop/)；[Field Manual](https://poteto.fyi/en/)；[软件工厂整理](https://pjfp.com/lauren-tan-software-factories-fix-loop-before-automating/)

### 4.4 内循环与外循环

- **外循环**（世界）：邮件、Slack、X、日历、工单里的变化与反馈。Grok Bot / 例行任务负责收集，附上下文派活。
- **内循环**（执行）：Cursor Projects / 云 Agent 写代码、验证、交付。协调者监督，不亲自写代码。

自检法：**我还在复制、转述、催进度的是哪一步？** 那就是下一个瓶颈。Bot 是经理不是码农：幕僚长路由，工程负责人拆解分派，执行 Bot 再派云 Agent。

来源：[How to be like @poteto](https://thoughtfulbits.ai/how-to-be-like-poteto)；[SOTA Sync](https://www.sotasync.com/reader/2026-11-03-lauren-tan-grok-bot-methodology/)

### 4.5 花园与园丁

代码库是 Agent 最大的输入，坏模式会被当惯例大规模复制。2024 年她审同事 3 个 PR，如今约 300 个——角色变成园丁：拔草（删坏模式）、修篱笆（lint/结构）、定期修剪（/correct、Samwise）。PR 数量里大半是园艺：重构、清理、删会被复制的模式，不是新功能。团队 11,000 PR 里新功能不到 20%，其余打磨、修 bug、可靠性与性能。

来源：[All Code Is Slop 拆解](https://shared.btbytes.com/p/all-code-is-slop-except-mine)；[腾讯新闻 Latent Space 整理](https://news.qq.com/rain/a/20261214A0FVCD00)

### 4.6 三美德与心智

借 Perl 三美德重释 Grok Bot 使用：**懒惰**（能自动化的不手动）、**不耐烦**（为什么不今天就做、先出可讨论的 demo）、**傲慢/担当**（成果不是亲手做的，也对结果负责）。配套：“不要问该不该做，做完带 demo 回来”；警惕 productivity theater（生产力表演）——花大量 token 搭自动化工厂却没产出，用实际成果判投入是否值得。

来源：[How to be like @poteto](https://thoughtfulbits.ai/how-to-be-like-poteto)；[推文教程](https://poteto.fyi/en/prompts/)

---

## 五、Bot 设计方法（面向所有人）

源自 Automate Anything 与 14 Best Bots 实演，是她给非工程师的完整路径。

### 5.1 自动化 = 目标 + 过程

目标是终局想要什么，过程是怎样到达。填表、发邮件是步骤不是目标。先问：这流程为什么存在、在业务里处于什么位置？从目标出发，避免无意义自动化。给 Bot 目标时让它自选名字头像，把责任锚定在身份上；说不清目标就让 Bot 访谈你。

### 5.2 语音倾倒 + 复述确认

用语音讲 5—10 分钟：平时怎么做、看什么信号、用哪些应用、怎样验对、信息从哪来、反馈从哪来。不必整理。然后强制复述：

> 先别动手。用你自己的话说：我的目标是什么？要解决的问题是什么？哪些地方不确定？

她最常用的一句技能 `/in-your-own-words` 只有一句话，Latent Space 上称最爱技能，因为“瓶颈已经变成意图”。校正理解在开工前，偏差拦在最便宜处。注意边界：语音适合倾倒原始上下文，深思考与关键写作她仍手打——打字的摩擦逼出清晰，写作即思考，她不让 Bot 代写自己的帖子文档。

### 5.3 教隐性判断

把老手直觉显式化：哪家服务慢、谁能接哪类活、何时留缓冲、冲突时信哪边。用真实案例（含出错与例外）考 Bot 会怎样处理；让 Bot 反问你漏了什么；让 Bot 审计流程对目标是否可优化。

### 5.4 反馈回路与唯一 ID

把 Bot 接入反馈源（邮件、评价、社交提及），让它自己拉反馈改进。用唯一 ID（客户号、邮箱、订单号、零件号、条码、员工号）跨系统缝合数据。

### 5.5 四步建信任

1. **看着做**：第一次盯着完成，即时纠错。
2. **存成技能**：把输入、步骤、标准、例外固化。
3. **验证一次成**：下次只给技能名，不补充说明也能做对。
4. **设为例行**：稳定后才定时/事件触发。频率克制：每小时或每天几次通常够，别为“主动”每 15 分钟跑一遍。

涉及钱、发布、对外发言，加一条：先提案、批准、再执行。

### 5.6 好 Bot 的四条规则（Dr Eggbot 标准）

负责一件事；表达方式一致；写明不能做什么；只配需要的工具。少而精；成功做法存技能；补工具与业务背景；找仍由人搬运的步骤；机械重复改脚本；团队共享复用。角色说明模板：“负责哪些工作、绝对不能做哪些事、需要哪些工具、还缺哪些偏好信息。”名字好记是加分，职责边界先行。

Dr Eggbot 还做审计：回顾聊天里的纠正与误解，查闲置/高耗例行任务。技能定期精简，不每遇一问题永久加一段说明。

### 5.7 团队组织

先把一个主 Bot 用透，职责太杂再拆。扩大后人主要和幕僚长交互，由它找负责人派活。Bot 间直连交换上下文：工程角色去问反馈 Bot，再带修复方案回来；PM/设计/工程 Bot 同群辩论。她的编制示例：幕僚长（路由）、Matcha 工程负责人（零代码，只拆解分派）、工程 Bot（监督云 Agent）、测试/eval Bot、Dr Eggbot（设计审计）、Tsuki 旅行助理（订前暂停确认）、社交反馈 Bot。发布自动化案例：Sandcastle 发布经理 + Poteto 工程师 Bot，她说“cut a release”，约 10 个 Agent 测试，问题派 Cursor Project 分诊修复（2026-10-06 帖）。

来源：[Automate Anything](https://poteto.fyi/en/articles/automate-anything-with-grok-bot/)；[14 Best Bots 架构](https://theaidrivenmarketer.beehiiv.com/p/how-the-people-who-build-grok-bot-actually-run-it)；[Automating Work](https://www.lzwjava.com/automating-work-with-grok-bot-en)；[例行任务避坑](https://swarm.school/guides/grok-bot-routines-that-dont-go-wrong/)

### 5.8 安全补注（她文章未展开、使用者必须补）

批判性解读指出 Automate Anything 几乎不谈安全隐私。实操必须自加：SSO/passkey/验证码/银行卡由人接管；发送、发布、付款、删除、改权限、碰生产、接受法律条款设审批边界；审批只控制拟议动作，不撤销已完成工作；Bot 读收件箱/网页即读任何人可写文本，提示注入风险只能降低不能消除。

来源：[Semanalia 批判解读](https://semanalia.com/posts/021-automate-anything-with-agents/)

---

## 六、工程方法（pstack 全栈）

### 6.1 验证技能：关键基础设施

定义：Agent 能自证做对，就能一直干到成功，人退出瓶颈位。每个应用建一个验证技能：`/create-verification-skill` 访谈仓库（不是访谈你），产出 Launch / Doctor / Drive / Evidence / Cleanup 五段 + Feature Map，并端到端自证一次。

- **Build the Lever**：给工具不给散文。做小而 agent 友好的 CLI 脚本化交互：可组合（深模块）、破坏命令带 --dry-run、子命令渐进披露、错误信息告诉下一步、--help 丰富、输出机器可读 JSON。
- **Feature Map**：用户视角的功能地图——功能是什么、用户怎样到达、CLI 怎样驱动、证据是什么、尖锐边缘在哪。物化记忆；代码库本身是终极记忆。
- **选可调试技术栈**：Electron/Web 用 CDP，iOS 用模拟器。
- **云 Agent 优于本地 worktree 堆叠**：有真电脑、能装依赖跑应用录屏；首次构建后快照加速。本地并行约 10 个封顶。
- **维护即基础设施**：`/maintain-verification-skill` 至少每日跑（例行任务/自动化）；`/swarm` 扇出云 Agent 做验证、性能确认、模糊回归；接例行任务自动复现用户报告甚至修复。
- **证据胜解释**：截图录屏胜过听起来合理的说明。长任务用只追加决策日志（决定/理由/证据/结果），结束与 transcript 对账，派异模型家族 Agent 审流程。`/show-me-your-work`。
- **每步可停线**：分诊可判非 bug，复现可判不能复现，修复可判太冒险。能停线的循环才值得放手。
- **token 预算倒挂**：她引 Cindy Sridharan 约 70% 日 token 花在验证，自己称大部分 token 用于验证。生成便宜后，验证是主成本也是主价值。

来源：[pstack Pt. 1](https://poteto.fyi/en/articles/the-complete-guide-to-pstack-pt-1/)；[验证技能实测](https://agentspoon.com/en/verification-skills-pstack/)；[验证与交付](https://pstack.ganhai.cloud/en/skills-zh/official-guide/06-verify-and-ship/)

### 6.2 规划：用代码思考，不用抽象文档

Pt. 2 主题“监督比你聪明的人”：验证解决后，下一个问题是到底建什么。

- 先建心智模型：`/how`（机制）、`/why`（历史）、`/teach`、`/recall`，做可压缩可迁移的理解，防自信瞎编。
- 原型先于计划：一次性原型 + `/architect` 多模型竞技场，并行候选设计（常跨模型家族），异模型交叉评审打分；设计错了整套推翻。
- 间接提示：不直接命令，先让它复述、解释、给方案，借它的智能补你的盲区。
- 词汇即能力：2026-12-02 帖“学新词，你只能要求你能想象的”——coyote time、hitstop、perceived latency、optimistic UI、graceful degradation、progressive disclosure、information scent、liveness、deadlock freedom、linearizability 等。一个精准术语能承载整个方向。缺词 /reframe，太浅 /sharpen。
- 妄想式提示：2026-11-28 帖“提示应带点妄想”——100 倍快、删一半代码库不破功能、把修过的 bug 全变属性测试、找隐含不变量并证明或找反例。温和目标只换小修小补；近乎荒谬但带硬验证底线的目标，逼模型重审算法与架构。
- empirical 作弊码：提示里撒 “empirically / prove empirically”，要真实输出不要构建日志。

来源：[pstack Pt. 2](https://poteto.fyi/en/articles/the-complete-guide-to-pstack-pt-2/)；[推文教程](https://poteto.fyi/en/prompts/)；[规划章](https://yuchao-wang.netlify.app/notes/agent-playbook/poteto/planning/)

### 6.3 纠正阶梯与反 slop

每次纠正问：怎样消除这次纠正？优先级：改结构让正道最易 → 自动检查拦截 → 沉淀技能 → 人工逐次检查。`/correct` 把反复错误上移成架构约束/类型/lint/测试；lint 诊断要写明修法，替代注释。

配套纪律：`/no-comments` 禁借口注释；`/no-prose` 审计全部 agent 面向散文（AGENTS.md/技能/规则/架构文档），能删删、能变代码变代码，剩余用盲化消融 eval 证明值不值上下文——预注册淘汰规则、隔离复刻、异模型盲评。技能改动先 eval 再信任，可 hill-climb。技能 opt-in 不常驻挤上下文；她预期模型变强后 pstack 会缩小甚至消失，指令从具体操作提炼为通用原则。

Clean Code 先验更新：为人类阅读舒适的多层间接有真实运行时成本，Agent 不按人类方式读维护代码；文件路径编码运行时约束（如.hot.ts）；警惕“最快小修”陷阱；有主见的大公司 brownfield 仓库（原为初级工程师设防）反而比无护栏 vibe-coded greenfield 对 Agent 更友好，greenfield 第一天就要硬结构。

来源：[代码园艺章](https://yuchao-wang.netlify.app/notes/agent-playbook/poteto/gardening/)；[Field Manual](https://poteto.fyi/en/)；[How to be like @poteto](https://thoughtfulbits.ai/how-to-be-like-poteto)

### 6.4 形式化与属性验证

验证技能证明你驱动过的路径；形式化证明属性：TLA+ 查状态机不变量，Lean 证算法性质，Bombadil 做属性式 UI 测试/模糊。State Chart 技能从用户视角可视化状态机。她的限定：形式化不能保证无 bug，只证明代码在 stated assumptions 下符合 spec，而 spec 是人写的、可能写错。

来源：[XiaoHu 解读](https://xiaohu.ai/en/article/lauren-tan-all-code-is-slop/)；[poteto Principles](https://www.nitter.gq/rae1101x/article/2122108077071872129)

### 6.5 并行、过夜与自合并

- 从零技能起步，按失败证据加；并行前先单 Agent 可信。
- 协调者不写代码；云 Agent 各自电脑；按模型强弱分工（主 Agent 推理审查，规格明确的代码给快模型，散文判断给思考模型，/setup-pstack 选）。
- 过夜契约四件：目标、可判定完成条件、预答权限问题、决策日志 + 卡住逃生口。时长不是完成条件。
- 自合并门槛：写 PR 的 Agent 不凭自己 verdict 合并；独立验证群对确切 patch 给干净结果 + rebase 后 CI 过，才合并。她睡时合并、早上抽样看历史；反馈流水线保留一小时否决窗（其特定环境安排）。审查从逐行前置变抽样后置，前提是环境已收紧。
- 倒推问题：“怎样才能让 Agent 合并自己的代码？”是她称 2000+ PR 的大解锁。

来源：[pstack 合并机制](https://developer.tenten.co/pstack-verification-agent-merge)；[Matt Pocock 分析](https://mwolf.dev/library/live-poteto-creator-of-pstack-on-shipping-1-000-s-of-pr-s-a-month-at-spacex/analysis)

### 6.6 软件工厂批判

工厂 = 触发器（邮件/webhook/崩溃/cron）+ Agent 循环。内循环没产出可自验证的好代码前，自动化只放大 slop。先有用户、先修验证，再谈工厂。可观测性与反馈回路决定工厂值不值得建。编程语言本身也是 Agent harness 的一部分。

来源：[软件工厂视频](https://www.youtube.com/watch?v=7_kbBlaCQ9k)；[论战整理](https://wayne.is-a.dev/blog/poteto-software-factory/)

---

## 七、观点集（她的判断）

1. 工程师的新工作：产量暴增时维持甚至提升质量；投资 Agent 的环境，建立信任。
2. 代码库是 Agent 的记忆与最大输入；技术债会被复制放大，清债是杠杆。
3. 模型写代码越来越快，瓶颈变意图传递；领域专长更值钱，不是贬值。
4. 写作即思考；写得好的人指挥 Bot 也好；词是人与精灵之间的接口。
5. 不要问该不该做，带 demo 回来；先做可讨论的东西。
6. 一切都是开发者体验；给 Agent 与人相同的信号工具。
7. 内部没找到 PMF 的功能不发布；做出来给同事试，数据决定去留，发布了也可撤。
8. Bot 协作难点在身份与组织关系理解；模型还不懂谁是谁、谁向谁汇报。
9. 非工程师的 iPhone 时刻已至：聊天入口 + 云电脑 + 模板市场，把自动化给普通人。
10. 手写代码手艺消退值得哀悼、不应羞辱哀悼者；编程活在模型权重、框架语言与自然语言表达意图的新一代建造者中。

来源：[Latent Space 中文整理](https://news.qq.com/rain/a/20261214A0FVCD00)；[Coding is dead, long live Coding](https://poteto.fyi/en/articles/coding-is-dead-long-live-coding/)；[推文教程](https://poteto.fyi/en/prompts/)

---

## 八、可直接套用的模板

### 8.1 第一个 Bot 开场

```text
我是，主要负责，流程是。
请结合我连接的应用，找出可交给你的工作，按节省时间排序，
每项说明做法与还缺什么。最后用你自己的话复述我的工作和目标，先别执行。
```

### 8.2 目标交接（Automate Anything）

```text
Hi Potato，这个目标由你负责：<目标>。请根据它给自己选名字和头像。
这是我平时的做法：<语音倾倒过程>
先复述你理解的目标与过程，我确认纠正后再开始，不要直接执行。
对照我的原目标审计这个流程，有更高效的做法告诉我。
我漏了什么？请访谈我：怎样判断、信息在哪、何时该问我。
```

### 8.3 工程任务（pstack 式）

```text
/poteto-mode 读这个 Slack 线程。用你自己的话、 plain English 复述
你认为我的目标和底层问题是什么。先别执行。
（确认后）/poteto-mode 用验证技能复现；能在 main 复现就修复，
给我视频和截图作证据。完成条件：<可判定标准>。
```

### 8.4 过夜契约

```text
我要睡了。自主推进到每个 fixture 都过，不要停。
权限问题按 <预答> 处理。留一份我早上能审计的决策日志：
每条记决定、理由、证据、结果。卡住超过 <条件> 就停并说明。
```

### 8.5 散文审计（2026-12-03 帖）

```text
审计本仓库全部非结构化 agent 面向文本（AGENTS.md、技能、规则、
架构/spec 文档），尽量替换为可执行代码、类型、lint 与测试。
盘点分类：复述代码的删；可机械执行的转检查后删散文；
不可约判断才保留且须简洁。剩余文本用盲化消融 eval 证明
值不值上下文，预注册淘汰规则，不达标就删。
```

### 8.6 纠正上移

```text
/correct Agent 总是 <反复错误>。不要只改这一处：
先改结构让正道最易，其次类型/lint/测试拦截，
lint 诊断写明修法，最后才考虑技能或散文。
```

---

## 九、七天落地计划（综合她的顺序）

- **第 1—2 天**：选一件边界清楚的事，一个 Bot 看着做；连应用、介绍自己、语音倾倒、复述确认。
- **第 3 天**：把做顺流程存技能，补工具、判断标准、例外。
- **第 4 天**：只给技能名验证一次成；失败就改环境，不加散文。
- **第 5 天**：设低频例行（每天几次内），加证据交付与叫停点；钱/发布类先提案批准。
- **第 6 天**：工程侧建验证技能 + 小 CLI + Feature Map；非工程侧让 Dr Eggbot 审计 Bot 与例行成本。
- **第 7 天**：复盘：我还在搬运哪一步？哪次纠正可上移成检查？产出证据值不值 token？再决定拆第二个 Bot 还是扩大频率。

顺序铁律：先确认做得对，再让它重复做对；之后才扩大分工、延长运行。

---

## 十、局限与误读警告

1. PR 数是自述且大半园艺维护，不等于功能数、价值或质量审计；revert 率同样自述。
2. 方法高度依赖可验证领域与强基础设施（云 Agent、CDP、CI、内部框架）；不可逆/高风险领域（数据丢失、付款、对外发布）不能照搬自合并与否决窗。
3. 她为自家产品写指南，存在利益相关；Automate Anything 安全面薄，需自补审批与注入防护。
4. 形式化验证证明符合 spec，不证明 spec 正确。
5. 技能与散文会过期、烧 token；没有 eval 的技能库是负债。她本人预期 pstack 随模型变强而缩小。
6. 中文整理与自动转写可能有词误；关键数字与引文回一手源复核。

---

## 附：阅读顺序推荐

1. 入门（非工程师）：Automate Anything → 14 Best Bots 视频 → 四步建信任实操。
2. 工程入门：Loops You Can Trust → pstack Pt. 1 → 建验证技能。
3. 进阶：pstack Pt. 2 → 2500 PR 演讲 → Matt Pocock Q&A。
4. 体系：All Code Is Slop（17 分钟）→ Software factories 直播 → Latent Space。
5. 工具：装 pstack，先 /setup-pstack，再 /create-verification-skill；Bot 侧先 Dr Eggbot。

核心书单：Andy Grove《High Output Management》——限制步骤、吞吐、质量控制、管理杠杆、任务相关成熟度，几乎一对一映射 Agent 管理。她在 Loops You Can Trust 开篇引用，2026-11-30 再次推荐。见 [Field Manual](https://poteto.fyi/en/)
