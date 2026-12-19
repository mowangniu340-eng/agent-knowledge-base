# Grok Bot 应用宝典手册

> 全网教程与实战案例总结 · 2026-12-16 整理
> 对象：xAI / Cursor 的 Grok Bot（2026-08-11 beta），不是 X 上 @grok 回复机器人。
> 证据说明：每节标注来源链接；案例效果多为当事人自述，未独立验证；价格/计划变化频繁，以官网为准。

---

## 一、一句话心智模型

**一台共享云电脑，多个专职 Bot，先手动跑通，再冻结成技能，最后排成例行任务。**

Field Manual 的总结最精炼：一个 Chief 先行，手动把活干到无聊，冻结成 skill，排 schedule，发送/花钱/发布留在审批之后，连接器同步要批量，否则额度一周烧光。来源：https://mikesblogdesign.com/grokbotfieldmanual/

三条铁律：

1. **一台电脑，多块屏幕**：所有 Bot 共享同一台持久 Linux VM 的文件、浏览器会话、登录态和 CLI 凭据；屏幕是工作面，不是安全边界。来源：https://mikesblogdesign.com/grokbotfieldmanual/ ；https://grokmag.com/grok-bot/limits/
2. **阶梯不跳级**：一次性任务 → 纠正后的任务 → 保存技能 → 测试过的例行任务 → 团队。恐怖故事都始于把第一次尝试直接排程。来源：https://mikesblogdesign.com/grokbotfieldmanual/
3. **一个 Bot 一份工作**：“万能助手”积累的上下文无法迁移；“人才侦察”“费用管家”“Bug 复现”各自积累记忆和偏好，越用越值。来源：https://mikesblogdesign.com/grokbotfieldmanual/

官方上手路线也是三步：先让 Bot 当助手 → 重复的事交专职 Bot → 大目标交 Bot 团队，每步停下来等你审核。来源：https://studygrokbot.com/zh/issues/2026-11-18/

---

## 二、上手配置（一个下午版）

### 2.1 前置条件

- **付费计划**：2026-10-12 后新用户走 The X Subscription，Premium（$30/月）、Super、Ultra 及团队席位含 Grok Bot，Free/Plus 不含；老路径：任意付费 Cursor 个人计划、Cursor Teams、绑定的 SuperGrok / SuperGrok Plus / Heavy / X Premium+。来源：https://thebestsuperintelligence.io/grok-bot/how-to-use-grok-bot ；https://www.grokbotwiki.com/guides/getting-started
- **桌面 App**：x.ai/bot 下载 Mac/Windows/Linux 版；手机能建 Bot 和审批，但编辑例行任务、录制教学需桌面端。来源：https://www.aiwithadele.com/guides/set-up-grok-bot
- **Cursor 账号登录**，且 Legacy Privacy Mode 必须关（Bot 需要云存储）。来源：https://www.aiwithadele.com/guides/set-up-grok-bot
- **绑定不可逆警告**：SuperGrok/X Premium+ 链接到 Cursor 账号是永久的，邮箱不能改，先想清楚用个人还是公司账号。来源：https://oakmega.com/en/blog/grok-bot-tutorial

### 2.2 七步顺序（顺序本身就是方法论）

1. 安装并登录，确认 App 显示你的计划。
2. 把系统自动创建的第一个 Bot 改名，只给它**一个工作**（点聊天顶部名字改）。来源：https://thebestsuperintelligence.io/grok-bot/how-to-use-grok-bot
3. 第一条消息写清：角色、可用来源、审批边界，并让它记住。来源：https://botinpractice.com/cases/blog-botplainly-setup-guide/
4. 给一个**可验收的小任务**：结果能对照原文核对，且不改变聊天之外的任何东西。例：读过去 24 小时未读邮件，输出表格（发件人/一句话摘要/是否需今天回复）。来源：https://grok-bots.com/how-to-use-grok-bot
5. 登录类步骤自己接管：密码、验证码、CAPTCHA 出现时打开 Agent Computer 接管输入，再交还控制；或存入 Settings → Vault，Bot 看不到保存的密码/卡号。来源：https://www.aiwithadele.com/guides/set-up-grok-bot ；https://jonathanmontoya.com/post/grok-bot-mistakes
6. 认真回答第一次审批（Allow once / Deny），这是调教边界的开始。
7. 第二次干净跑通后，才设例行任务（View conversation details → Routines，有成功/失败历史）。来源：https://www.aiwithadele.com/guides/set-up-grok-bot

