---
title: "嵌入式场景 Few-shot：寄存器配置模板"
description: "嵌入式场景 Few-shot：寄存器配置模板：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

# 嵌入式场景 Few-shot：寄存器配置模板

处理「嵌入式场景 Few-shot：寄存器配置模板」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **提示评审。** 把提示评审纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 针对「嵌入式场景 Few-shot：寄存器配置模板」，提示评审首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
2. **验收标准。** 围绕「嵌入式场景 Few-shot：寄存器配置模板」展开工作时，验收标准应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 从风险控制视角看，验收标准是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
3. **可判定目标。** 学习「嵌入式场景 Few-shot：寄存器配置模板」时，不要只记住工具按钮，更要理解可判定目标背后的原因：它让结果可追溯、可比较。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 当团队同时处理可判定目标与计划先行时，可判定目标帮助大家使用一致的术语、格式和验收口径。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 下次同类任务开始前先阅读注入隔离标注块，确认上次的遗留项是否已经关闭。
4. **任务书五件套。** 在上下文与提示工程模块里，任务书五件套常与模板版本化一起出现，两者需要在同一份任务记录里互相印证。 把交付物定义的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 在提示版本记录的产出过程中，任务书五件套是必须显式记录的字段，而不是事后补一段总结。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
5. **不可信数据封装。** 当需求发生变化时，不可信数据封装也是影响分析的入口：先看变更触及哪些约束与验收项。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 对初学者来说，不可信数据封装是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 当为团队建立可复用提示模板库涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
6. **交付物定义。** 面向为团队建立可复用提示模板库落地交付物定义时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 将注入隔离标注块集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 处理「嵌入式场景 Few-shot：寄存器配置模板」时，先把交付物定义的合格标准写出来，再讨论用什么工具或模型去完成。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
7. **反例设计。** 如果只把反例设计当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把提示评审相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 对为团队建立可复用提示模板库而言，反例设计提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
8. **Few-shot 示例。** 「嵌入式场景 Few-shot：寄存器配置模板」的实践表明，越早明确Few-shot 示例，后续越不容易在无关细节上反复消耗注意力。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 「嵌入式场景 Few-shot：寄存器配置模板」中容易出现的问题，大多可以追溯到Few-shot 示例没有被写清、没有被检查或没有被归档。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。

## 原理与操作框架

### 适用边界与前置条件
对为嵌入式项目设计验收命令而言，提示评审提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。在输出 Schema中，环境与版本信息与Few-shot 示例的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。记录「嵌入式场景 Few-shot：寄存器配置模板」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

### 执行步骤
1. 界定范围：说明「嵌入式场景 Few-shot：寄存器配置模板」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为嵌入式项目设计验收命令 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新输出 Schema，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 提示评审 | 提示评审的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 验收标准 | 验收标准的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 可判定目标 | 可判定目标的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 任务书五件套 | 任务书五件套的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「嵌入式场景 Few-shot：寄存器配置模板」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "task": "嵌入式场景 Few-shot：寄存器配置模板",
  "scope": ["src/", "tests/"],
  "acceptance": ["build passes", "unit tests pass", "manual check logged"],
  "forbidden": ["disable warnings", "edit unrelated files"],
  "verified_at": "2026-12-16"
}}
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为输出 Schema的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 约束是否列出允许修改的路径
- [ ] 输出格式是否有校验器
- [ ] 是否写明工具链与芯片版本
- [ ] 目标是否能被一条命令判定
- [ ] 是否记录了本次提示的变更
- [ ] 外部文本是否标注为不可信数据
- [ ] 对「嵌入式场景 Few-shot：寄存器配置模板」的每个结论标注来源、核验日期与适用版本
- [ ] 确认输出 Schema已归档，且为嵌入式项目设计验收命令中的关键步骤可复现

## 常见误区与纠正

