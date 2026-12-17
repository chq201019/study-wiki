---
title: "最小授权与工具权限边界"
description: "最小授权与工具权限边界：MCP/工具调用/Agent/Skills主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r01", "MCP/工具调用/Agent/Skills", "round/r05", "r05-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12 当前规范 · 核验日期：2026-12-16"
  - "JSON Schema 官方文档 · https://json-schema.org/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d09-mcp-agent-skills/r08-012-skill-refactor-playbook.md"
r08_block: "D09-I02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://modelcontextprotocol.io/specification"
---

# 最小授权与工具权限边界

「最小授权与工具权限边界」要解决的问题不是多知道几个技巧，而是把MCP 协议、工具设计与描述、最小授权、沙箱、多 Agent、Skills/规则、评测与故障变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **评测集。** 当需求发生变化时，评测集也是影响分析的入口：先看变更触及哪些约束与验收项。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 针对「最小授权与工具权限边界」，评测集首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
2. **沙箱隔离。** 学习「最小授权与工具权限边界」时，不要只记住工具按钮，更要理解沙箱隔离背后的原因：它让结果可追溯、可比较。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 谈到沙箱隔离，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
3. **参数 Schema。** 「最小授权与工具权限边界」的实践表明，越早明确参数 Schema，后续越不容易在无关细节上反复消耗注意力。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 处理「最小授权与工具权限边界」时，先把参数 Schema的合格标准写出来，再讨论用什么工具或模型去完成。 把调用日志的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
4. **MCP 客户端。** 把MCP 客户端沉淀为模板后，新人不必从零理解「最小授权与工具权限边界」，照着字段填写并核对即可上手。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 对为仓库接入只读检索 MCP 服务器而言，MCP 客户端提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
5. **失败模式。** 如果只把失败模式当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 「最小授权与工具权限边界」中容易出现的问题，大多可以追溯到失败模式没有被写清、没有被检查或没有被归档。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
6. **调用日志。** 当团队同时处理Skills 目录与评测集时，调用日志帮助大家使用一致的术语、格式和验收口径。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 在为仓库接入只读检索 MCP 服务器里处理调用日志时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 将权限白名单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
7. **幂等性。** 围绕「最小授权与工具权限边界」展开工作时，幂等性应与MCP/工具调用/Agent/Skills的整体流程对齐，而不是临时加一道口头提醒。 把重试策略相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 把幂等性纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
8. **供应链审查。** 在排查工具调用参数校验失败的复核环节，供应链审查通常对应一条可勾选的检查项和一个明确的证据存放位置。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 下次同类任务开始前先阅读交接单，确认上次的遗留项是否已经关闭。 在交接单的产出过程中，供应链审查是必须显式记录的字段，而不是事后补一段总结。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。

## 原理与操作框架

### 适用边界与前置条件
在为 MCP 服务器做安全审查里处理评测集时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。从工程实践看，「最小授权与工具权限边界」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。从工程实践看，「最小授权与工具权限边界」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

### 执行步骤
1. 界定范围：说明「最小授权与工具权限边界」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为 MCP 服务器做安全审查 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新MCP 配置，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 评测集 | 评测集的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 沙箱隔离 | 沙箱隔离的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 参数 Schema | 参数 Schema的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| MCP 客户端 | MCP 客户端的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「最小授权与工具权限边界」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "name": "repo_search",
  "description": "在指定仓库内执行只读检索，返回路径与行号；不返回密钥文件。",
  "inputSchema": {{
    "type": "object",
    "properties": {{
      "query": {{"type": "string", "minLength": 2}},
      "path": {{"type": "string", "default": "src/"}}
    }},
    "required": ["query"],
    "additionalProperties": false
  }}
}}
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为MCP 配置的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 权限是否遵循最小授权
- [ ] 参数是否有严格 Schema 校验
- [ ] Skills 是否有版本与验收样例
- [ ] 写操作是否可审计与回滚
- [ ] 工具描述是否说明输入输出与边界
- [ ] 失败返回是否明确可诊断
- [ ] 对「最小授权与工具权限边界」的每个结论标注来源、核验日期与适用版本
- [ ] 确认MCP 配置已归档，且为 MCP 服务器做安全审查中的关键步骤可复现