### 2.3 判断什么值得自动化

Miles Deutscher 的规则：一周撞上你 5 次以上、且不需要判断力的事，才是候选；从一个 Agent 干一件事开始，不要一上来组“军团”。来源：https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases

---

## 三、多 Bot 分工

### 3.1 先建 Chief of Staff，不要先建五个

xAI 企业 GTM 打法和所有活过第一周的配置都是：先一个 Chief，把工作全量倾倒给它（项目、工具、重复杂务、截止日），让它审查已连接应用，提议最有用的 3 个专职 Bot、插件和自动化，你批准而不是自己发明。来源：https://mikesblogdesign.com/grokbotfieldmanual/

### 3.2 描述字段就是全部配置

Bot 的 Description 是行为所在：持久规则写进描述（“未经批准永不发外部消息”），当下任务写进对话。Grok Bot 按描述路由分工，所以每个专职 Bot 的描述要写成岗位说明书：负责什么、交接给谁、产出格式、自己的审批门。来源：https://groktemplates.dev/templates/one-prompt-agent-team ；https://www.aiatworkplaybook.com/w/wf-227-set-up-a-chief-bot-that-hands-work-to-specialist-bots

### 3.3 协作机制

- 群聊里 2–6 个 Bot 围绕共享目标轮流协作、可见交接；也可异步互发消息。账号上限 50 个 Bot + 群聊合计。
- Bot 间消息是纯文本：截图/图表要直接发给需要看的那个 Bot。来源：https://blog.simi.studio/en/posts/grok-bot/
- 交接文件放共享 `/workspace`，一事一文件（简报/草稿/来源/决策日志），不要依赖聊天历史。来源：https://www.aiatworkplaybook.com/w/wf-227-set-up-a-chief-bot-that-hands-work-to-specialist-bots
- 大规模（30–50 Bot）时拆双主管：GTM 主管管活动/回复/内容，运营主管管名单检查/CRM/客户报告；小团队一个主管够。来源：https://botinpractice.com/cases/x-michlieben-cold-email-70k/
- 防冲突：每个专职 Bot 只向自己的 Chief 汇报一份结果，不抄送你和别的 Bot（ONE OWNER 规则）。来源：https://uknowhow.ai/use-cases/grokbot-paulshipsai-25700807/

### 3.4 典型团队编制（案例）

8 Bot 外联团队：Jacob 分派任务、Mark 定 ICP 与活动、Cody 建名单、Pradeep 富集数据、Bobby 写文案、Sally 2 分钟内回意向线索并跟进 4 次、Reid 写通话简报、Harper 管 CRM；人工只查三处：名单、抓取数据、文案。来源：https://oneaway.io/blog/grok-bot-outbound

---

## 四、技能录制（Skills）

### 4.1 技能是什么

可复用的做事说明：步骤、决策规则、预期产出、安全边界。存在全账号共享的私有技能库，调用时按名字点名。一个好技能写清六件事：何时用、需要什么输入与权限、工作顺序、如何验收、返回什么、什么需审批。来源：https://www.grokbottemplates.dev/guides/grok-bot-skills

### 4.2 三种制作方式

