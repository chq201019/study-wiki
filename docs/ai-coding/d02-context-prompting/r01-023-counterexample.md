---
title: "反例在提示中的正确用法"
description: "反例在提示中的正确用法：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r01", "上下文与提示工程", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP · LLM Prompt Injection Prevention Cheat Sheet · https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP GenAI · LLM01 Prompt Injection · https://genai.owasp.org/llmrisk/llm01-prompt-injection/ · 2025/2026 版本页 · 核验日期：2026-12-16"
  - "Microsoft Learn · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "JSON Schema 官方文档 · https://json-schema.org/learn/getting-started-step-by-step · 2026-12 当前版本 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# 反例在提示中的正确用法

处理「反例在提示中的正确用法」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **约束与禁区。** 在把一个模糊的驱动迁移需求改写成任务书的复核环节，约束与禁区通常对应一条可勾选的检查项和一个明确的证据存放位置。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 在输出 Schema的产出过程中，约束与禁区是必须显式记录的字段，而不是事后补一段总结。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
2. **效果度量。** 对初学者来说，效果度量是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 当需求发生变化时，效果度量也是影响分析的入口：先看变更触及哪些约束与验收项。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
3. **上下文分层。** 「反例在提示中的正确用法」中容易出现的问题，大多可以追溯到上下文分层没有被写清、没有被检查或没有被归档。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 把上下文分层纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
4. **Schema 校验。** 「反例在提示中的正确用法」的实践表明，越早明确Schema 校验，后续越不容易在无关细节上反复消耗注意力。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 针对「反例在提示中的正确用法」，Schema 校验首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 当用 few-shot 约束寄存器配置格式涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
5. **提示评审。** 在给外部 issue 内容加隔离边界里处理提示评审时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 面向给外部 issue 内容加隔离边界落地提示评审时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
6. **不可信数据封装。** 处理「反例在提示中的正确用法」时，先把不可信数据封装的合格标准写出来，再讨论用什么工具或模型去完成。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 在上下文与提示工程模块里，不可信数据封装常与反例设计一起出现，两者需要在同一份任务记录里互相印证。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
7. **环境与版本信息。** 如果只把环境与版本信息当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 将输出 Schema集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 下次同类任务开始前先阅读输出 Schema，确认上次的遗留项是否已经关闭。 谈到环境与版本信息，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
8. **模板版本化。** 围绕「反例在提示中的正确用法」展开工作时，模板版本化应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 把上下文分层相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 当团队同时处理上下文分层与环境与版本信息时，模板版本化帮助大家使用一致的术语、格式和验收口径。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。

## 原理与操作框架

### 适用边界与前置条件
在上下文与提示工程模块里，约束与禁区常与输出格式约定一起出现，两者需要在同一份任务记录里互相印证。在提示评审表中，输出格式约定与输出格式约定的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。记录「反例在提示中的正确用法」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

### 执行步骤
1. 界定范围：说明「反例在提示中的正确用法」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 把一个模糊的驱动迁移需求改写成任务书 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新提示评审表，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 约束与禁区 | 约束与禁区的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 效果度量 | 效果度量的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 上下文分层 | 上下文分层的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Schema 校验 | Schema 校验的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「反例在提示中的正确用法」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 任务书：反例在提示中的正确用法

## 环境
- 芯片/平台与版本：
- 工具链与命令：
- 仓库路径与分支：

## 目标
- 可判定结果：

## 约束
- 只允许修改：
- 禁止：注释测试、关闭警告、扩大改动范围

## 验收
- 命令 1：
- 人工核对项：

## 交付物
- diff、测试输出、变更说明与遗留项
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为提示评审表的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 输出格式是否有校验器
- [ ] 是否写明工具链与芯片版本
- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 约束是否列出允许修改的路径
- [ ] 外部文本是否标注为不可信数据
- [ ] 上下文是否只保留高信号片段
- [ ] 对「反例在提示中的正确用法」的每个结论标注来源、核验日期与适用版本
- [ ] 确认提示评审表已归档，且把一个模糊的驱动迁移需求改写成任务书中的关键步骤可复现

## 常见误区与纠正

