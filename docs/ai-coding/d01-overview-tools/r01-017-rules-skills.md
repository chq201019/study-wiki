---
title: "Rules、Skills、自定义命令与子代理的关系"
description: "Rules、Skills、自定义命令与子代理的关系：总览与工具选型主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r01", "总览与工具选型", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12 当前文档 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
fact_card: true
---

# Rules、Skills、自定义命令与子代理的关系

「Rules、Skills、自定义命令与子代理的关系」要解决的问题不是多知道几个技巧，而是把AI 编程工具分类、harness 选型、能力边界、成本许可与学习路径变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **权限与审批边界。** 从风险控制视角看，权限与审批边界是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 将成本估算表集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 谈到权限与审批边界，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
2. **评测维度与打分。** 在总览与工具选型模块里，评测维度与打分常与团队协作与配置管理一起出现，两者需要在同一份任务记录里互相印证。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 「Rules、Skills、自定义命令与子代理的关系」中容易出现的问题，大多可以追溯到评测维度与打分没有被写清、没有被检查或没有被归档。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
3. **学习曲线与上手成本。** 把学习曲线与上手成本沉淀为模板后，新人不必从零理解「Rules、Skills、自定义命令与子代理的关系」，照着字段填写并核对即可上手。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 在退出迁移方案的产出过程中，学习曲线与上手成本是必须显式记录的字段，而不是事后补一段总结。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
4. **工具形态与适用任务。** 当团队同时处理嵌入式工具链集成与嵌入式工具链集成时，工具形态与适用任务帮助大家使用一致的术语、格式和验收口径。 当团队把代理接入 CI 流水线涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 对团队把代理接入 CI 流水线而言，工具形态与适用任务提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
5. **离线与内网可用性。** 在团队把代理接入 CI 流水线里处理离线与内网可用性时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 面向团队把代理接入 CI 流水线落地离线与内网可用性时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
6. **上下文获取能力。** 处理「Rules、Skills、自定义命令与子代理的关系」时，先把上下文获取能力的合格标准写出来，再讨论用什么工具或模型去完成。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 当需求发生变化时，上下文获取能力也是影响分析的入口：先看变更触及哪些约束与验收项。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
7. **任务隔离与并行。** 在研发负责人制定采购与合规清单的复核环节，任务隔离与并行通常对应一条可勾选的检查项和一个明确的证据存放位置。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 如果只把任务隔离与并行当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把多模态输入能力的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
8. **人工验收位置。** 把人工验收位置纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 把会话与记忆机制相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 针对「Rules、Skills、自定义命令与子代理的关系」，人工验收位置首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。

## 原理与操作框架

### 适用边界与前置条件
把权限与审批边界沉淀为模板后，新人不必从零理解「Rules、Skills、自定义命令与子代理的关系」，照着字段填写并核对即可上手。团队推广「Rules、Skills、自定义命令与子代理的关系」时宜从一个小而完整的闭环开始：选一个真实任务，按工程师在遗留仓库中测试多文件修改能力的步骤走完计划、执行、验证与复盘，再用结果调整模板。记录「Rules、Skills、自定义命令与子代理的关系」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