1. **聊天里先做对一次**，再让 Bot 保存为技能。来源：https://www.grokbottemplates.dev/guides/grok-bot-skills
2. **Teach a task 录制**：桌面端一对一聊天打开电脑视图，选 Teach a task，描述目标，亲自把浏览器流程走一遍；录制上限约 10 分钟可见操作（不录麦克风），编译成技能草稿。来源：https://blog.simi.studio/en/posts/grok-bot/
3. **文字定义**：直接口述流程让它存。例：“把刚做的变成技能叫 Weekly Competitor Check：打开表格里每个 URL，记录计划名和价格，变化标黄，最后给我三行摘要。”来源：https://grok-bots.com/how-to-use-grok-bot

### 4.3 技能纪律

- 录制产物是**草稿不是生产自动化**：审一遍、删冗余点击、用安全样本测过，再上例行任务。来源：https://blog.simi.studio/en/posts/grok-bot/
- 好技能短而具体：一个输入、固定顺序、明确产出；流程太长就拆。来源：https://grok-bots.com/how-to-use-grok-bot
- 导入的技能先读再用：没读过的指令可能做你没预期的事，且它离你最敏感的登录只有一跳。来源：https://www.grokbottemplates.dev/guides/grok-bot-skills ；https://mikesblogdesign.com/grokbotfieldmanual/
- 团队可发布私有技能给队友（Connect apps → 打开技能 → Publish）。来源：https://www.grokbottemplates.dev/guides/grok-bot-skills

---

## 五、例行任务（Routines）

### 5.1 触发方式

不止定时：webhook、发到 Bot 专属邮箱的邮件、新 Gmail、Slack、GitHub、Teams、Linear 事件，或盯住某个应用/网页变化的检查；在 X 上回复任意帖子 @bot 可转交主 Bot。每 Bot 上限 50 个例行任务。来源：https://kitrank.dev/how-to/how-to-set-up-grok-bot-agents.html

### 5.2 频率即成本

- 每次运行都花额度：每 5 分钟一次 ≈ 每小时一次的 12 倍；从每天/每周起步，不要每小时。来源：https://learnaicases.com/tools/grok-bot ；https://grok-bots.com/how-to-use-grok-bot
- 触发器收窄：Slack 频道太吵会为无关消息反复唤醒 Bot，限定频道 + 关键词。来源：https://jonathanmontoya.com/post/grok-bot-mistakes
- 一次性追踪加停止条件，达成即删。来源：https://learnaicases.com/tools/grok-bot
- “没事就别通知我”：无新东西不出声，是省额度又防打扰的标准配置。来源：https://learnaicases.com/tools/grok-bot

### 5.3 审批与例行任务

例行任务/触发器/其他 Bot 发起的审批请求会过期；发送、发布、付款、删除在 Settings → General → Bot → Custom Rules 加 Ask first；想每次付款都亲自批准，就不要把卡存进 Vault。来源：https://studygrokbot.com/zh/issues/2026-11-18/ ；https://thebestsuperintelligence.io/grok-bot/how-to-use-grok-bot

---

## 六、连接器与 MCP

### 6.1 四块积木

| 积木 | 是什么 | 存放 | 主要风险 |
|---|---|---|---|
| Skill | 可复用做事说明 | 全 Bot 共享私有库 | 没读过的指令乱来 |
| App/插件/连接器 | 到 Gmail/Slack/GitHub 等的结构化连接 | 账号级，所有 Bot 可用 | 写权限：发送/发布/编辑 |
| MCP 服务器 | 按 URL 或命令添加的自定义工具 | 账号级，命令启动的对其他 Bot 也可用 | 陌生人的代码和 Key |
| Routine | 告诉某 Bot 何时跑流程 | 归属该 Bot | 无人值守花额度、乱动作 |

来源：https://www.grokbottemplates.dev/guides/grok-bot-skills

### 6.2 连接原则