1. **误区：一次任务塞进多个不相关目标。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：让模型自己宣布任务完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把密钥和真实串口日志原文直接贴入。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：用情绪化措辞代替约束。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：反例：反馈只说“还是不对”](./r01-deepen-023-feedback-counterexample.md)
- 同模块关联：[输入输出对示例的构造方法](./r01-024-topic.md)
- 同模块关联：[输出格式：JSON 与 Schema 约束](./r01-028-json-schema.md)
- 跨模块阅读：[规格驱动开发总览：从提示到规格的转变](../d03-spec-driven/r01-001-spec-driver-overview.md)
- 专栏入口：[agent 开发工作流](../workflow.mdx)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- OWASP · LLM Prompt Injection Prevention Cheat Sheet：<https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP GenAI · LLM01 Prompt Injection：<https://genai.owasp.org/llmrisk/llm01-prompt-injection/>（2025/2026 版本页；核验日期：2026-12-16）
- Microsoft Learn · Prompt engineering techniques：<https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>（2026-12 当前文档；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/learn/getting-started-step-by-step>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（上下文与提示工程 · D02-inplace-002）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「反例在提示中的正确用法」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「任务书五件套在 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 /…」追加 10 条可核验事实、8 条新要点、任务书五件套 模板、反例与检查清单，并与 [R05 对应页](r05-002-task-brief-ble-gatt.md) 双向互链。

「反例在提示中的正确用法」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-inplace-002）。 本页按 任务书五件套 组织：验收命令为 `bluetoothctl`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「反例在提示中的正确用法」）。」，核验日期 2026-12-16；算例口径 种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877）。

### 输入与约束锚点：反例在提示中的正确用法（D02-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D02-inplace-002 |
| 主题焦点 | 任务书五件套在 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4… · 记录 D02-inplace-002 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D02-inplace-002 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D02-inplace-002 |
| 主验证命令 | `bluetoothctl` · 记录 D02-inplace-002 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。 · 记录 D02-inplace-002 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D02-inplace-002 |

### 关键字段与命令速查表：反例在提示中的正确用法（D02-inplace-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D02-inplace-002） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-inplace-002 的版本、链接与复查周期 |

### 10 条具体事实（D02-inplace-002）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-inplace-002）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-inplace-002）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-inplace-002）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-inplace-002）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-inplace-002）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D02-inplace-002）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D02-inplace-002）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D02-inplace-002）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D02-inplace-002）
- **事实 10：** 种子 2225 示例：帧长 73 B、CRC16=0xAB61、RSSI -65 dBm、退避 1 s、输入约 1145 token/输出约 425 token（示例单价折算 USD 0.000853）（D02-inplace-002）

### 工程边界与上下文（D02-inplace-002）

围绕「反例在提示中的正确用法」（记录 D02-inplace-002），工程对象是 BLE GATT/GAP 连接与通知，本轮用 任务书五件套 把现象、证据与验收拆成可复跑步骤，种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877）。（记录 S2225-6179/1） 每条结论都对应 Bluetooth SIG 规范页 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D02-inplace-002）。（记录 S2225-6179/2）

将 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F 列为 D02-inplace-002 的必填证据（编号 S2225-6179）。 工作底稿里应保留这一条：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流（D02-inplace-002 / S2225-6179）（补充：见「反例在提示中的正确用法」）。 记录 D02-inplace-002 的关键前提：典型故障现象：写特征返回 ATT 0x0D；对应 S2225-6179 的证据文件。

另一条可核验信息：典型故障现象：notify 不触发或丢包；它决定 BLE GATT/GAP 连接与通知 的排错顺序与回退点（D02-inplace-002 / S2225-6179）（补充：见「反例在提示中的正确用法」）。 另一条可核验信息：日志样例：W (15320) bt: supervision timeout, reason=0x08；它决定 BLE GATT/GAP 连接与通知 的排错顺序与回退点（D02-inplace-002 / S2225-6179）（补充：见「反例在提示中的正确用法」）。 示例值核对行（D02-inplace-002 / S2225-6179）：89 B、CRC16=0x4671、-81 dBm、退避 2 s、token 1161/441、费用 USD 0.000877。

若日志或抓包与预期不符，先复核 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 与版本信息，再调整假设（D02-inplace-002）（补充：见「反例在提示中的正确用法」）。（记录 S2225-6179/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S2225-6179/4）

在 D02-inplace-002 的核查（编号 S2225-6179）中，任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改。 另一条可核验信息：CCCD 没有写入或写入了错误句柄；它决定 BLE GATT/GAP 连接与通知 的排错顺序与回退点（D02-inplace-002 / S2225-6179）。 具体到 D02-inplace-002：写目标与完成定义（一条可执行验收命令）。 对 D02-inplace-002 的预算口径（S2225-6179）：输入 1161 token、输出 441 token、折算 USD 0.000877；伴随 0x4671/89 B/-81 dBm/2 s 的复算参数。