### 执行步骤
1. 界定范围：说明「Rules、Skills、自定义命令与子代理的关系」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 工程师在遗留仓库中测试多文件修改能力 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新工具对比表，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 权限与审批边界 | 权限与审批边界的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 评测维度与打分 | 评测维度与打分的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 学习曲线与上手成本 | 学习曲线与上手成本的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 工具形态与适用任务 | 工具形态与适用任务的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「Rules、Skills、自定义命令与子代理的关系」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```yaml
# 选型评分卡：Rules、Skills、自定义命令与子代理的关系
# 核验日期：2026-12-16；适用版本：以官方发布页为准
criteria:
  repo_understanding: 20
  multi_file_edit: 20
  verification_loop: 20
  permissions_audit: 15
  license_compliance: 15
  offline_support: 10
verdict: pending_review
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为工具对比表的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 验证离线与代理环境是否可用
- [ ] 检查插件来源与许可证
- [ ] 记录版本、模型与核验日期
- [ ] 用同一组真实任务比较候选工具
- [ ] 收集使用者反馈并形成评分
- [ ] 设定试用周期与退出条件
- [ ] 对「Rules、Skills、自定义命令与子代理的关系」的每个结论标注来源、核验日期与适用版本
- [ ] 确认工具对比表已归档，且工程师在遗留仓库中测试多文件修改能力中的关键步骤可复现

## 常见误区与纠正

1. **误区：没有退出策略就深度绑定供应商。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：把补全工具与代理工具当成同一类。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：让所有成员各自管理密钥。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：把工具更新当成无风险小事。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：只看演示视频就拍板采购。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：Amp](./r01-deepen-017-topic.md)
- 同模块关联：[MCP 工具生态与编码代理集成方式](./r01-018-tools-mcp.md)
- 同模块关联：[如何评估 AI 编程工具的多文件编辑可靠性](./r01-022-tools-file.md)
- 跨模块阅读：[任务书五件套：环境、目标、约束、验收与交付物](../d02-context-prompting/r01-001-task-brief-acceptance.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- opencode 官方文档：<https://opencode.ai/docs/>（2026-12 当前文档；核验日期：2026-12-16）
- Claude Code 官方文档：<https://docs.anthropic.com/en/docs/claude-code/overview>（2026-12 当前文档；核验日期：2026-12-16）
- Model Context Protocol Specification：<https://modelcontextprotocol.io/specification>（2026-12 当前版本；核验日期：2026-12-16）
- GitHub Copilot 文档：<https://docs.github.com/en/copilot>（2026-12 当前文档；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（总览与工具选型 · D01-inplace-004）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「Rules、Skills、自定义命令与子代理的关系」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「核验 Gemini CLI 在模型路由、上下文窗口与长日志上的事实与边界，并映射到 CoAP 与 Thread/Matter 入网…」追加 10 条可核验事实、8 条新要点、模型路由、上下文窗口与长日志 模板、反例与检查清单，并与 [R05 对应页](r05-004-tool-04-routing-context.md) 双向互链。

「Rules、Skills、自定义命令与子代理的关系」不假设读者已记住手册细节，因此把对象「Gemini CLI（CoAP 与 Thread/Matter 入网 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-inplace-004）。 本页按 模型路由、上下文窗口与长日志 组织：验收命令为 `gemini --version`，通过标准为「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径 种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807）。

### 工程锚点表：Rules、Skills、自定义命令与子…（D01-inplace-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（CoAP 与 Thread/Matter 入网 场景） · 记录 D01-inplace-004 |
| 主题焦点 | 核验 Gemini CLI 在模型路由、上下文窗口与长日志上的事实与边界，并映射到 CoAP 与 Thread/Matter 入网 调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-inplace-004 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D01-inplace-004 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D01-inplace-004 |
| 主验证命令 | `gemini --version` · 记录 D01-inplace-004 |
| 验收指标 | 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-inplace-004 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D01-inplace-004 |

### 参数、时序与日志速查：Rules、Skills、自定义命令与子代理…（D01-inplace-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D01-inplace-004） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-inplace-004 的版本、链接与复查周期 |

### 核验事实列表（D01-inplace-004）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D01-inplace-004）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D01-inplace-004）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。（D01-inplace-004）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（D01-inplace-004）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（D01-inplace-004）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用。（D01-inplace-004）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（D01-inplace-004）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。（D01-inplace-004）
- **事实 9：** 补充能力与网络调试映射：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。；本页角度 模型路由、上下文窗口与长日志，场景 CoAP 与 Thread/Matter 入网（D01-inplace-004）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D01-inplace-004）

### 工程场景与边界条件（D01-inplace-004）

阅读「Rules、Skills、自定义命令与子代理的关系」（D01-inplace-004）前先确认 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，再按 模型路由、上下文窗口与长日志 收集证据并运行 `gemini --version`。（记录 S1410-3928/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S1410-3928/2）

具体到 D01-inplace-004：典型故障现象：CoAP 4.04 或超时无响应。 检查 D01-inplace-004 时不要漏掉：日志样例：I (2330) openthread: State: detached -> child；把它对应到编号 S1410-3928 的命令输出。 具体到 D01-inplace-004：日志样例：W (8000) coap: retransmission #4 timeout。

针对 模型路由、上下文窗口与长日志 的落地：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；把 D01-inplace-004 的判定结果写入 S1410-3928。 结合 CoAP 与 Thread/Matter 入网 的现场条件，Thread 数据集（信道/PAN ID/网络密钥）不一致；在 D01-inplace-004 中以 `gemini --version` 复验并登记 S1410-3928。 本页 D01-inplace-004 的种子算例（S1410-3928）：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（USD 0.000807）。

把正常与异常现象都转为可判定条目，并保存到 CoAP 与 Thread/Matter 入网 的证据目录；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…（补充：见「Rules、Skills、自定义命令与子代理的关系」）。（记录 S1410-3928/3） 记录 D01-inplace-004 的下一步：按 `gemini --version` 复跑并保存输出；若仍失败，把 approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式… 写成最小反例。（记录 S1410-3928/4）

将 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16） 列为 D01-inplace-004 的必填证据（编号 S1410-3928）。 执行 模型路由、上下文窗口与长日志 时注意：只读/写操作权限分级并测试拒绝越界；最终由 D01-inplace-004 的清单核验（S1410-3928）。 围绕 D01-inplace-004，核对官方文档、版本与价格/许可字段；该条对应记录编号 S1410-3928。 对 D01-inplace-004 的预算口径（S1410-3928）：输入 346 token、输出 586 token、折算 USD 0.000807；伴随 0xDBF2/114 B/-91 dBm/2 s 的复算参数。

页面 D01-inplace-004 面向需要交付结果的读者：核心是 Gemini CLI（CoAP 与 Thread/Matter 入网 场景） 的 模型路由、上下文窗口与长日志，参数按 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 核对，种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807）。（记录 S1410-3928/5） 编号 S1410-3928（D01-inplace-004）的算例条件：CRC16=0xDBF2，帧长 114 B，信号 -91 dBm，重试退避 2 s，预算 346+586 token（USD 0.000807）。 最终交付包含：证据包、命令记录、种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807） 的预算说明、风险清单与验收签字。（记录 S1410-3928/6）

对 D01-inplace-004 而言，用网络调试任务验证命令与输出，这是后续判定与回归的依据（S1410-3928）。 在 CoAP 与 Thread/Matter 入网 任务里，计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D01-inplace-004），随后用 D01-inplace-004/S1410-3928 的记录对照预期。 围绕 D01-inplace-004，数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（D01-inplace-004）；该条对应记录编号 S1410-3928。

### 关键要点（8 条）（D01-inplace-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `gemini --version` 的退出码/摘要，再决定是否修改配置或代码。 记录 D01-inplace-004：对象 Gemini CLI（CoAP 与 Thread/Matter 入网 场景），方法 模型路由、上下文窗口与长日志，验收命令 `gemini --version`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Gemini CLI 文档，噪声日志先裁剪并保留行号。 本页输入标识 tool-04-routing-context，来源锚点 Gemini CLI 文档，算例/预算 种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807） 仅用于说明计算口径。 核验口径 D01-inplace-004：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D01-inplace-004：先执行 `gemini --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D01-inplace-004）：核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D01-inplace-004）：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式…；次级风险 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D01-inplace-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `gemini --version` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D01-inplace-004）：下次重跑 `gemini --version`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D01-inplace-004）