- **只连这份工作需要的**，任务需要时再连，不要开局全连。来源：https://thebestsuperintelligence.io/grok-bot/how-to-use-grok-bot
- **连接器优先于浏览器点击**：结构化访问更可靠；连接器令牌留在 Cursor 后端，不下发到 VM。来源：https://www.grokbottemplates.dev/guides/grok-bot-skills ；https://blog.simi.studio/en/posts/grok-bot/
- 聊天里打 @ 把连接器挂到任务上；也可以直接开口让 Bot 装，它会弹出 Connect 卡让你登录。来源：https://kitrank.dev/how-to/how-to-set-up-grok-bot-agents.html
- 注意双路径坑：GitHub 有 Cursor 侧链接 + Grok Bot 自有连接器（还要个人访问令牌）两条路，一个绿勾不覆盖两边；X 需要开发者 bearer token，预留 10 分钟或先跳过。来源：https://mikesblogdesign.com/grokbotfieldmanual/
- 常用一键 OAuth：Gmail、Calendar、Notion；官方连接器还含 Drive、Slack、Linear、Outlook、Teams、Salesforce 等（以 Connect apps 目录为准）。来源：https://mikesblogdesign.com/grokbotfieldmanual/ ；https://kitrank.dev/how-to/how-to-set-up-grok-bot-agents.html
- 自定义 MCP 必须公网可达或隧道穿透；导入模板时自定义 MCP、脚本、代码不会带过来，需自己重装。来源：https://www.grokbottemplates.dev/guides/grok-bot-skills

---

## 七、真实应用案例

> 效果数字为当事人/厂商自述，未独立验证；注意区分演示与生产。

### 7.1 办公与个人效率

- **收件箱管家**：登录邮箱，摘要需回复的、起草回复（本人发送）。来源：https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases
- **早间会议准备**：每天查日历，拉相关笔记和上下文，会前备好。来源：https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases
- **隔夜 Slack 分诊**：汇总离线期间消息，分紧急/可等/需你回复。来源：https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases
- **会议纪要**：主持人放行后加入 Google Meet/Zoom/Teams，记笔记、在会议聊天答疑、会后发纪要与行动项（需 Team/Enterprise/Ultra/Super 计划）。来源：https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases
- **每日 open loop 报告**：Steve Hunsaker 的 Bot 每天读 CRM、电话系统、公司邮箱，列出所有未闭环事项（没发的报价、没打的回电、忘掉的承诺），只读、按优先级排序，团队照单干。来源：https://thegrokbotguide.com/grok-bot-use-cases/
- **退货窗口与闲置礼品卡**：读订单确认、收据、礼品卡邮件，列出退货截止日和未用礼品卡，最近到期排前。来源：https://thegrokbotguide.com/grok-bot-use-cases/
- **订阅与支出审计**：查账户和邮件收据，标记异常支出和失控订阅。来源：https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases
- **个人 CFO 日报**：读组合/财务数据，给隔夜变动、重大事件、是否需关注（例：“Jonathan” Bot）。来源：https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases
- **家庭厨房看板**：Redditor 让 Grok 做家庭日历+家务 App，Bot 部署到 Cloudflare、喂日历和邮件提醒、推送更新到旧 iPad。来源：https://usecases.sh/agents/grok-bot
- **第二大脑**：3 个例行任务（每晚 23 点把标 Brain 的邮件分类存档、平日 17 点更新“最近在忙的 5 件事”、周日 18 点汇报本周变化与你决定过却忘了的事），无新东西不出声。来源：https://learnaicases.com/tools/grok-bot
- **语音随手交代**：iPhone 对 Siri 说 “Send a message in Grok Bot” 口述笔记，晚上例行任务统一处理；或把动作按钮绑到 Start voice chat。来源：https://learnaicases.com/tools/grok-bot

### 7.2 销售与增长