1. **误区：把整份日志原样粘进上下文。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：让模型自己宣布任务完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：把密钥和真实串口日志原文直接贴入。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：一次任务塞进多个不相关目标。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：反例：提示词越改越长没有版本](./r01-deepen-025-prompt-version-counterexample.md)
- 同模块关联：[嵌入式场景 Few-shot：错误日志诊断模板](./r01-026-few-shot.md)
- 同模块关联：[输出格式：表格与清单输出](./r01-030-checklist-output-format.md)
- 跨模块阅读：[规格驱动开发总览：从提示到规格的转变](../d03-spec-driven/r01-001-spec-driver-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- OWASP · LLM Prompt Injection Prevention Cheat Sheet：<https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP GenAI · LLM01 Prompt Injection：<https://genai.owasp.org/llmrisk/llm01-prompt-injection/>（2025/2026 版本页；核验日期：2026-12-16）
- Microsoft Learn · Prompt engineering techniques：<https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>（2026-12 当前文档；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/learn/getting-started-step-by-step>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（上下文与提示工程 · D02-inplace-004）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「嵌入式场景 Few-shot：寄存器配置模板」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「任务书五件套在 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x /…」追加 10 条可核验事实、8 条新要点、任务书五件套 模板、反例与检查清单，并与 [R05 对应页](r05-004-task-brief-lwip-tcp.md) 双向互链。

「嵌入式场景 Few-shot：寄存器配置模板」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-inplace-004）。 本页按 任务书五件套 组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「嵌入式场景 Few-shot：寄存器配置模板」）。」，核验日期 2026-12-16；算例口径 种子 2435 示例：帧长 43 B、CRC16=0x7E93、RSSI -55 dBm、退避 1 s、输入约 1355 token/输出约 155 token（示例单价折算 USD 0.000593）。

### 场景事实卡：嵌入式场景 Few-shot…（D02-inplace-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D02-inplace-004 |
| 主题焦点 | 任务书五件套在 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux… · 记录 D02-inplace-004 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D02-inplace-004 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D02-inplace-004 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D02-inplace-004 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。 · 记录 D02-inplace-004 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D02-inplace-004 |

### 寄存器与命令速查：嵌入式场景 Few-shot：寄存器配置模板（D02-inplace-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D02-inplace-004） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2435 示例：帧长 43 B、CRC16=0x7E93、RSSI -55 dBm、退避 1 s、输入约 1355 token/输出约 155 token（示例单价折算 USD 0.000593） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-inplace-004 的版本、链接与复查周期 |

### 可核验事实（10 条）（D02-inplace-004）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-inplace-004）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-inplace-004）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-inplace-004）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-inplace-004）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-inplace-004）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D02-inplace-004）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-inplace-004）
- **事实 8：** recv() 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D02-inplace-004）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-inplace-004）
- **事实 10：** 种子 2419 示例：帧长 27 B、CRC16=0xE383、RSSI -94 dBm、退避 16 s、输入约 1339 token/输出约 139 token（示例单价折算 USD 0.000568）（D02-inplace-004）

### 问题背景与适用边界（D02-inplace-004）

围绕「嵌入式场景 Few-shot：寄存器配置模板」（记录 D02-inplace-004），工程对象是 LwIP/TCP 协议栈与 Socket 排错，本轮用 任务书五件套 把现象、证据与验收拆成可复跑步骤，种子 2435 示例：帧长 43 B、CRC16=0x7E93、RSSI -55 dBm、退避 1 s、输入约 1355 token/输出约 155 token（示例单价折算 USD 0.000593）。（记录 S2419-5010/1） 每条结论都对应 lwIP 2.1.x 官方文档 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D02-inplace-004）。（记录 S2419-5010/2）

在 D02-inplace-004 的证据表中补一行：典型故障现象：大包发送卡住/半包解析错（编号 S2419-5010）。 围绕 D02-inplace-004，日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3；该条对应记录编号 S2419-5010。 将 任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改 列为 D02-inplace-004 的必填证据（编号 S2419-5010）。

针对 任务书五件套 的落地：未设置 recv/send 超时导致任务永久阻塞；把 D02-inplace-004 的判定结果写入 S2419-5010。 结合 任务书五件套，TCP 未处理部分读/写与 EAGAIN；若与预期不符，按 S2419-5010 回到原始证据定位（D02-inplace-004）。 本页 S2419-5010 复算样例：0x7E93（CRC16）、43 B 载荷、-55 dBm、1 s、1355/155 token、USD 0.000593，记录于 D02-inplace-004。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「嵌入式场景 Few-shot：寄存器配置模板」）。（记录 S2419-5010/3） 验收以「写目标与完成定义（一条可执行验收命令）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「嵌入式场景 Few-shot：寄存器配置模板」）。（记录 S2419-5010/4）

检查 D02-inplace-004 时不要漏掉：固定事实参数与来源，标注未知项；把它对应到编号 S2419-5010 的命令输出。 针对 任务书五件套 的落地：任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-inplace-004）；把 D02-inplace-004 的判定结果写入 S2419-5010。 工作底稿里应保留这一条：输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-inplace-004）（D02-inplace-004 / S2419-5010）。 记录 D02-inplace-004/S2419-5010 的示例参数：43 B 帧、0x7E93 校验、-55 dBm、1 s 退避、1355/155 token（USD 0.000593）。

本页 D02-inplace-004 处理「嵌入式场景 Few-shot：寄存器配置模板」，对象锁定为 LwIP/TCP 协议栈与 Socket 排错，方法以 任务书五件套 为主线，先固定 种子 2435 示例：帧长 43 B、CRC16=0x7E93、RSSI -55 dBm、退避 1 s、输入约 1355 token/输出约 155 token（示例单价折算 USD 0.000593）。（记录 S2419-5010/5） 编号 S2419-5010（D02-inplace-004）的算例条件：CRC16=0x7E93，帧长 43 B，信号 -55 dBm，重试退避 1 s，预算 1355+155 token（USD 0.000593）。 记录 D02-inplace-004 的下一步：按 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并保存输出；若仍失败，把 任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改 写成最小反例。（记录 S2419-5010/6）

记录 D02-inplace-004 的关键前提：边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-inplace-004）；对应 S2419-5010 的证据文件。 面向 LwIP/TCP 协议栈与 Socket 排错，TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-inplace-004）；若偏差超阈值，按 D02-inplace-004 的步骤回退（S2419-5010）。 复核 D02-inplace-004 时逐字确认：LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-inplace-004）（S2419-5010）。

### 关键要点（8 条）（D02-inplace-004）

1. **范围与完成定义。** 处理「嵌入式场景 Few-shot：寄存器配置模板」时先固定完成定义：以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并满足「写目标与完成定义（一条可执行验收命令）。」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。 记录 D02-inplace-004：对象 LwIP/TCP 协议栈与 Socket 排错，方法 任务书五件套，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 task-brief-lwip-tcp，来源锚点 lwIP 2.1.x 官方文档，算例/预算 种子 2435 示例：帧长 43 B、CRC16=0x7E93、RSSI -55 dBm、退避 1 s、输入约 1355 token/输出约 155 token（示例单价折算 USD 0.000593）。
3. **事实参数与口径。** 参数与寄存器以 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 为准，写清单位、位宽与条件（如 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…）；涉及写 1 清除/只读位需回读确认。 核验口径 D02-inplace-004：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D02-inplace-004：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 写目标与完成定义（一条可执行验收命令）。 与异常路径；保留 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D02-inplace-004）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D02-inplace-004）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险 未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D02-inplace-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D02-inplace-004）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D02-inplace-004）

以下命令按 LwIP/TCP 协议栈与 Socket 排错 与 任务书五件套 的路径改写后执行，输出与版本需保存到证据目录（记录 D02-inplace-004）（补充：见「嵌入式场景 Few-shot：寄存器配置模板」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2435 示例：帧长 43 B、CRC16=0x7E93、RSSI -55 dBm、退避 1 s、输入约 1355 token/输出约 155 token（示例单价折算 USD 0.000593）
sha256sum evidence_D02-inplace-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-inplace-004）

```yaml
task_id: D02-inplace-004
objective: "嵌入式场景 Few-shot：寄存器配置模板"
domain: "lwip-tcp"
method: "任务书五件套"
params: "IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10% 丢包下重连/重试成功"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 检查维度对照（D02-inplace-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「嵌入式场景 Few-shot：寄存器配置模板」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「嵌入式场景 Few-shot：寄存器配置模板」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「嵌入式场景 Few-shot：寄存器配置模板」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「嵌入式场景 Few-shot：寄存器配置模板」核对：写目标与完成定义（一条可执行验收命令）。 | 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-inplace-004） |
| 检查维度 5 | 「嵌入式场景 Few-shot：寄存器配置模板」核对：列出输入证据路径与版本。 | 是否满足「列出输入证据路径与版本。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-inplace-004） |

## 时间窗口与预算（D02-inplace-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1355 token / 输出约 155 token | 按示例单价折算 USD 0.000593；种子 2435 示例：帧长 43 B、CRC16=0x7E93、RSSI -55 dBm、退避 1 s、输入约 1355 token/输出约 155 token（示例单价折算 USD 0.000593） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -55 dBm，帧长 43 B，CRC16=0x7E93 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-inplace-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 失败样例与纠正（D02-inplace-004）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-inplace-004）。 纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-inplace-004）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档 的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错 匹配（D02-inplace-004）。 纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D02-inplace-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D02-inplace-004）。 纠正：TCP 未处理部分读/写与 EAGAIN（记录 D02-inplace-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2435 示例：帧长 43 B、CRC16=0x7E93、RSSI -55 dBm、退避 1 s、输入约 1355 token/输出约 155 token（示例单价折算 USD 0.000593） 仅作口径说明，上板需仪器与环境记录（D02-inplace-004）。 纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-inplace-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-inplace-004）。 纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-inplace-004）。

### 签字前检查（D02-inplace-004）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-inplace-004）
- [ ] 列出输入证据路径与版本。（D02-inplace-004）
- [ ] 固定事实参数与来源，标注未知项。（D02-inplace-004）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-inplace-004）
- [ ] 任务书含验收命令与禁止项（D02-inplace-004）
- [ ] 上下文先给路径/时间窗再看全文（D02-inplace-004）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D02-inplace-004）
- [ ] 已核对 lwIP 2.1.x 官方文档 的适用版本/章节并标注来源（D02-inplace-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-inplace-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-inplace-004）

### 相关条目（D02-inplace-004）

- R05 对应新增页：[r05-004-task-brief-lwip-tcp.md](r05-004-task-brief-lwip-tcp.md)
- 同模块关联：[r01-023-counterexample.md](r01-023-counterexample.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

### 来源与核验日期（D02-inplace-004）

以下来源用于「嵌入式场景 Few-shot：寄存器配置模板」R05 原位补充的口径核对（记录 D02-inplace-004），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-004）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-004）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-004）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-004）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-004）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-004）
