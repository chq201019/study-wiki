---
title: "安全与许可证清单合集"
description: "安全与许可证清单合集：清单与模板库主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r01", "清单与模板库", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Keep a Changelog · https://keepachangelog.com/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Conventional Commits · https://www.conventionalcommits.org/ · 2026-12 当前规范 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 githooks · https://git-scm.com/docs/githooks · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# 安全与许可证清单合集

「安全与许可证清单合集」要解决的问题不是多知道几个技巧，而是把任务书、规格、评审、测试、排错、上线、安全、许可证、规则文件/hooks/CI 模板变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **模板审计。** 在定期清理过时模板字段里处理模板审计时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 对定期清理过时模板字段而言，模板审计提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 将上线清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
2. **模板版本。** 谈到模板版本，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 在清单与模板库模块里，模板版本常与ADR 模板一起出现，两者需要在同一份任务记录里互相印证。 把排错模板的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
3. **Hooks 模板。** 在为嵌入式驱动建立规格模板的复核环节，Hooks 模板通常对应一条可勾选的检查项和一个明确的证据存放位置。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 把Hooks 模板沉淀为模板后，新人不必从零理解「安全与许可证清单合集」，照着字段填写并核对即可上手。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
4. **复盘模板。** 把复盘模板纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 面向新任务开工前复制任务书模板落地复盘模板时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
5. **字段裁剪。** 在任务书模板的产出过程中，字段裁剪是必须显式记录的字段，而不是事后补一段总结。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 处理「安全与许可证清单合集」时，先把字段裁剪的合格标准写出来，再讨论用什么工具或模型去完成。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
6. **测试清单。** 「安全与许可证清单合集」中容易出现的问题，大多可以追溯到测试清单没有被写清、没有被检查或没有被归档。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 从风险控制视角看，测试清单是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
7. **规则文件模板。** 当需求发生变化时，规则文件模板也是影响分析的入口：先看变更触及哪些约束与验收项。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 针对「安全与许可证清单合集」，规则文件模板首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 把模板复用相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
8. **安全清单。** 学习「安全与许可证清单合集」时，不要只记住工具按钮，更要理解安全清单背后的原因：它让结果可追溯、可比较。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 下次同类任务开始前先阅读规则文件，确认上次的遗留项是否已经关闭。 「安全与许可证清单合集」的实践表明，越早明确安全清单，后续越不容易在无关细节上反复消耗注意力。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。

## 原理与操作框架

### 适用边界与前置条件
处理「安全与许可证清单合集」时，先把模板审计的合格标准写出来，再讨论用什么工具或模型去完成。将「安全与许可证清单合集」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。从工程实践看，「安全与许可证清单合集」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