- **5 Bot 冷邮件机构**：GTM 主管 + 名单/活动/回复/CRM 四工人，约 60 天跑 25 个活动、7 万封邮件、成交 3 单（自述）。节奏：每天 9 点加新线索、每周二上 2 个新活动、每周五复盘报告；活动流程 8 步、第 7 步人工签核。CRM Bot 补录漏进 CRM 的线索，被称为最大省时点，可靠性约等于销售自己更新 CRM。来源：https://botinpractice.com/cases/x-michlieben-cold-email-70k/
- **8 Bot 外联约 27 个会**：见 3.4；关键规则是意向线索 2 分钟内回复 + 跟进 4 次；自述以 $200/月订阅替代约 $5,500/月人力。来源：https://oneaway.io/blog/grok-bot-outbound
- **单 Bot 获客**：一个 Agent 管全流程，Leadsforge 找名单、Salesforge 做多渠道触达，Grok 做判断；自述一轮回复率 38%，定位是“外联流程的操作员，不是完美线索/文案的魔法来源”。来源：https://www.salesforge.ai/blog/grok-bot-lead-generation
- **Speed-to-lead Bot**：Usman Kayani 的销售 Bot 为每条新线索在 Slack 发简报并追踪首次拨打速度，慢了就催；自述工作时间平均首呼从 24 分钟降到 94 秒。来源：https://thegrokbotguide.com/grok-bot-use-cases/
- **AI 电话接待**：Retell AI 演示中 Bot 为虚构 HVAC 公司搭四层语音接待（接电话、订日历、识别紧急、回呼网页线索），每层用真实通话测试。注意这是演示。来源：https://thegrokbotguide.com/grok-bot-use-cases/
- **酒吧外呼**：Just Dough It 用 Dream MCP 在 GrokBot 内跑外呼，4000 家酒吧、测试批 30 家 £15 上限先行，结果回写 Attio CRM；厂商案例，自述 £1.60/正向结果。来源：https://usedream.ai/connect/case-studies/just-dough-it
- **报价回信草稿**：平日 6:30 查询价信、整理需求、草拟带价格区间的回复，等批准才发；作者称是其设过最有用的例行任务。来源：https://learnaicases.com/tools/grok-bot

### 7.3 开发与内容

- **邮件简报转开发任务**：协调 Bot 有专属邮箱，把客户简报转成规格 + 评审卡，启动 Grok Build 云 Agent 在独立分支开发，再对照需求核查前后截图。来源：https://thegrokbotguide.com/grok-bot-use-cases/
- **72 小时做游戏**：三名 xAI Grok Bot 工程师直播用实现-验证 Bot 流水线从空仓库交付游戏 Thursday Arena，433 个 PR、上线日约 4000 局。来源：https://usecases.sh/agents/grok-bot
- **PR 牧羊犬舰队**：SpaceXSI 工程师用工程师 Bot 舰队管理云 Agent、闭环反馈、运营迷你组织——“用 Grok Bot 造 Grok Bot”。来源：https://agentworkatlas.com/tools/grok-bot/en/
- **手机指挥副项目 10 天**：开发者短信指挥 Bot 项目经理跑 ZedKit，1541 个 Agent 会话、64% 是代码评审、按标价约 $1,390；提醒成本与产出质量需自评。来源：https://usecases.sh/agents/grok-bot
- **YouTube 频道研究**：扫频道找异常爆款、分析字幕、提议衍生选题。来源：https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases
- **CapCut 草稿直写**：Bot 不开 CapCut，直接把时间线写进草稿文件，打开即是可编辑草稿。来源：https://thegrokbotguide.com/grok-bot-use-cases/
- **语音指挥 Claude Code**：tmux 里开 Claude Code，Bot 往里打指令并读回输出，你语音下令、屏幕看过程、Bot 语音简报。来源：https://learnaicases.com/tools/grok-bot
- **Point and Chat**：macOS 选中 Slack 线程/表格/日历某天，直接问 Bot，不切应用不粘贴（1.11.1 官方更新）。来源：https://thegrokbotguide.com/grok-bot-use-cases/

### 7.4 生活与硬件