页面 D02-inplace-002 面向需要交付结果的读者：核心是 BLE GATT/GAP 连接与通知 的 任务书五件套，参数按 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 核对，种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877）。（记录 S2225-6179/5） 本页 D02-inplace-002 的种子算例（S2225-6179）：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（USD 0.000877）。 本页算例/预算口径：种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S2225-6179/6）

对 D02-inplace-002 而言，写清允许修改范围与验收/回滚标准，这是后续判定与回归的依据（S2225-6179）。 从 BLE GATT/GAP 连接与通知 的观测点出发，目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-inplace-002）；D02-inplace-002 的复跑结果记入 S2225-6179。 将 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-inplace-002） 列为 D02-inplace-002 的必填证据（编号 S2225-6179）。

### 实践要点速览（8 条）（D02-inplace-002）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。 记录 D02-inplace-002：对象 BLE GATT/GAP 连接与通知，方法 任务书五件套，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。 本页输入标识 task-brief-ble-gatt，来源锚点 Bluetooth SIG 规范页，算例/预算 种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。 核验口径 D02-inplace-002：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D02-inplace-002：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D02-inplace-002）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D02-inplace-002）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险 连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D02-inplace-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D02-inplace-002）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D02-inplace-002）

以下命令按 BLE GATT/GAP 连接与通知 与 任务书五件套 的路径改写后执行，输出与版本需保存到证据目录（记录 D02-inplace-002）（补充：见「反例在提示中的正确用法」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877）
sha256sum evidence_D02-inplace-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-inplace-002）

```yaml
task_id: D02-inplace-002
objective: "反例在提示中的正确用法"
domain: "ble-gatt"
method: "任务书五件套"
params: "ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连接保持 10 min 无断开"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 记录与判定表（D02-inplace-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「反例在提示中的正确用法」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「反例在提示中的正确用法」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「反例在提示中的正确用法」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「反例在提示中的正确用法」核对：写目标与完成定义（一条可执行验收命令）。 | 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-inplace-002） |
| 检查维度 5 | 「反例在提示中的正确用法」核对：列出输入证据路径与版本。 | 是否满足「列出输入证据路径与版本。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-inplace-002） |

## 时间窗口与预算（D02-inplace-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1161 token / 输出约 441 token | 按示例单价折算 USD 0.000877；种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -81 dBm，帧长 89 B，CRC16=0x4671 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-inplace-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反例与修正（D02-inplace-002）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-inplace-002）。 纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-inplace-002）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页 的适用版本/章节需与 BLE GATT/GAP 连接与通知 匹配（D02-inplace-002）。 纠正：CCCD 没有写入或写入了错误句柄（记录 D02-inplace-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D02-inplace-002）。 纠正：特征长度/偏移校验缺失返回 0x0D（记录 D02-inplace-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2241 示例：帧长 89 B、CRC16=0x4671、RSSI -81 dBm、退避 2 s、输入约 1161 token/输出约 441 token（示例单价折算 USD 0.000877） 仅作口径说明，上板需仪器与环境记录（D02-inplace-002）。 纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-inplace-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-inplace-002）。 纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-inplace-002）。

### 交付前自查（D02-inplace-002）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-inplace-002）
- [ ] 列出输入证据路径与版本。（D02-inplace-002）
- [ ] 固定事实参数与来源，标注未知项。（D02-inplace-002）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-inplace-002）
- [ ] 任务书含验收命令与禁止项（D02-inplace-002）
- [ ] 上下文先给路径/时间窗再看全文（D02-inplace-002）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D02-inplace-002）
- [ ] 已核对 Bluetooth SIG 规范页 的适用版本/章节并标注来源（D02-inplace-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-inplace-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-inplace-002）

### 相关页面（D02-inplace-002）

- R05 对应新增页：[r05-002-task-brief-ble-gatt.md](r05-002-task-brief-ble-gatt.md)
- 同模块关联：[r01-024-topic.md](r01-024-topic.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

### 来源与口径核对（D02-inplace-002）

以下来源用于「反例在提示中的正确用法」R05 原位补充的口径核对（记录 D02-inplace-002），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