### 执行步骤
1. 界定范围：说明「安全与许可证清单合集」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 定期清理过时模板字段 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新任务书模板，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 模板审计 | 模板审计的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 模板版本 | 模板版本的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Hooks 模板 | Hooks 模板的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 复盘模板 | 复盘模板的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「安全与许可证清单合集」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```bash
# Hooks 模板片段：安全与许可证清单合集
# 核验日期：2026-12-16；按项目脚本替换
exit 0  # 未通过检查时必须返回非零以阻断提交
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为任务书模板的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 规则文件是否与工具兼容
- [ ] 模板是否有版本号与更新日期
- [ ] 是否按风险等级裁剪
- [ ] 模板是否集中存放并可检索
- [ ] hooks 与 CI 模板是否实际测试
- [ ] 清单是否要求附证据
- [ ] 对「安全与许可证清单合集」的每个结论标注来源、核验日期与适用版本
- [ ] 确认任务书模板已归档，且定期清理过时模板字段中的关键步骤可复现

## 常见误区与纠正

1. **误区：团队模板散落在个人目录。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：hooks 模板没有失败退出码。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：规则文件与模板内容互相冲突。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：安全清单缺少核验日期。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：模板没有版本与适用日期。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：许可证核查清单详解](./r01-deepen-008-license-checklist.md)
- 同模块关联：[规则文件与提示模板合集](./r01-009-template-rules-file.md)
- 同模块关联：[规格与 ADR 模板合集](./r01-003-template-spec.md)
- 跨模块阅读：[评测与持续改进总览](../d19-evaluation-improvement/r01-001-evaluation-overview.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 补充说明

跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Keep a Changelog：<https://keepachangelog.com/>（2026-12 当前版本；核验日期：2026-12-16）
- Conventional Commits：<https://www.conventionalcommits.org/>（2026-12 当前规范；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 githooks：<https://git-scm.com/docs/githooks>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（清单与模板库 · D18-inplace-002）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「安全与许可证清单合集」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「BLE 广播/连接/MTU/GATT 读写通知/重连的验收清单；结合 串口 AT 模组与 UART 日志排错（ESP-AT…」追加 10 条可核验事实、8 条新要点、BLE 连接与 GATT 验收清单 模板、反例与检查清单，并与 [R05 对应页](r05-002-checklist-ble-connect.md) 双向互链。

「安全与许可证清单合集」不假设读者已记住手册细节，因此把对象「串口 AT 模组与 UART 日志排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-inplace-002）。 本页按 BLE 连接与 GATT 验收清单 组织：验收命令为 `btmon -w ble.btsnoop`，通过标准为「广播/连接参数达标」，核验日期 2026-12-16；算例口径 种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546）。

### 事实速查与参数表：安全与许可证清单合集（D18-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 串口 AT 模组与 UART 日志排错 · 记录 D18-inplace-002 |
| 主题焦点 | BLE 广播/连接/MTU/GATT 读写通知/重连的验收清单；结合 串口 AT 模组与 UART 日志排错（ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 +… · 记录 D18-inplace-002 |
| 关键参数/锚点 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED… · 记录 D18-inplace-002 |
| 寄存器/环境/约束 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass"… · 记录 D18-inplace-002 |
| 主验证命令 | `btmon -w ble.btsnoop` · 记录 D18-inplace-002 |
| 验收指标 | 广播/连接参数达标 · 记录 D18-inplace-002 |
| 适用版本/核验日期 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0…；核验日期：2026-12-16 · 记录 D18-inplace-002 |

### 寄存器与命令速查：安全与许可证清单合集（D18-inplace-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP-AT（ESP32-S3/C3）/ 外置 Wi-Fi/BLE/LoRa AT 模组 + STM32G4 UART / Linux ttyUSB0 (CH340/CP2102/FT232) | 页面对象 AT/UART（D18-inplace-002） |
| 关键参数与范围 | UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED；AT+CIPSEND=<len> 后等待 > 提示符再发 len 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user"… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | UART 115200 8N1 每字节约 86.8 µs；AT 命令响应 100 ms–5 s（Wi-Fi 连接 3–10 s）；AT+CIPSEND 等 '>' 超时 1–2 s；URC 随时插入 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART TX/RX 交叉、GND 共地、3.3 V 电平（不可直接接 5 V TTL 除非模块支持）、CH340/CP2102 驱动、流控 RTS/CTS 可选、模组 EN/RST | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF ; stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw ; AT+GMR | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | AT+CWMODE=1 OK ; AT+CWJAP="lab-ap","pass1234" WIFI CONNECTED WIFI GOT IP OK ; AT+CIPSEND=5 OK > hello SEND OK | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-at；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-inplace-002 的版本、链接与复查周期 |

### 核验事实列表（D18-inplace-002）

- **事实 1：** 覆盖：广播间隔与数据 ≤31 B、连接参数、MTU 协商、服务/特性读写、CCCD 通知、断开重连、越界错误码。（D18-inplace-002）
- **事实 2：** 测试含手机/iOS/Android 兼容、长包、错误偏移、并发 notify、断开 100 次。（D18-inplace-002）
- **事实 3：** 每条记录 btmon/日志证据与判定阈值。（D18-inplace-002）
- **事实 4：** 安全项检查配对/加密与密钥不打印。（D18-inplace-002）
- **事实 5：** ESP-AT 默认 UART0 端口速率为 115200 8N1；AT 命令以 \r\n 结束，成功返回 OK，失败返回 ERROR。（D18-inplace-002）
- **事实 6：** ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D18-inplace-002）
- **事实 7：** AT+CWMODE=1 为 Station、2 为 SoftAP、3 为 SoftAP+Station；AT+CWJAP="ssid","password" 连接 AP。（D18-inplace-002）
- **事实 8：** TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D18-inplace-002）
- **事实 9：** BLE 广播/连接/MTU/GATT 读写通知/重连的验收清单：本页采用 串口 AT 模组与 UART 日志排错 作为落地对象，示例值均标注条件（D18-inplace-002）
- **事实 10：** 种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942）（D18-inplace-002）

### 对象拆解与边界（D18-inplace-002）

面向 串口 AT 模组与 UART 日志排错 的「安全与许可证清单合集」（D18-inplace-002）：先列 BLE 连接与 GATT 验收清单 的输入/输出与判定阈值，再运行 `btmon -w ble.btsnoop` 对照结果。（记录 S8396-0522/1） 事实依据来自 ESP-AT 文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…。（记录 S8396-0522/2）

工作底稿里应保留这一条：长包/MTU 23 未覆盖（D18-inplace-002 / S8396-0522）。 在 D18-inplace-002 的核查（编号 S8396-0522）中，GATT 读写与错误码正确。 将 覆盖：广播间隔与数据 ≤31 B、连接参数、MTU 协商、服务/特性读写、CCCD 通知、断开重连、越界错误码。（D18-inplace-002） 列为 D18-inplace-002 的必填证据（编号 S8396-0522）。

从风险控制角度，测试含手机/iOS/Android 兼容、长包、错误偏移、并发 notify、断开 100 次。（D18-inplace-002）；在 D18-inplace-002 中把它写成失败注入或回归用例（S8396-0522）。 面向 串口 AT 模组与 UART 日志排错 的交叉验证：安全项检查配对/加密与密钥不打印。（D18-inplace-002），与 S8396-0522 对应的日志/抓包时间窗一并归档（D18-inplace-002）。 编号 S8396-0522（D18-inplace-002）的算例条件：CRC16=0xB41C，帧长 20 B，信号 -92 dBm，重试退避 4 s，预算 332+372 token（USD 0.000546）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「安全与许可证清单合集」）。（记录 S8396-0522/3） 本页算例/预算口径：种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S8396-0522/4）

把以下内容写入 D18-inplace-002 的复现记录：ESP-AT 基础命令：AT（测试）、AT+GMR（版本）、AT+RST（重启）、AT+RESTORE（恢复出厂）、AT+CWMODE、AT+CWJAP、AT+CIFSR。（D18-inplace-002）（S8396-0522）。 面向 串口 AT 模组与 UART 日志排错，TCP 透传/多连接流程：AT+CIPSTART="TCP","host",port → AT+CIPSEND=<len> → 等 '>' 后发送 len 字节 → 等 SEND OK。（D18-inplace-002）；若偏差超阈值，按 D18-inplace-002 的步骤回退（S8396-0522）。 检查 D18-inplace-002 时不要漏掉：种子 8396 示例：帧长 124 B、CRC16=0x190C、RSSI -76 dBm、退避 2 s、输入约 1716 token/输出约 356 token（示例单价折算 USD 0.000942）（D18-inplace-002）；把它对应到编号 S8396-0522 的命令输出。 记录 D18-inplace-002/S8396-0522 的示例参数：20 B 帧、0xB41C 校验、-92 dBm、4 s 退避、332/372 token（USD 0.000546）。

页面 D18-inplace-002 以 串口 AT 模组与 UART 日志排错 为中心，不做范围外改动；主线 BLE 连接与 GATT 验收清单，种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546）。（记录 S8396-0522/5） 编号 S8396-0522（D18-inplace-002）的算例条件：CRC16=0xB41C，帧长 20 B，信号 -92 dBm，重试退避 4 s，预算 332+372 token（USD 0.000546）。 本页算例/预算口径：种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S8396-0522/6）

本页证据要求写明：AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len；AT+MQTTUSERCFG=0,1,"cid","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；AT+MQTTPUB=0,"topic","data",1,0；AT+GMR 版本；AT+RST/AT+RESTORE，并据此记录 S8396-0522。 另一条可核验信息：USB-UART 转换器 + 逻辑分析仪/示波器看 TX/RX 波形 + 串口终端 miniterm/picocom + tcpdump 抓模组出口流量；它决定 串口 AT 模组与 UART 日志排错 的排错顺序与回退点（D18-inplace-002 / S8396-0522）。 检查 D18-inplace-002 时不要漏掉：典型故障现象：AT+CWJAP 返回 ERROR；把它对应到编号 S8396-0522 的命令输出。

### 实践要点速览（8 条）（D18-inplace-002）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `btmon -w ble.btsnoop` 的退出码/摘要，再决定是否修改配置或代码。 记录 D18-inplace-002：对象 串口 AT 模组与 UART 日志排错，方法 BLE 连接与 GATT 验收清单，验收命令 `btmon -w ble.btsnoop`。
2. **输入证据与上下文。** 把 ESP-AT 文档 的适用版本、章节与本地 `btmon -w ble.btsnoop` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 checklist-ble-connect，来源锚点 ESP-AT 文档，算例/预算 种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546）。
3. **事实参数与口径。** 引用官方来源 ESP-AT 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D18-inplace-002：UART 115200 8N1 默认（可 AT+UART_DEF 修改）；AT 命令以 CRLF 结束；响应 OK/ERROR；URC +IPD/+CWJAP/+MQTTDISCONNECTED…；寄存器/字段 AT+CWMODE=1 STA / 2 softAP / 3 softAP+STA；AT+CWJAP="ssid","pwd"；AT+CIFSR 查 IP；AT+CIPSTART="TCP","host",port；AT+CIPSEND=len…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D18-inplace-002：先执行 `btmon -w ble.btsnoop` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D18-inplace-002）：广播/连接参数达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D18-inplace-002）：未测 CCCD 未使能场景；次级风险 长包/MTU 23 未覆盖。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D18-inplace-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `btmon -w ble.btsnoop` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D18-inplace-002）：下次重跑 `btmon -w ble.btsnoop`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D18-inplace-002）

以下命令按 串口 AT 模组与 UART 日志排错 与 BLE 连接与 GATT 验收清单 的路径改写后执行，输出与版本需保存到证据目录（记录 D18-inplace-002）（补充：见「安全与许可证清单合集」）。

```bash
btmon -w ble.btsnoop
bluetoothctl  # connect; gatt.list-attributes
tshark -r ble.pcapng -Y 'btatt'
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 --eol CRLF
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw
# 证据保存与校验：种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546）
sha256sum evidence_D18-inplace-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-inplace-002）