- **家庭光伏电池**：给 Bot 一个限定范围的 Victron 访问令牌，语音设离网告警、报本周电费、做坏天气前充电的风暴模式。来源：https://thegrokbotguide.com/grok-bot-use-cases/
- **十 Bot 个人团队 + 评审 Bot**：Rubenstein Meade 用十个 Bot 做比价、eBay、优惠券、App 构建，另设评审 Bot 记录故障。来源：https://usecases.sh/agents/grok-bot

### 7.5 案例库入口（继续挖）

- 201 个用例索引（每条链回原帖）：https://thegrokbotguide.com/grok-bot-use-cases/
- 124 个案例目录：https://agentworkatlas.com/tools/grok-bot/en/
- 29 个真实案例：https://usecases.sh/agents/grok-bot
- 中文案例库（15 则）：https://learnaicases.com/tools/grok-bot
- 中文每日技巧刊：https://studygrokbot.com/zh/issues/2026-11-18/

---

## 八、避坑清单

### 8.1 额度坑（最常见）

- 周额度按 Agent 步数和 token 计，无固定任务数；有用户 6 个 Bot 第一天用掉约 42% 周额度，单负载吃掉半周；Bot 互相评审会循环烧到 100%。来源：https://grokmag.com/grok-bot/limits/
- 2026-11 初多名订阅者称周额度消耗明显变快，官方称在修 token 效率并于 11-09 全员重置——beta 期规则会变。来源：https://grokmag.com/grok-bot/limits/
- 对策：先一个 Bot 观察几天额度表再加排程；禁止 Bot 互查循环；连接器同步批量做；提前决定是否开付费超额。来源：https://grokmag.com/grok-bot/limits/ ；https://mikesblogdesign.com/grokbotfieldmanual/
- 模糊指令会让 Bot 陷入烧额度的循环；部分站点封云电脑 IP。来源：https://www.aiwithadele.com/guides/set-up-grok-bot
- 一个无尽长聊天每轮重读全对话，越聊越慢越耗周额度——新工作开新聊天。来源：https://grok-bots.com/how-to-use-grok-bot
- Bot 间聊天每个都唤醒各自上下文，一件事多处花额度，交接保持短。来源：https://jonathanmontoya.com/post/grok-bot-mistakes

### 8.2 安全坑

- 共享登录：一个 Bot 登录的站点所有 Bot 都能用；同站点不能同时两个不同账号；删 Bot 不清它留在电脑上的东西。来源：https://grokmag.com/grok-bot/limits/ ；https://jonathanmontoya.com/post/grok-bot-mistakes
- 只连工作需要的、能只读就只读、不用就断开，资金和管理员账号非必要不进。来源：https://grokmag.com/grok-bot/limits/
- 密码/卡/Key 永不粘进聊天，用 Vault 和密钥卡。来源：https://jonathanmontoya.com/post/grok-bot-mistakes
- 导入技能/模板先读全文；分享链接发布的是配置公开副本（身份/描述/技能/例行任务），VM 与凭据不共享，但配置本身可能含敏感规则。来源：https://blog.simi.studio/en/posts/grok-bot/
- “Stop now”只停后续步骤，不回滚已发消息/已改文件。来源：https://blog.simi.studio/en/posts/grok-bot/

### 8.3 可靠性坑

- 浏览器层最脆：配置重置、长会话崩溃、站点封云电脑/AI Agent；2026-10-15 有广泛传播的帖子称 Amazon 阻止 Grok Bot 下单。来源：https://grokmag.com/grok-bot/limits/
- 适合：已用应用间的重复行政活；不适合：小计划上许多 Bot 全天跑、强依赖单一被封站点的下单/发送。来源：https://grokmag.com/grok-bot/limits/
- Bot 停回时先查官方故障排查，不要急着重置电脑或重装。来源：https://jonathanmontoya.com/post/grok-bot-mistakes
- 定期问 Bot“你记住了什么”，审查记忆。来源：https://jonathanmontoya.com/post/grok-bot-mistakes

