---
title: "仓库检索、嵌入索引与 Agent 自主搜索的对比"
description: "仓库检索、嵌入索引与 Agent 自主搜索的对比：总览与工具选型主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

# 仓库检索、嵌入索引与 Agent 自主搜索的对比

「仓库检索、嵌入索引与 Agent 自主搜索的对比」要解决的问题不是多知道几个技巧，而是把AI 编程工具分类、harness 选型、能力边界、成本许可与学习路径变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **多模态输入能力。** 围绕「仓库检索、嵌入索引与 Agent 自主搜索的对比」展开工作时，多模态输入能力应与总览与工具选型的整体流程对齐，而不是临时加一道口头提醒。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 谈到多模态输入能力，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
2. **工具形态与适用任务。** 学习「仓库检索、嵌入索引与 Agent 自主搜索的对比」时，不要只记住工具按钮，更要理解工具形态与适用任务背后的原因：它让结果可追溯、可比较。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 从风险控制视角看，工具形态与适用任务是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
3. **许可与合规风险。** 面向研发负责人制定采购与合规清单落地许可与合规风险时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 如果只把许可与合规风险当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
4. **退出与迁移策略。** 把退出与迁移策略纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 当研发负责人制定采购与合规清单涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 对研发负责人制定采购与合规清单而言，退出与迁移策略提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
5. **上下文获取能力。** 对初学者来说，上下文获取能力是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把人工验收位置相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 处理「仓库检索、嵌入索引与 Agent 自主搜索的对比」时，先把上下文获取能力的合格标准写出来，再讨论用什么工具或模型去完成。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
6. **插件与供应链。** 把插件与供应链沉淀为模板后，新人不必从零理解「仓库检索、嵌入索引与 Agent 自主搜索的对比」，照着字段填写并核对即可上手。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 下次同类任务开始前先阅读选型评分卡，确认上次的遗留项是否已经关闭。 当需求发生变化时，插件与供应链也是影响分析的入口：先看变更触及哪些约束与验收项。 将选型评分卡集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
7. **版本漂移与回归。** 「仓库检索、嵌入索引与 Agent 自主搜索的对比」中容易出现的问题，大多可以追溯到版本漂移与回归没有被写清、没有被检查或没有被归档。 把多模态输入能力的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 针对「仓库检索、嵌入索引与 Agent 自主搜索的对比」，版本漂移与回归首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
8. **嵌入式工具链集成。** 在工具对比表的产出过程中，嵌入式工具链集成是必须显式记录的字段，而不是事后补一段总结。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 在工程师在遗留仓库中测试多文件修改能力里处理嵌入式工具链集成时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。

## 原理与操作框架

### 适用边界与前置条件
「仓库检索、嵌入索引与 Agent 自主搜索的对比」中容易出现的问题，大多可以追溯到多模态输入能力没有被写清、没有被检查或没有被归档。记录「仓库检索、嵌入索引与 Agent 自主搜索的对比」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。在选型评分卡中，学习曲线与上手成本与工具形态与适用任务的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。

### 执行步骤
1. 界定范围：说明「仓库检索、嵌入索引与 Agent 自主搜索的对比」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 研发负责人制定采购与合规清单 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新选型评分卡，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 多模态输入能力 | 多模态输入能力的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 工具形态与适用任务 | 工具形态与适用任务的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 许可与合规风险 | 许可与合规风险的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 退出与迁移策略 | 退出与迁移策略的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「仓库检索、嵌入索引与 Agent 自主搜索的对比」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 工具试用记录：仓库检索、嵌入索引与 Agent 自主搜索的对比

- 核验日期：2026-12-16
- 适用版本：
- 官方价格/许可页面：
- 权限档位与默认配置：
- 真实任务结果：通过 / 不通过
- 待复核项：
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为选型评分卡的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 设定试用周期与退出条件
- [ ] 核对官方文档中的权限与数据条款
- [ ] 记录版本、模型与核验日期
- [ ] 收集使用者反馈并形成评分
- [ ] 检查插件来源与许可证
- [ ] 验证离线与代理环境是否可用
- [ ] 对「仓库检索、嵌入索引与 Agent 自主搜索的对比」的每个结论标注来源、核验日期与适用版本
- [ ] 确认选型评分卡已归档，且研发负责人制定采购与合规清单中的关键步骤可复现

