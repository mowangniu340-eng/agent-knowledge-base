# 仿 Muse 开源项目拆解

> 核查日期：2026-12-16。依据各 GitHub 仓库 README/元数据与公开二级资料，未安装运行、未审计代码。查不到或二手来源均已标注。Meta Muse 为闭源产品：每用户云 VM、长期记忆、托管浏览器、连接器、审批门，厂商运维。

## 核心结论

没有等价开源复刻。功能面 OpenClaw/Hermes 已覆盖大半，Muse 护城河是零运维托管隔离与默认安全姿态。形态最像的是 nanoMuse 与 chyroc/open-muse；最成熟活跃的是 OpenClaw、Hermes、MausBot；OpenFuse 已停维护；DuoWave 极早期。

## 对比表

| 项目 | 架构 | 记忆 | 工具/浏览器 | 审批门 | 部署 | 许可证 | 活跃度(2026-12-16抓取) | 与 Muse 差距 |
|---|---|---|---|---|---|---|---|---|
| nanoMuse | 每设备一 agent，手机内 Alpine Linux(proot)，桌面 DeepSeek Harness+Python hands，relay/hub 互通 | Markdown 文件，可编辑；goals/routines/feed；质量未独立验证 | shell/browser/MCP/skills，真机 Hands 屏幕操作；iOS 无 Hands | 删除/发送/付款前询问，once/chat/always；密码验证码用户输入；隔离强度未审计 | App 直接装；Docker 自托管 relay/web；自有 key 31 家 provider(README称) | GPL-3.0-or-later | 4,584 stars, 52 releases, v1.0.11 | 无托管 VM，签名/稳定性自担，GPL 不利商用 |
| OpenFuse(原OpenMuse) | Expo 客户端+Hono API+task worker+Playwright browser worker+可选 Docker Linux；非完整 VM | 可编辑 memories；对话依赖 CopilotKit Intelligence 持久化 | persistent Chromium，terminal 30s 上限；Gmail/Calendar 需自配 OAuth | approvals/pause/resume，Gmail/Calendar stored review；单 owner 共享 key | Node24+pnpm+Intelligence key；Render 三服务；无签名二进制 | MIT，但 Intelligence 独立服务不在许可内 | 6,702 stars, 0 releases，已声明停维护合并入 OpenBot | alpha 模板，关键持久化依赖厂商，已停维护 |
| OpenClaw | 单机长驻 Gateway 控制面，20+ 消息渠道，模型/harness 可插拔 | 本地 Markdown+混合检索(二手核实) | tools/skills/plugins，companion 节点 voice/camera/screen；browser Playwright/CDP(二手) | 能力齐全但默认宽松：host exec、sandbox off(二手) | macOS/Linux/Windows 安装器或 npm；无官方托管 | MIT | 396,295 stars, 331 releases，当日仍推送 | 自备机器/key/加固，默认信任宿主 |
| Hermes Agent | Python 自改进 agent，CLI/TUI+gateway，cron/subagents/MCP/skills | 有界 MEMORY/USER 文件(二手)+FTS5 全史检索+自创技能 | 40+ tools，云 browser 可经 Nous Portal 打包 | smart 审批默认(二手)，cron deny；记忆/技能写入默认不审批 | 一行安装，$5 VPS/serverless，六种 terminal backend；有 Nous Cloud 路径(细节未核实) | MIT(元数据显示 Other，商用前复核) | 273,401 stars, 71 releases, v1.0.4 | 同上；smart 审批依赖辅助模型 |
| DuoWave | 本地桌面，内置 agent 基于 Hermes，Mac 独立 Linux 机器只见两文件夹 | 本地记忆可见可撤销，夜间反思默认关；无跨设备同步 | MCP 工具默认关需手动开；生成小 app/widget | 命令前询问，工具默认关；付款矩阵未独立验证 | 桌面 app 未签名；Docker/NAS/树莓派；内置 agent 仅 Mac；无手机端 | Apache-2.0(文档 CC BY) | 9 stars, 57 releases, 0.29.0 | 极早期，采用量小，功能未齐 |
| MausBot(OpenMausBot) | 本地优先多 bot 团队，Electron UI+harness server 127.0.0.1:8799 | 每 bot Markdown+About me，碎片化 | 云 Linux 桌面 Boat/Local VM/本机控制，Composio 500+ 应用 | permission broker，但新 bot 默认 Full access(项目方比较页) | macOS 签名 dmg，Windows 未签名，Docker/VPS，Tailscale | Apache-2.0，enterprise/ 目录除外 | 32,551 stars, 150 releases, 0.1.208 当日 | 多 bot 非单人 VM，云服务付费，默认权限宽 |
| chyroc/open-muse | Managed Agents 客户端，loop/VM 外包火山 Ark；Claude MA 后端未端到端验证 | MA memory store SOUL/MEMORY，Goals/Feed/提醒，跨设备 | 云 Chrome+终端，Mac computer use，iPhone Health，飞书 CLI | 设备侧 allow once/chat/always 细致；云端发送/付款审批未验证 | 需 Ark MA key 自付账单；iPhone TestFlight，Mac 签名公证 | MIT | 130 stars, 0 releases | 形态最像但核心不自研，单人维护风险 |