### 8.4 十大新手错误速查

一个 Bot 干所有事、没手动跑通就自动化、提示词模糊、没停止点、例行任务太频、触发器太吵、密钥进聊天、共享电脑乱登录、从不查记忆、Bot 互聊不停。修复：一个 Bot 一份工、先手动、写清产出与停止点、从每天/每周起步、收窄触发、用 Vault、连接器优先、查记忆、交接从短。来源：https://jonathanmontoya.com/post/grok-bot-mistakes

---

## 九、提示词模板库

> 以下为公开模板的中文改写/结构提炼，方括号替换成你的内容；原模板见来源。

### 9.1 Bot 描述模板（岗位说明书）

```text
你是我的[岗位]。你的工作是[一句话职责]。
你负责：[范围]。你交接给：[谁/什么文件]。产出格式：[格式]。
来源只用：[邮箱/文件/网站]。
规则：未经我批准，永不发送、发布、付款、删除；只起草。
遇到[钱/登录/冲突/缺权限]就停下来问我。
```

来源结构：https://groktemplates.dev/templates/one-prompt-agent-team ；https://studygrokbot.com/zh/issues/2026-11-18/

### 9.2 Chief of Staff 两段式（Corey Ganim）

第一段贴进 Bot 描述：锁定三个优先级（顺序严格，报价与产品作为其一）、默认行动只上报真决策、只起草不发送。第二段作首条消息：连接 Gmail/Calendar/Todoist/Notion 等事实来源，先与我锁定三优先级、产品与价格（什么不卖、什么只能我谈）、团队分工，再开始建任何东西。来源：https://groktemplates.dev/templates/exact-chief-of-staff-prompt

### 9.3 一个 Bot 招募整个团队（Atlas 四阶段）

```text
你是 Atlas，我的幕僚长。今天先把自己配置好，再设计我的团队，分四阶段，不许跳过评审点。
阶段1 访谈：最多问5个你推断不出的问题，一次一个。
阶段2 自我配置：在电脑上建 OPERATIONS.md 并保持更新（使命/节奏/升级规则/记忆规则/审批门），先给我看。
阶段3 设计团队：提议恰好4个专职队友，每个写清名字、主要工作（一项功能不是一个部门）、
  描述（负责什么、交接给谁、产出格式、审批门）、首个例行任务。
阶段4 证明：跑一个真实任务端到端，分解、分派、汇总，给我单一答案加一行分工日志。
```

来源：https://groktemplates.dev/templates/one-prompt-agent-team

### 9.4 首个任务五段式

```text
目标：[要什么结果]
来源：[用哪些邮箱/文件/网站]
约束：[格式/长度/不许做什么]
停止点：[到哪一步停下来等我]
验收：[我如何核对，附来源链接]
```

来源结构：https://www.aiwithadele.com/guides/set-up-grok-bot ；https://botinpractice.com/cases/blog-botplainly-setup-guide/

### 9.5 早间简报

```text
帮我做今天的早间简报：查日历和未读邮件，
只列需要我处理的事，按紧急程度排序，每条一句话加建议动作。
不要发送任何东西。
```

来源：https://studygrokbot.com/zh/issues/2026-11-18/

### 9.6 收件箱管家（每天 9 点例行任务）

```text
每天早上9点整理邮件：电子报和收据直接归档；
每位客户先草拟回信，限4句，不用客套开场；
截止日、账单、法律相关置顶；[会计师/房东]的信永不归档；
碰到钱或登录就停下来问我。最后发送的永远是我。
```

来源：https://learnaicases.com/tools/grok-bot

### 9.7 主管分派模板