以下命令按 CoAP 与 Thread/Matter 入网 与 模型路由、上下文窗口与长日志 的路径改写后执行，输出与版本需保存到证据目录（记录 D01-inplace-004）（补充：见「Rules、Skills、自定义命令与子代理的关系」）。

```bash
gemini --version
gemini -p "解释构建失败"
gemini --approval-mode plan
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
# 证据保存与校验：种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807）
sha256sum evidence_D01-inplace-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-inplace-004）

```json
{
  "tool": "Gemini CLI",
  "version": "2026-12 当前稳定版",
  "aspect": "模型路由、上下文窗口与长日志",
  "price_reviewed_at": "2026-12-16",
  "permission": "approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt…",
  "data_terms": "免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认…",
  "limit": "上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。"
}
```

## 风险与证据矩阵（D01-inplace-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Rules、Skills、自定义命令与子代理的关系」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「Rules、Skills、自定义命令与子代理的关系」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「Rules、Skills、自定义命令与子代理的关系」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「Rules、Skills、自定义命令与子代理的关系」核对：核验 Gemini CLI 官方价格/版本/许可/数据条款… | 是否满足「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `gemini --version` 输出/日志 | 通过 / 需复核（D01-inplace-004） |
| 检查维度 5 | 「Rules、Skills、自定义命令与子代理的关系」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `gemini --version` 输出/日志 | 通过 / 需复核（D01-inplace-004） |

## 成本与时间口径（D01-inplace-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 346 token / 输出约 586 token | 按示例单价折算 USD 0.000807；种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -91 dBm，帧长 114 B，CRC16=0xDBF2 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-inplace-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反例与修正（D01-inplace-004）

- **误区 1：** 把「approval-mode 含 default/auto_edit/yolo/plan，默认询问…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-inplace-004）。 纠正：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…（记录 D01-inplace-004）。
- **误区 2：** 未核对版本与来源就引用参数：Gemini CLI 文档 的适用版本/章节需与 CoAP 与 Thread/Matter 入网 匹配（D01-inplace-004）。 纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D01-inplace-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费…，必须保留失败输出与 diff（D01-inplace-004）。 纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-inplace-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1426 示例：帧长 114 B、CRC16=0xDBF2、RSSI -91 dBm、退避 2 s、输入约 346 token/输出约 586 token（示例单价折算 USD 0.000807） 仅作口径说明，上板需仪器与环境记录（D01-inplace-004）。 纠正：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…（记录 D01-inplace-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-inplace-004）。 纠正：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…（记录 D01-inplace-004）。

### 签字前检查（D01-inplace-004）

- [ ] 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）（D01-inplace-004）
- [ ] 规则文件/配置与当前版本字段一致（D01-inplace-004）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-inplace-004）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-inplace-004）
- [ ] 命令可复制复跑并记录退出码（D01-inplace-004）
- [ ] 团队席位/预算/退出迁移有记录（D01-inplace-004）
- [ ] 已保存 `gemini --version` 的原始输出、退出码与版本/日期（2026-12-16）（D01-inplace-004）
- [ ] 已核对 Gemini CLI 文档 的适用版本/章节并标注来源（D01-inplace-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-inplace-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-inplace-004）

### 延伸阅读（D01-inplace-004）

- R05 对应新增页：[r05-004-tool-04-routing-context.md](r05-004-tool-04-routing-context.md)
- 同模块关联：[r01-015-agent.md](r01-015-agent.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

### 来源与核验日期（D01-inplace-004）

以下来源用于「Rules、Skills、自定义命令与子代理的关系」R05 原位补充的口径核对（记录 D01-inplace-004），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-004）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-004）
- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-004）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-004）