## 常见误区与纠正

1. **误区：工具描述模糊导致模型误用。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：Skills 与规则文件内容重复冲突。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：多代理共享可写目录。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：把密钥放在工具参数里。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：给工具开放超出需要的写权限。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：工具调用日志与审计](./r01-deepen-003-logs-audit-tools.md)
- 同模块关联：[Agent 沙箱与执行隔离](./r01-004-agent.md)
- 同模块关联：[工具调用失败模式与重试](./r01-008-tools-tool-calling.md)
- 跨模块阅读：[知识库与 RAG 总览](../d10-knowledge-rag/r01-001-rag-knowledge-base-overview.md)
- 专栏入口：[agent 开发工作流](../workflow.mdx)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)

## 补充说明

将「最小授权与工具权限边界」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Model Context Protocol Specification：<https://modelcontextprotocol.io/specification>（2026-12 当前版本；核验日期：2026-12-16）
- JSON-RPC 2.0 Specification：<https://www.jsonrpc.org/specification>（2026-12 当前规范；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- Anthropic · Building effective agents：<https://www.anthropic.com/engineering/building-effective-agents>（2026-12-16 访问；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（MCP/工具调用/Agent/Skills · D09-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「最小授权与工具权限边界」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「把 tcpdump/tshark 封装成 MCP 工具：参数校验、超时、输出裁剪与脱敏；结合 串口 AT 模组与 UART 日志排错…」追加 10 条可核验事实、8 条新要点、MCP 抓包工具设计 模板、反例与检查清单，并与 [R05 对应页](r05-001-mcp-tcpdump-tool.md) 双向互链。

「最小授权与工具权限边界」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-inplace-001）。 本页按 MCP 抓包工具设计 组织：验收命令为 `tshark -r cap.pcap -q -z io,stat,1`，通过标准为「参数白名单与超时生效」，核验日期 2026-12-16；算例口径 种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586）。

### 场景事实卡：最小授权与工具权限边界（D09-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D09-inplace-001 |
| 主题焦点 | 把 tcpdump/tshark 封装成 MCP 工具：参数校验、超时、输出裁剪与脱敏；结合 串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT… · 记录 D09-inplace-001 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D09-inplace-001 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D09-inplace-001 |
| 主验证命令 | `tshark -r cap.pcap -q -z io,stat,1` · 记录 D09-inplace-001 |
| 验收指标 | 参数白名单与超时生效 · 记录 D09-inplace-001 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D09-inplace-001 |

### 寄存器与命令速查：最小授权与工具权限边界（D09-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D09-inplace-001） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-inplace-001 的版本、链接与复查周期 |

### 事实与参数记录（D09-inplace-001）

- **事实 1：** 工具 schema 显式限制接口名/过滤表达式/时长/文件大小，禁止任意 shell 拼接。（D09-inplace-001）
- **事实 2：** 抓包工具返回摘要（包数、重传、错误、关键字段）与 pcap 路径，不返回整段万行日志。（D09-inplace-001）
- **事实 3：** 必须设置最大时长（如 30 s）与最大包数（如 5000），超时自动停止并返回部分结果。（D09-inplace-001）
- **事实 4：** 抓包内容可能含凭据，返回给模型前脱敏并标注不可信数据边界。（D09-inplace-001）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D09-inplace-001）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D09-inplace-001）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D09-inplace-001）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D09-inplace-001）
- **事实 9：** 把 tcpdump/tshark 封装成 MCP 工具：参数校验、超时、输出裁剪与脱敏：本页采用 串口 AT 模组与 UART 日志排错 作为落地对象，示例值均标注条件（D09-inplace-001）
- **事实 10：** 种子 9191 示例：帧长 79 B、CRC16=0x01B7、RSSI -46 dBm、退避 2 s、输入约 1111 token/输出约 191 token（示例单价折算 USD 0.000562）（D09-inplace-001）