```json
{
  "topic": "checklist-ble-connect",
  "domain": "at-uart",
  "steps": [
    "准备 nRF Connect 与 btmon 采集。",
    "按清单逐项测试并记录。"
  ],
  "checks": [
    "广播/连接参数达标",
    "GATT 读写与错误码正确",
    "100 次重连无泄漏"
  ],
  "source": "ESP-AT 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D18-inplace-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「安全与许可证清单合集」核对：AT 无响应/乱码 | 波特率/线序/电平/共地错误 | 逻辑分析仪看 TX 波形与位宽 | TX 115200 8N1 波形正确且回显 OK |
| 检查维度 2 | 「安全与许可证清单合集」核对：CWJAP 返回 ERROR | SSID/密码含特殊字符未转义或 AP 不可达 | 串口日志 + AP 连接日志 | 转义后连接成功并获得 IP |
| 检查维度 3 | 「安全与许可证清单合集」核对：CIPSEND 无 SEND OK | 未等待 > 直接发送或 len 与实际字节数不符 | 串口原始字节记录 | 等待 > 后发送精确 len 字节并收到 SEND OK |
| 检查维度 4 | 「安全与许可证清单合集」核对：广播/连接参数达标 | 是否满足「广播/连接参数达标」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D18-inplace-002） |
| 检查维度 5 | 「安全与许可证清单合集」核对：GATT 读写与错误码正确 | 是否满足「GATT 读写与错误码正确」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D18-inplace-002） |

## 预算与权限边界表（D18-inplace-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 332 token / 输出约 372 token | 按示例单价折算 USD 0.000546；种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 20 B，CRC16=0xB41C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-inplace-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 常见误区（D18-inplace-002）

- **误区 1：** 把「未测 CCCD 未使能场景」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-inplace-002）。 纠正：长包/MTU 23 未覆盖（记录 D18-inplace-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-AT 文档 的适用版本/章节需与 串口 AT 模组与 UART 日志排错 匹配（D18-inplace-002）。 纠正：断开后不重广播（记录 D18-inplace-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 长包/MTU 23 未覆盖，必须保留失败输出与 diff（D18-inplace-002）。 纠正：ATT 错误码与预期不符（记录 D18-inplace-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8412 示例：帧长 20 B、CRC16=0xB41C、RSSI -92 dBm、退避 4 s、输入约 332 token/输出约 372 token（示例单价折算 USD 0.000546） 仅作口径说明，上板需仪器与环境记录（D18-inplace-002）。 纠正：波特率不匹配或 TX/RX 未交叉/未共地（记录 D18-inplace-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-inplace-002）。 纠正：AT 命令未以 CRLF 结尾或发送过快未等响应（记录 D18-inplace-002）。

### 交付前自查（D18-inplace-002）

- [ ] 广播/连接参数达标（D18-inplace-002）
- [ ] GATT 读写与错误码正确（D18-inplace-002）
- [ ] 100 次重连无泄漏（D18-inplace-002）
- [ ] 加密与日志检查通过（D18-inplace-002）
- [ ] 上电 2 s 内 AT 返回 OK（D18-inplace-002）
- [ ] AT+GMR 返回版本信息（D18-inplace-002）
- [ ] 已保存 `btmon -w ble.btsnoop` 的原始输出、退出码与版本/日期（2026-12-16）（D18-inplace-002）
- [ ] 已核对 ESP-AT 文档 的适用版本/章节并标注来源（D18-inplace-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-inplace-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-inplace-002）

### 参考与互链（D18-inplace-002）

- R05 对应新增页：[r05-002-checklist-ble-connect.md](r05-002-checklist-ble-connect.md)
- 同模块关联：[r01-005-testing-checklist-acceptance.md](r01-005-testing-checklist-acceptance.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

### 引用来源与核验（D18-inplace-002）

以下来源用于「安全与许可证清单合集」R05 原位补充的口径核对（记录 D18-inplace-002），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-AT 文档：[https://docs.espressif.com/projects/esp-at/en/latest/esp32/](https://docs.espressif.com/projects/esp-at/en/latest/esp32/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-002）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-002）
- ESP-IDF GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-002）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-002）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-002）
