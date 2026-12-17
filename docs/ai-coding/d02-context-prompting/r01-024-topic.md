---
title: "输入输出对示例的构造方法"
description: "输入输出对示例的构造方法：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

# 输入输出对示例的构造方法

「输入输出对示例的构造方法」要解决的问题不是多知道几个技巧，而是把任务书五件套、上下文分层与预算、few-shot、输出格式、验收约束、提示注入隔离与模板库变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **验收标准。** 在注入隔离标注块的产出过程中，验收标准是必须显式记录的字段，而不是事后补一段总结。 把约束与禁区相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 在把一个模糊的驱动迁移需求改写成任务书里处理验收标准时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
2. **模板版本化。** 面向为嵌入式项目设计验收命令落地模板版本化时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 在为嵌入式项目设计验收命令的复核环节，模板版本化通常对应一条可勾选的检查项和一个明确的证据存放位置。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
3. **Token 预算。** 如果只把Token 预算当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 「输入输出对示例的构造方法」的实践表明，越早明确Token 预算，后续越不容易在无关细节上反复消耗注意力。 当给外部 issue 内容加隔离边界涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
4. **反例设计。** 「输入输出对示例的构造方法」中容易出现的问题，大多可以追溯到反例设计没有被写清、没有被检查或没有被归档。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 学习「输入输出对示例的构造方法」时，不要只记住工具按钮，更要理解反例设计背后的原因：它让结果可追溯、可比较。 将验收命令清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
5. **压缩与检查点。** 对给外部 issue 内容加隔离边界而言，压缩与检查点提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 下次同类任务开始前先阅读上下文清单，确认上次的遗留项是否已经关闭。 针对「输入输出对示例的构造方法」，压缩与检查点首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
6. **输出格式约定。** 谈到输出格式约定，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 把输出格式约定纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 把约束与禁区的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
7. **迭代反馈。** 当团队同时处理不可信数据封装与任务书五件套时，迭代反馈帮助大家使用一致的术语、格式和验收口径。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 对初学者来说，迭代反馈是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
8. **Schema 校验。** 围绕「输入输出对示例的构造方法」展开工作时，Schema 校验应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 当需求发生变化时，Schema 校验也是影响分析的入口：先看变更触及哪些约束与验收项。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。

## 原理与操作框架

### 适用边界与前置条件
当团队同时处理上下文分层与任务书五件套时，验收标准帮助大家使用一致的术语、格式和验收口径。团队推广「输入输出对示例的构造方法」时宜从一个小而完整的闭环开始：选一个真实任务，按把一个模糊的驱动迁移需求改写成任务书的步骤走完计划、执行、验证与复盘，再用结果调整模板。在Few-shot 样例集中，上下文分层与任务书五件套的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。

### 执行步骤
1. 界定范围：说明「输入输出对示例的构造方法」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 把一个模糊的驱动迁移需求改写成任务书 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新Few-shot 样例集，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 验收标准 | 验收标准的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 模板版本化 | 模板版本化的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Token 预算 | Token 预算的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 反例设计 | 反例设计的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「输入输出对示例的构造方法」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "task": "输入输出对示例的构造方法",
  "scope": ["src/", "tests/"],
  "acceptance": ["build passes", "unit tests pass", "manual check logged"],
  "forbidden": ["disable warnings", "edit unrelated files"],
  "verified_at": "2026-12-16"
}}
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为Few-shot 样例集的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 上下文是否只保留高信号片段
- [ ] 外部文本是否标注为不可信数据
- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 目标是否能被一条命令判定
- [ ] 输出格式是否有校验器
- [ ] 是否记录了本次提示的变更
- [ ] 对「输入输出对示例的构造方法」的每个结论标注来源、核验日期与适用版本
- [ ] 确认Few-shot 样例集已归档，且把一个模糊的驱动迁移需求改写成任务书中的关键步骤可复现

## 常见误区与纠正