## 逐个拆解

### 1. nanoMuse — nano-muse/nanoMuse
每设备一个 agent 同账号互通，而非每用户云 VM。手机 APK 内 Alpine Linux+shell+browser+MCP，桌面 hands 操作窗口，登录/CAPTCHA 交用户接管。记忆 Markdown 可读可改。GPL-3.0。活跃发版，是完整个人智能体形态，但隔离/记忆质量/relay 隐私未独立验证。
来源：https://github.com/nano-muse/nanoMuse

### 2. OpenFuse — CopilotKit/openfuse
README 明确不再维护，合并为 OpenBot 皮肤。Expo+Hono+Playwright worker+Docker container，AG-UI 流式，SQL leases 恢复任务。MIT 代码但无 CopilotKit Intelligence key 不能开 thread。无 releases、无签名二进制。作参考实现看，不作产品选型。
来源：https://github.com/CopilotKit/openfuse

### 3. OpenClaw — openclaw/openclaw
Gateway 为本地控制面，渠道广度最强，模型可替换。官方无托管无付费层，基金会治理。短板默认姿态：主 session 工具默认宿主机运行，未知 DM 需 pairing 批准。胜在纯自托管无厂商锁定。
来源：https://github.com/openclaw/openclaw

### 4. Hermes Agent — NousResearch/hermes-agent
自学习闭环：从经验创技能、使用中改进、FTS5 跨 session 召回。部署弹性最大，terminal backend 六种，Nous Portal 打包模型与工具。审批 smart 默认，记忆写入默认不审批需手动开。
来源：https://github.com/NousResearch/hermes-agent

### 5. DuoWave — duowaveai/duowave
本地语音/家居优先，任意模型 BYO key 或本地模型，工具默认关是亮点。9 stars，未签名，手机端未发布，跨设备同步未实现，云端版可用性未验证。
来源：https://github.com/duowaveai/duowave

### 6. MausBot — milind-soni/OpenMausBot
本地多 bot 团队，两进程 harness 归一化 provider 协议，Boat 云桌面+Composio 生态强，日更级发版。差距：默认 Full access 与宣传口径落差，记忆按 bot 碎片化，hosted/mobile 仍在建。
来源：https://github.com/milind-soni/OpenMausBot

### 7. chyroc/open-muse
形态最接近 Muse：单人助手+云 sandbox 关 app 继续+SOUL/MEMORY+Feed/Goals+Mac/iPhone 设备能力。但 agent loop、VM、memory store 全是火山 Ark Managed Agents，App 只是客户端加账号服务。无 release，iOS 聚焦。
来源：https://github.com/chyroc/open-muse

## 选型建议

- 想最像 Muse 且能装：nanoMuse
- 想自托管长期用、渠道多：OpenClaw（务必收紧 sandbox/审批）
- 想自学习+部署弹性：Hermes
- 想多 bot 团队桌面：MausBot（改默认权限）
- 已有火山 Ark MA 权限：open-muse
- OpenFuse/DuoWave：只看设计，不作主力

## 未核实项

各项目真实任务成功率、GUI grounding 可靠性、安全审计、长期记忆质量；DuoWave/open-muse 最后 push 日期；Hermes Cloud 定价隔离；OpenFuse last push 二级来源冲突。