## 常见误区与纠正

1. **误区：把工具更新当成无风险小事。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：忽略许可证与数据留存条款。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把补全工具与代理工具当成同一类。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：把敏感密钥写进工具配置。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：用单一跑分代替真实仓库试用。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：dsh DeepSeek Harness](./r01-deepen-015-dsh-deepseek-harness.md)
- 同模块关联：[AGENTS.md 记忆文件的跨工具约定](./r01-016-agents-md.md)
- 同模块关联：[AI 编程工具评测维度与加权打分表](./r01-020-evaluation-tools.md)
- 跨模块阅读：[任务书五件套：环境、目标、约束、验收与交付物](../d02-context-prompting/r01-001-task-brief-acceptance.md)
- 专栏入口：[agent 开发工作流](../workflow.mdx)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- opencode 官方文档：<https://opencode.ai/docs/>（2026-12 当前文档；核验日期：2026-12-16）
- Claude Code 官方文档：<https://docs.anthropic.com/en/docs/claude-code/overview>（2026-12 当前文档；核验日期：2026-12-16）
- Model Context Protocol Specification：<https://modelcontextprotocol.io/specification>（2026-12 当前版本；核验日期：2026-12-16）
- GitHub Copilot 文档：<https://docs.github.com/en/copilot>（2026-12 当前文档；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（总览与工具选型 · D01-inplace-002）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「仓库检索、嵌入索引与 Agent 自主搜索的对比」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「核验 OpenAI Codex CLI 在抓包/串口命令审批与沙箱上的事实与边界，并映射到 BLE GATT/GAP 连接与通知…」追加 10 条可核验事实、8 条新要点、抓包/串口命令审批与沙箱 模板、反例与检查清单，并与 [R05 对应页](r05-002-tool-02-capture-perm.md) 双向互链。

「仓库检索、嵌入索引与 Agent 自主搜索的对比」不假设读者已记住手册细节，因此把对象「OpenAI Codex CLI（BLE GATT/GAP 连接与通知 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-inplace-002）。 本页按 抓包/串口命令审批与沙箱 组织：验收命令为 `codex --version`，通过标准为「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径 种子 1232 示例：帧长 40 B、CRC16=0xA3D0、RSSI -62 dBm、退避 4 s、输入约 1552 token/输出约 392 token（示例单价折算 USD 0.000936）。

### 对象、参数与验收锚点：仓库检索、嵌入索引与 Agent…（D01-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（BLE GATT/GAP 连接与通知 场景） · 记录 D01-inplace-002 |
| 主题焦点 | 核验 OpenAI Codex CLI 在抓包/串口命令审批与沙箱上的事实与边界，并映射到 BLE GATT/GAP 连接与通知 调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-inplace-002 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D01-inplace-002 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D01-inplace-002 |
| 主验证命令 | `codex --version` · 记录 D01-inplace-002 |
| 验收指标 | 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-inplace-002 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D01-inplace-002 |

### 寄存器与命令速查：仓库检索、嵌入索引与 Agent…（D01-inplace-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D01-inplace-002） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1232 示例：帧长 40 B、CRC16=0xA3D0、RSSI -62 dBm、退避 4 s、输入约 1552 token/输出约 392 token（示例单价折算 USD 0.000936） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-inplace-002 的版本、链接与复查周期 |

### 核验事实列表（D01-inplace-002）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D01-inplace-002）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万…（D01-inplace-002）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（D01-inplace-002）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（D01-inplace-002）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（D01-inplace-002）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（D01-inplace-002）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（D01-inplace-002）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…（D01-inplace-002）
- **事实 9：** 补充能力与网络调试映射：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；本页角度 抓包/串口命令审批与沙箱，场景 BLE GATT/GAP 连接与通知（D01-inplace-002）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D01-inplace-002）

### 对象拆解与边界（D01-inplace-002）

页面 D01-inplace-002 以 OpenAI Codex CLI（BLE GATT/GAP 连接与通知 场景） 为中心，不做范围外改动；主线 抓包/串口命令审批与沙箱，种子 1232 示例：帧长 40 B、CRC16=0xA3D0、RSSI -62 dBm、退避 4 s、输入约 1552 token/输出约 392 token（示例单价折算 USD 0.000936）。（记录 S1216-0937/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S1216-0937/2）