```text
你是我的幕僚长 Bot。你不亲自干活：分派给专职 Bot、检查回件、只把需要决策的给我。
要跑的流程：[例：每周一研究X，起草一页更新，核查事实，把草稿给我]
1. 先提议需要的专职 Bot（不超过3个），各一句话岗位说明，等我批准再建。
2. 所有交接放 /workspace/[团队名]/：简报、草稿、来源、决策日志各一文件，不依赖聊天记录。
3. 每件活过三检才到我这：来源真实且新、说法与来源一致、不可逆动作等我。
4. Bot 可自主研究/起草/摘要/核查；发送、发布、花钱、签署、删除等我批准。
5. 每轮后5行汇报：做完什么、卡在哪、哪个交接要改。
```

来源：https://www.aiatworkplaybook.com/w/wf-227-set-up-a-chief-bot-that-hands-work-to-specialist-bots

### 9.8 技能六要素模板

```text
技能名：[名字]
何时用：[触发场景]
输入与权限：[需要什么]
顺序：[步骤1..n]
验收：[如何检查结果]
返回：[产出格式]
需审批：[哪些动作停下来问]
```

来源：https://www.grokbottemplates.dev/guides/grok-bot-skills

---

## 十、30 天进阶路线

| 阶段 | 做什么 | 过关标准 |
|---|---|---|
| 第 1 周 | 一个 Chief + 一个可验收任务，连接器只连必需的 | 手动跑通 2 次，结果可核对 |
| 第 2 周 | 把跑通的活存成技能，设每天/每周例行任务，加 Ask first 规则 | 例行任务成功率稳定，额度可控 |
| 第 3 周 | 让 Chief 提议 2–3 个专职 Bot，你批准后建，交接文件进 /workspace | 专职 Bot 各干一件事，不互聊循环 |
| 第 4 周 | 群聊协作跑一个大目标，人工只查关键三处 | 全流程有评审点，无越权发送/付款 |

依据阶梯原则与案例节奏整理：https://mikesblogdesign.com/grokbotfieldmanual/ ；https://studygrokbot.com/zh/issues/2026-11-18/

---

## 附录：来源清单

教程与配置：
- https://www.aiwithadele.com/guides/set-up-grok-bot
- https://thebestsuperintelligence.io/grok-bot/how-to-use-grok-bot
- https://www.grokbotwiki.com/guides/getting-started
- https://botinpractice.com/cases/blog-botplainly-setup-guide/
- https://oakmega.com/en/blog/grok-bot-tutorial
- https://grok-bots.com/how-to-use-grok-bot
- https://kitrank.dev/how-to/how-to-set-up-grok-bot-agents.html

技能/例行/连接器与最佳实践：
- https://www.grokbottemplates.dev/guides/grok-bot-skills
- https://mikesblogdesign.com/grokbotfieldmanual/
- https://blog.simi.studio/en/posts/grok-bot/
- https://jonathanmontoya.com/post/grok-bot-mistakes
- https://grokmag.com/grok-bot/limits/

案例：
- https://thegrokbotguide.com/grok-bot-use-cases/
- https://4geeks.com/en/blog/ai-tools/grok-bot-use-cases
- https://agentworkatlas.com/tools/grok-bot/en/
- https://usecases.sh/agents/grok-bot
- https://botinpractice.com/cases/x-michlieben-cold-email-70k/
- https://oneaway.io/blog/grok-bot-outbound
- https://www.salesforge.ai/blog/grok-bot-lead-generation
- https://usedream.ai/connect/case-studies/just-dough-it

中文资源：
- https://studygrokbot.com/zh/issues/2026-11-18/
- https://learnaicases.com/tools/grok-bot

模板：
- https://groktemplates.dev/templates/exact-chief-of-staff-prompt
- https://groktemplates.dev/templates/one-prompt-agent-team
- https://groktemplates.dev/templates/team-in-10-minutes
- https://uknowhow.ai/use-cases/grokbot-paulshipsai-25700807/
- https://www.aiatworkplaybook.com/w/wf-227-set-up-a-chief-bot-that-hands-work-to-specialist-bots