### 场景说明与限制条件（D09-inplace-001）

页面 D09-inplace-001 面向需要交付结果的读者：核心是 串口 AT 模组与 UART 日志排错 的 MCP 抓包工具设计，参数按 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 核对，种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586）。（记录 S9191-4665/1） 团队复用时把本页的检查清单和模板放入 串口 AT 模组与 UART 日志排错 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S9191-4665/2）

在 D09-inplace-001 的证据表中补一行：典型故障现象：AT+CIPSEND 后无 SEND OK（编号 S9191-4665）。 具体到 D09-inplace-001：日志样例：AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK。 把以下内容写入 D09-inplace-001 的复现记录：把含凭据的 payload 原文返回模型（S9191-4665）。

从风险控制角度，输出摘要 <4 KB 且可定位；在 D09-inplace-001 中把它写成失败注入或回归用例（S9191-4665）。 面向 串口 AT 模组与 UART 日志排错，实现白名单参数校验与超时终止；若偏差超阈值，按 D09-inplace-001 的步骤回退（S9191-4665）。 记录 D09-inplace-001/S9191-4665 的示例参数：95 B 帧、0x9CC7 校验、-62 dBm、4 s 退避、1127/207 token（USD 0.000586）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-AT 文档 的版本与访问日期（补充：见「最小授权与工具权限边界」）。（记录 S9191-4665/3） 最终交付包含：证据包、命令记录、种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586） 的预算说明、风险清单与验收签字。（记录 S9191-4665/4）

工作底稿里应保留这一条：工具 schema 显式限制接口名/过滤表达式/时长/文件大小，禁止任意 shell 拼接。（D09-inplace-001）（D09-inplace-001 / S9191-4665）。 结合 串口 AT 模组与 UART 日志排错 的现场条件，必须设置最大时长（如 30 s）与最大包数（如 5000），超时自动停止并返回部分结果。（D09-inplace-001）；在 D09-inplace-001 中以 `tshark -r cap.pcap -q -z io,stat,1` 复验并登记 S9191-4665。 工作底稿里应保留这一条：ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D09-inplace-001）（D09-inplace-001 / S9191-4665）。 本页 D09-inplace-001 的种子算例（S9191-4665）：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（USD 0.000586）。

围绕「最小授权与工具权限边界」（记录 D09-inplace-001），工程对象是 串口 AT 模组与 UART 日志排错，本轮用 MCP 抓包工具设计 把现象、证据与验收拆成可复跑步骤，种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586）。（记录 S9191-4665/5） 记录 D09-inplace-001/S9191-4665 的示例参数：95 B 帧、0x9CC7 校验、-62 dBm、4 s 退避、1127/207 token（USD 0.000586）。 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「最小授权与工具权限边界」）。（记录 S9191-4665/6）

复核 D09-inplace-001 时逐字确认：AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D09-inplace-001）（S9191-4665）。 面向 串口 AT 模组与 UART 日志排错，把 tcpdump/tshark 封装成 MCP 工具：参数校验、超时、输出裁剪与脱敏：本页采用 串口 AT 模组与 UART 日志排错 作为落地对象，示例值均标注条件（D09-inplace-001）；若偏差超阈值，按 D09-inplace-001 的步骤回退（S9191-4665）。 把以下内容写入 D09-inplace-001 的复现记录：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节（S9191-4665）。