具体到 D01-inplace-002：权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…（D01-inplace-002）。 在 D01-inplace-002 的核查（编号 S1216-0937）中，官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D01-inplace-002）。 复核清单第 D01-inplace-002 项：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F（编号 S1216-0937）。

针对 抓包/串口命令审批与沙箱 的落地：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；把 D01-inplace-002 的判定结果写入 S1216-0937。 面向 BLE GATT/GAP 连接与通知，典型故障现象：连接后约 30 s 断开；若偏差超阈值，按 D01-inplace-002 的步骤回退（S1216-0937）。 编号 S1216-0937（D01-inplace-002）的算例条件：CRC16=0xA3D0，帧长 40 B，信号 -62 dBm，重试退避 4 s，预算 1552+392 token（USD 0.000936）。

操作时先读 Codex CLI 文档 的版本与章节，再对照本地 `codex --version` 输出；若结果不符，回到 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 检查配置差异。（记录 S1216-0937/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S1216-0937/4）

把以下内容写入 D01-inplace-002 的复现记录：典型故障现象：notify 不触发或丢包（S1216-0937）。 结合 抓包/串口命令审批与沙箱，日志样例：W (15320) bt: supervision timeout, reason=0x08；若与预期不符，按 S1216-0937 回到原始证据定位（D01-inplace-002）。 将 approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… 列为 D01-inplace-002 的必填证据（编号 S1216-0937）。 对 D01-inplace-002 的预算口径（S1216-0937）：输入 1552 token、输出 392 token、折算 USD 0.000936；伴随 0xA3D0/40 B/-62 dBm/4 s 的复算参数。

「仓库检索、嵌入索引与 Agent 自主搜索的对比」是 D01-inplace-002 的核心记录：对象 OpenAI Codex CLI（BLE GATT/GAP 连接与通知 场景），方法 抓包/串口命令审批与沙箱，所有数值均标注来源/测试条件，种子 1232 示例：帧长 40 B、CRC16=0xA3D0、RSSI -62 dBm、退避 4 s、输入约 1552 token/输出约 392 token（示例单价折算 USD 0.000936）。（记录 S1216-0937/5） 记录 D01-inplace-002/S1216-0937 的示例参数：40 B 帧、0xA3D0 校验、-62 dBm、4 s 退避、1552/392 token（USD 0.000936）。 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 BLE GATT/GAP 连接与通知 故障先读本页清单避免重复踩坑（补充：见「仓库检索、嵌入索引与 Agent 自主搜索的对比」）。（记录 S1216-0937/6）

复核清单第 D01-inplace-002 项：连接参数与手机策略不兼容导致监督超时（编号 S1216-0937）。 面向 BLE GATT/GAP 连接与通知 的交叉验证：核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16），与 S1216-0937 对应的日志/抓包时间窗一并归档（D01-inplace-002）。 现场记录要点：只读/写操作权限分级并测试拒绝越界；填写时附上 D01-inplace-002 与编号 S1216-0937。

### 核心操作要点（8 条）（D01-inplace-002）

1. **范围与完成定义。** 「仓库检索、嵌入索引与 Agent 自主搜索的对比」的第一约束是边界：对象 OpenAI Codex CLI（BLE GATT/GAP 连接与通知 场景），方法 抓包/串口命令审批与沙箱，禁止把示例值当实测，任何范围外优化另立任务。 记录 D01-inplace-002：对象 OpenAI Codex CLI（BLE GATT/GAP 连接与通知 场景），方法 抓包/串口命令审批与沙箱，验收命令 `codex --version`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 tool-02-capture-perm，来源锚点 Codex CLI 文档，算例/预算 种子 1232 示例：帧长 40 B、CRC16=0xA3D0、RSSI -62 dBm、退避 4 s、输入约 1552 token/输出约 392 token（示例单价折算 USD 0.000936）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。 核验口径 D01-inplace-002：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D01-inplace-002：先执行 `codex --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `codex --version` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D01-inplace-002）：核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；次级风险：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…。两者都应写成反例/失败注入并加入回归集。 反例记录（D01-inplace-002）：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；次级风险 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D01-inplace-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `codex --version` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D01-inplace-002）：下次重跑 `codex --version`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D01-inplace-002）

以下命令按 BLE GATT/GAP 连接与通知 与 抓包/串口命令审批与沙箱 的路径改写后执行，输出与版本需保存到证据目录（记录 D01-inplace-002）（补充：见「仓库检索、嵌入索引与 Agent 自主搜索的对比」）。

```bash
codex --version
codex "修复失败测试"
codex --ask-for-approval on-request
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
# 证据保存与校验：种子 1232 示例：帧长 40 B、CRC16=0xA3D0、RSSI -62 dBm、退避 4 s、输入约 1552 token/输出约 392 token（示例单价折算 USD 0.000936）
sha256sum evidence_D01-inplace-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-inplace-002）