1. **误区：示例过多冲淡主要指令。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：在提示里要求模型保证绝不出错。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把整份日志原样粘进上下文。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有记录提示版本与效果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：对比：按验收条目反馈 vs 泛泛重写](./r01-deepen-024-acceptance-feedback-comparison.md)
- 同模块关联：[嵌入式场景 Few-shot：寄存器配置模板](./r01-025-few-shot.md)
- 同模块关联：[输出格式：补丁与 unified diff 约定](./r01-029-unified-diff.md)
- 跨模块阅读：[规格驱动开发总览：从提示到规格的转变](../d03-spec-driven/r01-001-spec-driver-overview.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- OWASP · LLM Prompt Injection Prevention Cheat Sheet：<https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP GenAI · LLM01 Prompt Injection：<https://genai.owasp.org/llmrisk/llm01-prompt-injection/>（2025/2026 版本页；核验日期：2026-12-16）
- Microsoft Learn · Prompt engineering techniques：<https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>（2026-12 当前文档；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/learn/getting-started-step-by-step>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（上下文与提示工程 · D02-inplace-003）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「输入输出对示例的构造方法」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「任务书五件套在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt /…」追加 10 条可核验事实、8 条新要点、任务书五件套 模板、反例与检查清单，并与 [R05 对应页](r05-003-task-brief-mqtt-tls.md) 双向互链。

「输入输出对示例的构造方法」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-inplace-003）。 本页按 任务书五件套 组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「输入输出对示例的构造方法」）。」，核验日期 2026-12-16；算例口径 种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023）。

### 场景事实卡：输入输出对示例的构造方法（D02-inplace-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D02-inplace-003 |
| 主题焦点 | 任务书五件套在 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto /… · 记录 D02-inplace-003 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D02-inplace-003 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D02-inplace-003 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D02-inplace-003 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。 · 记录 D02-inplace-003 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D02-inplace-003 |

### 关键字段与命令速查表：输入输出对示例的构造方法（D02-inplace-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D02-inplace-003） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-inplace-003 的版本、链接与复查周期 |

### 本页事实清单（D02-inplace-003）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-inplace-003）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-inplace-003）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-inplace-003）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-inplace-003）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-inplace-003）
- **事实 6：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D02-inplace-003）
- **事实 7：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D02-inplace-003）
- **事实 8：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D02-inplace-003）
- **事实 9：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D02-inplace-003）
- **事实 10：** 种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999）（D02-inplace-003）

### 场景拆解与工程边界（D02-inplace-003）

阅读「输入输出对示例的构造方法」（D02-inplace-003）前先确认 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按 任务书五件套 收集证据并运行 `openssl s_client -connect broker.example:8883 -servername brok…`。（记录 S2322-2370/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S2322-2370/2）

对 D02-inplace-003 而言，任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-inplace-003），这是后续判定与回归的依据（S2322-2370）。 围绕 D02-inplace-003，输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-inplace-003）；该条对应记录编号 S2322-2370。 对 D02-inplace-003 的验收而言，边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-inplace-003）；核对通过后登记 S2322-2370。

从风险控制角度，MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0（补充：见「输入输出对示例的构造方法」）。（D02-inplace-003）；在 D02-inplace-003 中把它写成失败注入或回归用例（S2322-2370）。 面向 MQTT 3.1.1/5 over TLS 联网与重连 的交叉验证：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权（补充：见「输入输出对示例的构造方法」）。（D02-inplace-003），与 S2322-2370 对应的日志/抓包时间窗一并归档（D02-inplace-003）。 编号 S2322-2370（D02-inplace-003）的算例条件：CRC16=0x6282，帧长 66 B，信号 -68 dBm，重试退避 8 s，预算 1258+538 token（USD 0.001023）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「输入输出对示例的构造方法」）。（记录 S2322-2370/3） 最终交付包含：证据包、命令记录、种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023） 的预算说明、风险清单与验收签字。（记录 S2322-2370/4）

对 D02-inplace-003 而言，种子 2322 示例：帧长 50 B、CRC16=0xC772、RSSI -52 dBm、退避 4 s、输入约 1242 token/输出约 522 token（示例单价折算 USD 0.000999）（D02-inplace-003），这是后续判定与回归的依据（S2322-2370）。 执行 任务书五件套 时注意：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16；最终由 D02-inplace-003 的清单核验（S2322-2370）。 围绕 D02-inplace-003，Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志；该条对应记录编号 S2322-2370。 对 D02-inplace-003 的预算口径（S2322-2370）：输入 1258 token、输出 538 token、折算 USD 0.001023；伴随 0x6282/66 B/-68 dBm/8 s 的复算参数。

页面 D02-inplace-003 以 MQTT 3.1.1/5 over TLS 联网与重连 为中心，不做范围外改动；主线 任务书五件套，种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023）。（记录 S2322-2370/5） 记录 D02-inplace-003/S2322-2370 的示例参数：66 B 帧、0x6282 校验、-68 dBm、8 s 退避、1258/538 token（USD 0.001023）。 遗留项须写清影响范围、临时绕过方式与到期复查日；D02-inplace-003 记录不得只留结论。（记录 S2322-2370/6）

将 典型故障现象：TLS 握手失败 -0x7280/cert verify failed 列为 D02-inplace-003 的必填证据（编号 S2322-2370）。 在执行记录中补充：日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280，并由 D02-inplace-003 的验收清单核对（S2322-2370）。 将 日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0 列为 D02-inplace-003 的必填证据（编号 S2322-2370）。

### 关键要点（8 条）（D02-inplace-003）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `openssl s_client -connect broker.example:8883 -servername brok…` 的退出码/摘要，再决定是否修改配置或代码。 记录 D02-inplace-003：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 任务书五件套，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 task-brief-mqtt-tls，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算 种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023）。
3. **事实参数与口径。** 参数与寄存器以 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。 核验口径 D02-inplace-003：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D02-inplace-003：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D02-inplace-003）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险：未做 SNTP 时间同步导致证书有效期检查失败。两者都应写成反例/失败注入并加入回归集。 反例记录（D02-inplace-003）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险 未做 SNTP 时间同步导致证书有效期检查失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023） 记录。 边界记录（D02-inplace-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D02-inplace-003）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D02-inplace-003）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连 与 任务书五件套 的路径改写后执行，输出与版本需保存到证据目录（记录 D02-inplace-003）（补充：见「输入输出对示例的构造方法」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
tshark -r mqtt.pcap -Y 'tls.handshake.extensions_server_name' -T fields -e tls.handshake.extensions_server_name
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023）
sha256sum evidence_D02-inplace-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-inplace-003）

```yaml
task_id: D02-inplace-003
objective: "输入输出对示例的构造方法"
domain: "mqtt-tls"
method: "任务书五件套"
params: "明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连续在线 24 h 无异常重连"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 核对、判定与证据矩阵（D02-inplace-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「输入输出对示例的构造方法」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「输入输出对示例的构造方法」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「输入输出对示例的构造方法」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「输入输出对示例的构造方法」核对：写目标与完成定义（一条可执行验收命令）。 | 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-inplace-003） |
| 检查维度 5 | 「输入输出对示例的构造方法」核对：列出输入证据路径与版本。 | 是否满足「列出输入证据路径与版本。」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D02-inplace-003） |

## 预算与权限边界表（D02-inplace-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1258 token / 输出约 538 token | 按示例单价折算 USD 0.001023；种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -68 dBm，帧长 66 B，CRC16=0x6282 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-inplace-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 误区与纠正（D02-inplace-003）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-inplace-003）。 纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-inplace-003）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范 的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连 匹配（D02-inplace-003）。 纠正：CA 证书未烧录或用错 SNI/域名（记录 D02-inplace-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 未做 SNTP 时间同步导致证书有效期检查失败，必须保留失败输出与 diff（D02-inplace-003）。 纠正：keepalive 过短且 PINGREQ 被阻塞（记录 D02-inplace-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2338 示例：帧长 66 B、CRC16=0x6282、RSSI -68 dBm、退避 8 s、输入约 1258 token/输出约 538 token（示例单价折算 USD 0.001023） 仅作口径说明，上板需仪器与环境记录（D02-inplace-003）。 纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-inplace-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-inplace-003）。 纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D02-inplace-003）。

### 验收检查清单（D02-inplace-003）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-inplace-003）
- [ ] 列出输入证据路径与版本。（D02-inplace-003）
- [ ] 固定事实参数与来源，标注未知项。（D02-inplace-003）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-inplace-003）
- [ ] 任务书含验收命令与禁止项（D02-inplace-003）
- [ ] 上下文先给路径/时间窗再看全文（D02-inplace-003）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-inplace-003）
- [ ] 已核对 OASIS MQTT 3.1.1 规范 的适用版本/章节并标注来源（D02-inplace-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-inplace-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-inplace-003）

### 关联页面（D02-inplace-003）

- R05 对应新增页：[r05-003-task-brief-mqtt-tls.md](r05-003-task-brief-mqtt-tls.md)
- 同模块关联：[r01-023-counterexample.md](r01-023-counterexample.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

### 引用来源与核验（D02-inplace-003）

以下来源用于「输入输出对示例的构造方法」R05 原位补充的口径核对（记录 D02-inplace-003），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