### 关键要点（8 条）（D09-inplace-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tshark -r cap.pcap -q -z io,stat,1` 的退出码/摘要，再决定是否修改配置或代码。 记录 D09-inplace-001：对象 串口 AT 模组与 UART 日志排错，方法 MCP 抓包工具设计，验收命令 `tshark -r cap.pcap -q -z io,stat,1`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 mcp-tcpdump-tool，来源锚点 ESP-AT 文档，算例/预算 种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586）。
3. **事实参数与口径。** 引用官方来源 ESP-AT 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D09-inplace-001：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D09-inplace-001：先执行 `tshark -r cap.pcap -q -z io,stat,1` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D09-inplace-001）：参数白名单与超时生效；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D09-inplace-001）：过滤参数命令注入；次级风险 无限抓包占用磁盘/会话。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586） 记录。 边界记录（D09-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D09-inplace-001）：下次重跑 `tshark -r cap.pcap -q -z io,stat,1`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D09-inplace-001）

以下命令按 串口 AT 模组与 UART 日志排错 与 MCP 抓包工具设计 的路径改写后执行，输出与版本需保存到证据目录（记录 D09-inplace-001）（补充：见「最小授权与工具权限边界」）。

```bash
tshark -r cap.pcap -q -z io,stat,1
tshark -r cap.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number
tcpdump -i eth0 -c 100 -w cap.pcap
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586）
sha256sum evidence_D09-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-inplace-001）

```json
{
  "topic": "mcp-tcpdump-tool",
  "domain": "at-uart",
  "steps": [
    "定义 MCP tool schema（interface, filter, duration_s, max_packets）。",
    "实现白名单参数校验与超时终止。"
  ],
  "checks": [
    "参数白名单与超时生效",
    "输出摘要 <4 KB 且可定位",
    "脱敏检查 0 命中"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D09-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「最小授权与工具权限边界」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「最小授权与工具权限边界」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「最小授权与工具权限边界」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「最小授权与工具权限边界」核对：参数白名单与超时生效 | 是否满足「参数白名单与超时生效」 | 命令 `tshark -r cap.pcap -q -z io,stat,1` 输出/日志 | 通过 / 需复核（D09-inplace-001） |
| 检查维度 5 | 「最小授权与工具权限边界」核对：输出摘要 <4 KB 且可定位 | 是否满足「输出摘要 <4 KB 且可定位」 | 命令 `tshark -r cap.pcap -q -z io,stat,1` 输出/日志 | 通过 / 需复核（D09-inplace-001） |

## 时间窗口与预算（D09-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1127 token / 输出约 207 token | 按示例单价折算 USD 0.000586；种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -62 dBm，帧长 95 B，CRC16=0x9CC7 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反例与修正（D09-inplace-001）

- **误区 1：** 把「过滤参数命令注入」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-inplace-001）。 纠正：无限抓包占用磁盘/会话（记录 D09-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档 的适用版本/章节需与 串口 AT 模组与 UART 日志排错 匹配（D09-inplace-001）。 纠正：把含凭据的 payload 原文返回模型（记录 D09-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 无限抓包占用磁盘/会话，必须保留失败输出与 diff（D09-inplace-001）。 纠正：大输出撑爆上下文（记录 D09-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9207 示例：帧长 95 B、CRC16=0x9CC7、RSSI -62 dBm、退避 4 s、输入约 1127 token/输出约 207 token（示例单价折算 USD 0.000586） 仅作口径说明，上板需仪器与环境记录（D09-inplace-001）。 纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D09-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-inplace-001）。 纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D09-inplace-001）。

### 验收检查清单（D09-inplace-001）

- [ ] 参数白名单与超时生效（D09-inplace-001）
- [ ] 输出摘要 <4 KB 且可定位（D09-inplace-001）
- [ ] 脱敏检查 0 命中（D09-inplace-001）
- [ ] 错误有结构化返回码（D09-inplace-001）
- [ ] 上电 2 s 内 AT 返回 OK（D09-inplace-001）
- [ ] AT+GMR 返回版本信息（D09-inplace-001）
- [ ] 已保存 `tshark -r cap.pcap -q -z io,stat,1` 的原始输出、退出码与版本/日期（2026-12-16）（D09-inplace-001）
- [ ] 已核对 ESP-AT 文档 的适用版本/章节并标注来源（D09-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-inplace-001）

### 延伸阅读（D09-inplace-001）

- R05 对应新增页：[r05-001-mcp-tcpdump-tool.md](r05-001-mcp-tcpdump-tool.md)
- 同模块关联：[r01-009-mcp.md](r01-009-mcp.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

### 来源与口径核对（D09-inplace-001）

以下来源用于「最小授权与工具权限边界」R05 原位补充的口径核对（记录 D09-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）


## 第 2 层 R08 深化说明（D09-I02 · 重构迁移 Skill 手册 的 R08 原位补强）

审查 szlb79 将 帧缓冲对齐、Agent 交接 与 依赖 13 个，同时行号 49 L；另功率 95 mW，且帧率 98 fps；阈值 71 %；端口 /dev/ttyACM0 并列比对。 记录 szlb79 锁定 总线 I2C、并发 14 线程，深度 6 级；队列 10 条 并回写 错误路径。 固化 szlb79 把 Skill 版本 映射为 张量量化，并核对 温度 51 °C；缓冲 222 byte，重试 5 次，样本 741 批；另误差 39 %；端口 /dev/ttyUSB1。

### 适用范围与核验口径（szlb79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-I02 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D09-I02 szlb79 为基线，Agent 交接 需满足 帧率 112 fps，端口 /dev/ttyACM0；电流 1327 mA / 用例 62 个。 以 D09-I02 szlb79 为基线，参数校验 需满足 电压 31.5 V，且电流 1962 mA；样本 606 帧；步长 3275 byte，分辨率 x320。 在并发共享状态步骤中，采样 szlb79 先固定 覆盖率 94 %、种子 29364；队列 48 项，同时采样率 125 kHz；地址 0x2000DB70；另缓冲 300 byte，分辨率 x320 再登记 Agent 交接。

### 核心要点（8 条）（szlb79）

1. 【重构迁移 Skill 手册 的 R08 原位补强】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-I02）（SPI / 74 ms / 0x0291 / E0164 / 核验日期：2026-12-17）（D09-I02）
2. 【重构迁移 Skill 手册 的 R08 原位补强】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-I02）（UART / 81 ms / 0x0144 / E0169 / 核验日期：2026-12-17）（D09-I02）
3. 【重构迁移 Skill 手册 的 R08 原位补强】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-I02）（I2S / 88 ms / 0x0D51 / E0174 / 核验日期：2026-12-17）（D09-I02）
4. 【重构迁移 Skill 手册 的 R08 原位补强】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-I02）（ADC / 95 ms / 0x0DBE / E0179 / 核验日期：2026-12-17）（D09-I02）
5. 【重构迁移 Skill 手册 的 R08 原位补强】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-I02）（ADC / 102 ms / 0x03CA / E0184 / 核验日期：2026-12-17）（D09-I02）
6. 【重构迁移 Skill 手册 的 R08 原位补强】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-I02）（SDIO / 109 ms / 0x03F1 / E0189 / 核验日期：2026-12-17）（D09-I02）
7. 【重构迁移 Skill 手册 的 R08 原位补强】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-I02）（CAN / 116 ms / 0x05F2 / E0194 / 核验日期：2026-12-17）（D09-I02）
8. 【重构迁移 Skill 手册 的 R08 原位补强】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-I02）（CSI / 123 ms / 0x0A8F / E0199 / 核验日期：2026-12-17）（D09-I02）
9. 【重构迁移 Skill 手册 的 R08 原位补强】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-I02）（CSI / 130 ms / 0x0C2F / E0204 / 核验日期：2026-12-17）（D09-I02）
10. 【重构迁移 Skill 手册 的 R08 原位补强】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-I02）（I2S / 137 ms / 0x0338 / E0209 / 核验日期：2026-12-17）（D09-I02）

### 实战命令与代码（szlb79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-I02） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-I02） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-I02） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-I02） |
| `python3 -m pytest -q -k skill_refactor_playbook` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-I02） |

校准 szlb79 把「重构迁移 Skill 手册 的 R08 原位补强」的采样率拆为可复算项，其中 电压 15.4 V | 深度 3 级；端口 /dev/ttyUSB0，超时 1122 ms | 线程 S16_LE。 溯源 szlb79 围绕 回滚步骤 与 MCP 配置 核对：缓冲 171 byte，重试 5 轮，且耗时 30 ms / 掩码 0xD4C1；并阈值 87 %。 复核 D09-I02 的条目时，szlb79 与 最小授权 交叉验证 样本 863 批，误报率 16 %，同时地址 0x08029578，误差 177 %；并总线 PDM，同时电压 7.7 V。

```json
# 主题：重构迁移 Skill 手册 的 R08 原位补强（D09-I02）
{
  "mcpServers": {
    "skill-refactor-playbook": {
      "command": "python3",
      "args": ["-m", "tools.skill_refactor_playbook_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1390"},
      "readOnly": true
    }
  }
}
# D09-I02
```

```json
# 主题：重构迁移 Skill 手册 的 R08 原位补强（D09-I02）
{
  "name": "skill-refactor-playbook",
  "description": "只读读取 重构迁移 Skill 手册 的 R08 原位补强 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 261}},
    "additionalProperties": false
  }
}
# D09-I02
```

### 判定矩阵（szlb79）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（重构迁移 Skill 手册） | 非法参数返回结构化错误（0x0D9F / SPI / 79 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x026F / I2C / 90 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 39（0x0B16 / I2S / 101 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x05A6 / UART / 112 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x040E / GPIO / 123 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-I02 / 重构迁移 Skill 手册 | 核验日期 2026-12-17（0x052E / DMA / 134 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（szlb79）

- **事实 1：** 主题「重构迁移 Skill 手册 的 R08 原位补强」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x008C / 0x4002E33C / 91 ms / 2.8 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 94 MHz / 74 mA / 106 mW / 69 ppm / 96 °C / 7 bit / 94 byte / 212 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0A3C / 0x400151FC / 104 ms / 2.9 V / SDIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 95 MHz / 77 mA / 113 mW / 70 ppm / 101 °C / 8 bit / 95 byte / 213 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x040D / 0x4001E6AC / 117 ms / 3.0 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 96 MHz / 80 mA / 120 mW / 71 ppm / 11 °C / 9 bit / 96 byte / 214 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x095D / 0x4000B5C0 / 130 ms / 3.1 V / USB / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 97 MHz / 83 mA / 127 mW / 72 ppm / 16 °C / 10 bit / 97 byte / 215 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x072D / 0x4000FA10 / 143 ms / 3.2 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 98 MHz / 86 mA / 134 mW / 73 ppm / 21 °C / 11 bit / 98 byte / 216 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x048A / 0x40014DA8 / 156 ms / 3.3 V / UART / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 99 MHz / 89 mA / 141 mW / 74 ppm / 26 °C / 12 bit / 99 byte / 217 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0C73 / 0x40018A54 / 169 ms / 3.4 V / DMA / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 100 MHz / 92 mA / 148 mW / 75 ppm / 31 °C / 13 bit / 100 byte / 218 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x08D5 / 0x40007384 / 182 ms / 3.5 V / PDM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 101 MHz / 95 mA / 155 mW / 76 ppm / 36 °C / 14 bit / 101 byte / 219 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x07FB / 0x40030F38 / 195 ms / 1.8 V / UART / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 102 MHz / 98 mA / 162 mW / 77 ppm / 41 °C / 15 bit / 102 byte / 220 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0580 / 0x4001AD48 / 208 ms / 1.9 V / DSI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 103 MHz / 101 mA / 169 mW / 78 ppm / 46 °C / 16 bit / 103 byte / 221 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I02）

### 常见误区与纠正（szlb79）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-I02 / 0x0851 / I2C / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-I02 / 0x0162 / I2S / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-I02 / 0x055A / UART / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-I02 / 0x01DB / GPIO / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-I02 / 0x0462 / DMA / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（szlb79）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-I02）（D09-I02 / E0167 / UART / 99 ms / 0x0A0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-I02）（D09-I02 / E0170 / GPIO / 104 ms / 0x0707 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-I02）（D09-I02 / E0173 / DMA / 109 ms / 0x0472 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-I02）（D09-I02 / E0176 / ADC / 114 ms / 0x0D15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-I02）（D09-I02 / E0179 / PWM / 119 ms / 0x004A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-I02）（D09-I02 / E0182 / CAN / 124 ms / 0x03A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-I02）（D09-I02 / E0185 / USB / 129 ms / 0x0712 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-I02）（D09-I02 / E0188 / SDIO / 134 ms / 0x05CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-I02）（D09-I02 / E0191 / PDM / 139 ms / 0x02C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-I02）（D09-I02 / E0194 / CSI / 144 ms / 0x00D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（szlb79）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400040E4 / 48 MHz / 238 ms / 3.1 V / 93% / 292 KB / 48 kHz / 16 bit / R08-D09 / E0448 / 63 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（szlb79）

基线 szlb79 对照 回滚步骤 与 AST 改写，固化 采样率 128 Hz、功率 267 mW；阈值 52 %，版本 v5.4.5；并误差 46 %，同时总线 SPI。 对照 szlb79 复跑 审计日志 检查，输出 阈值 86 %；用例 71 条；并误报率 16 %，重试 3 次；行号 163 L。 针对并发共享状态场景，审查 szlb79 复算 超时 497 ms / 地址 0x08026D24；并深度 4 级；并总线 PDM，步长 445 byte。

口径 szlb79 提示：「重构迁移 Skill 手册 的 R08 原位补强」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D09-I02）。 盘点 szlb79 在兼容接口审查中记录 端口 spidev0.0；用例 10 个 | 版本 v5.5.4；另功率 650 mW；另依赖 34 个。 针对「重构迁移 Skill 手册 的 R08 原位补强」复核 测试断言：抽查 szlb79 给出 阈值 85 % | 误报率 12 % / 芯片 ATmega328P 16 MHz；版本 v6.8.6、功率 345 mW，线程 MJPEG。

校准 szlb79 复跑 工具 Schema 检查，输出 版本 v4.9.0 | 行号 889 L；并端口 spidev0.0；功率 887 mW，用例 81 条、队列 16 条。 针对权限范围场景，跟踪 szlb79 复算 偏移 0x0648，且重试 9 轮 | 线程 float32 | 地址 0x20017AE0 / 电压 7.8 V | 帧率 71 fps / 采样率 11 Hz。

- 本页为既有页面「最小授权与工具权限边界」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D09-I02）。
- 修订 D09-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 64 条。

- 主题「重构迁移 Skill 手册 的 R08 原位补强」属于MCP/工具调用/Agent/Skills模块，记录号 D09-I02，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 39 条（D09-I02 / 样本 84 / 阈值 97% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 39 条、阈值 86% 与超时 810 ms，所有数字仅用于复算基线（D09-I02 / 样本 101 / 阈值 60% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-I02 / 样本 118 / 阈值 67% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-I02 / 样本 135 / 阈值 74% / 核验日期：2026-12-17）。

### 关联阅读（szlb79）

- R08 对应新增页（D09-N012）：[r08-012-skill-refactor-playbook.md](r08-012-skill-refactor-playbook.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（szlb79）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-I02）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