```json
{
  "tool": "OpenAI Codex CLI",
  "version": "2026-12 当前稳定 CLI",
  "aspect": "抓包/串口命令审批与沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与…",
  "data_terms": "登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。",
  "limit": "上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。"
}
```

## 判定矩阵与证据（D01-inplace-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「仓库检索、嵌入索引与 Agent 自主搜索的对比」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「仓库检索、嵌入索引与 Agent 自主搜索的对比」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「仓库检索、嵌入索引与 Agent 自主搜索的对比」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「仓库检索、嵌入索引与 Agent 自主搜索的对比」核对：核验 OpenAI Codex CLI 官方价格/版本/许可… | 是否满足「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款… | 命令 `codex --version` 输出/日志 | 通过 / 需复核（D01-inplace-002） |
| 检查维度 5 | 「仓库检索、嵌入索引与 Agent 自主搜索的对比」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `codex --version` 输出/日志 | 通过 / 需复核（D01-inplace-002） |

## 预算、重试与时间口径（D01-inplace-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1552 token / 输出约 392 token | 按示例单价折算 USD 0.000936；种子 1232 示例：帧长 40 B、CRC16=0xA3D0、RSSI -62 dBm、退避 4 s、输入约 1552 token/输出约 392 token（示例单价折算 USD 0.000936） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -62 dBm，帧长 40 B，CRC16=0xA3D0 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-inplace-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 误区与纠正（D01-inplace-002）

- **误区 1：** 把「approval 模式含 suggest/auto-edit/full-auto 语义…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-inplace-002）。 纠正：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束…（记录 D01-inplace-002）。
- **误区 2：** 未核对版本与来源就引用参数：Codex CLI 文档 的适用版本/章节需与 BLE GATT/GAP 连接与通知 匹配（D01-inplace-002）。 纠正：连接参数与手机策略不兼容导致监督超时（记录 D01-inplace-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 登录 ChatGPT 账户时按 OpenAI 数据条款；API…，必须保留失败输出与 diff（D01-inplace-002）。 纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-inplace-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1232 示例：帧长 40 B、CRC16=0xA3D0、RSSI -62 dBm、退避 4 s、输入约 1552 token/输出约 392 token（示例单价折算 USD 0.000936） 仅作口径说明，上板需仪器与环境记录（D01-inplace-002）。 纠正：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…（记录 D01-inplace-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-inplace-002）。 纠正：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束…（记录 D01-inplace-002）。

### 交付前自查（D01-inplace-002）

- [ ] 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）（D01-inplace-002）
- [ ] 规则文件/配置与当前版本字段一致（D01-inplace-002）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-inplace-002）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-inplace-002）
- [ ] 命令可复制复跑并记录退出码（D01-inplace-002）
- [ ] 团队席位/预算/退出迁移有记录（D01-inplace-002）
- [ ] 已保存 `codex --version` 的原始输出、退出码与版本/日期（2026-12-16）（D01-inplace-002）
- [ ] 已核对 Codex CLI 文档 的适用版本/章节并标注来源（D01-inplace-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-inplace-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-inplace-002）

### 相关页面（D01-inplace-002）

- R05 对应新增页：[r05-002-tool-02-capture-perm.md](r05-002-tool-02-capture-perm.md)
- 同模块关联：[r01-016-agents-md.md](r01-016-agents-md.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

### 来源与口径核对（D01-inplace-002）

以下来源用于「仓库检索、嵌入索引与 Agent 自主搜索的对比」R05 原位补充的口径核对（记录 D01-inplace-002），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-002）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-002）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-002）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-002）
