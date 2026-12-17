---
title: "团队配额与审批流程"
description: "团队配额与审批流程：成本与配额管理主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r01", "成本与配额管理", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-16 访问，价格以官网为准 · 核验日期：2026-12-16"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-16 访问，价格以官网为准 · 核验日期：2026-12-16"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "OpenRouter 模型与价格页 · https://openrouter.ai/models · 2026-12-16 访问，价格以官网为准 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# 团队配额与审批流程

本页围绕「团队配额与审批流程」给出可直接落地的方法、模板与验收口径，属于「成本与配额管理」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **上下文压缩。** 在成本与配额管理模块里，上下文压缩常与预算估算一起出现，两者需要在同一份任务记录里互相印证。 当为团队设置每日 token 预算涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 学习「团队配额与审批流程」时，不要只记住工具按钮，更要理解上下文压缩背后的原因：它让结果可追溯、可比较。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
2. **单元经济。** 在压缩长对话历史降低输入费用里处理单元经济时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 把单元经济沉淀为模板后，新人不必从零理解「团队配额与审批流程」，照着字段填写并核对即可上手。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
3. **失败预算。** 「团队配额与审批流程」的实践表明，越早明确失败预算，后续越不容易在无关细节上反复消耗注意力。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 对初学者来说，失败预算是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把团队配额相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
4. **异常检测。** 「团队配额与审批流程」中容易出现的问题，大多可以追溯到异常检测没有被写清、没有被检查或没有被归档。 把节能降本的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 当团队同时处理缓存命中与节能降本时，异常检测帮助大家使用一致的术语、格式和验收口径。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
5. **Token 计量。** 在成本报表的产出过程中，Token 计量是必须显式记录的字段，而不是事后补一段总结。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 把Token 计量纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
6. **异步队列。** 在把批量文档任务改为批处理的复核环节，异步队列通常对应一条可勾选的检查项和一个明确的证据存放位置。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 围绕「团队配额与审批流程」展开工作时，异步队列应与成本与配额管理的整体流程对齐，而不是临时加一道口头提醒。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
7. **成本归因。** 从风险控制视角看，成本归因是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 下次同类任务开始前先阅读月度复盘，确认上次的遗留项是否已经关闭。 处理「团队配额与审批流程」时，先把成本归因的合格标准写出来，再讨论用什么工具或模型去完成。 将月度复盘集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
8. **输入输出差异。** 对排查某天账单异常飙升而言，输入输出差异提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 当需求发生变化时，输入输出差异也是影响分析的入口：先看变更触及哪些约束与验收项。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。

## 原理与操作框架

### 适用边界与前置条件
当需求发生变化时，上下文压缩也是影响分析的入口：先看变更触及哪些约束与验收项。将「团队配额与审批流程」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。将「团队配额与审批流程」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。

### 执行步骤
1. 界定范围：说明「团队配额与审批流程」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 压缩长对话历史降低输入费用 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新成本报表，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 上下文压缩 | 上下文压缩的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 单元经济 | 单元经济的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 失败预算 | 失败预算的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 异常检测 | 异常检测的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「团队配额与审批流程」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```yaml
# Token 预算模板：团队配额与审批流程
# 核验日期：2026-12-16；价格以供应商官网为准
budget:
  daily_tokens: 500000
  per_task_max_tokens: 40000
  max_retries: 2
  max_cost_per_task_usd: 1.50
  model_tiers:
    simple: small-model
    standard: mid-model
    hard: large-model
alerts:
  daily_80_percent: notify-owner
  anomaly_spike: page-oncall
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为成本报表的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 缓存策略是否与任务匹配
- [ ] 模型分级是否按任务定义
- [ ] 预算是否覆盖输入、输出与工具调用
- [ ] 成本报表是否可归因到项目
- [ ] 重试是否设置次数与费用上限
- [ ] 是否有单任务 token 上限
- [ ] 对「团队配额与审批流程」的每个结论标注来源、核验日期与适用版本
- [ ] 确认成本报表已归档，且压缩长对话历史降低输入费用中的关键步骤可复现

## 常见误区与纠正

1. **误区：所有任务都用最贵模型。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：没有月度复盘与预算调整。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：账单告警阈值过晚。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有区分项目与团队成本。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：压缩历史丢失关键验收信息。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：成本归因报表结构](./r01-deepen-008-cost.md)
- 同模块关联：[成本归因与项目核算](./r01-009-cost.md)
- 同模块关联：[上下文压缩与缓存复用](./r01-003-context.md)
- 跨模块阅读：[安全、隐私与合规许可总览](../d13-security-compliance/r01-001-security-privacy-overview.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 补充说明

团队推广「团队配额与审批流程」时宜从一个小而完整的闭环开始：选一个真实任务，按为团队设置每日 token 预算的步骤走完计划、执行、验证与复盘，再用结果调整模板。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- OpenAI API Pricing：<https://openai.com/api/pricing/>（2026-12-16 访问，价格以官网为准；核验日期：2026-12-16）
- Anthropic Pricing：<https://www.anthropic.com/pricing>（2026-12-16 访问，价格以官网为准；核验日期：2026-12-16）
- opencode 官方文档：<https://opencode.ai/docs/>（2026-12 当前文档；核验日期：2026-12-16）
- OpenRouter 模型与价格页：<https://openrouter.ai/models>（2026-12-16 访问，价格以官网为准；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（成本与配额管理 · D12-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「团队配额与审批流程」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「对 MQTT/TLS 调试任务记录输入/输出/缓存 token 并核算单任务成本；结合 Wi-Fi STA/AP 配网与断连…」追加 10 条可核验事实、8 条新要点、抓包/日志任务的 Token 计量 模板、反例与检查清单，并与 [R05 对应页](r05-001-token-metering-mqtt.md) 双向互链。

「团队配额与审批流程」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D12-inplace-001）。 本页按 抓包/日志任务的 Token 计量 组织：验收命令为 `python3 tools/token_ledger.py summarize --since 2026-12-01`，通过标准为「每次调用有 token 明细」，核验日期 2026-12-16；算例口径 种子 2261 示例：帧长 109 B、CRC16=0xC845、RSSI -46 dBm、退避 2 s、输入约 1181 token/输出约 461 token（示例单价折算 USD 0.000907）。

### 输入与约束锚点：团队配额与审批流程（D12-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D12-inplace-001 |
| 主题焦点 | 对 MQTT/TLS 调试任务记录输入/输出/缓存 token 并核算单任务成本；结合 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /… · 记录 D12-inplace-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D12-inplace-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D12-inplace-001 |
| 主验证命令 | `python3 tools/token_ledger.py summarize --since 2026-12-01` · 记录 D12-inplace-001 |
| 验收指标 | 每次调用有 token 明细 · 记录 D12-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D12-inplace-001 |

### 协议参数与错误码速查：团队配额与审批流程（D12-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D12-inplace-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2261 示例：帧长 109 B、CRC16=0xC845、RSSI -46 dBm、退避 2 s、输入约 1181 token/输出约 461 token（示例单价折算 USD 0.000907） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D12-inplace-001 的版本、链接与复查周期 |

### 核验事实列表（D12-inplace-001）

- **事实 1：** 用 tshark 摘要替代整份 pcap，10k 包 pcap 摘要通常可压到 2–6k token。（D12-inplace-001）
- **事实 2：** 分别统计系统提示/工具 schema/日志证据/模型输出 token，找出占比最大项。（D12-inplace-001）
- **事实 3：** 按输入/输出单价与缓存价计算单任务成本，记录模型版本与日期 2026-12-16。（D12-inplace-001）
- **事实 4：** 对重试/失败调用也计入成本，按成功任务摊薄评估。（D12-inplace-001）
- **事实 5：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D12-inplace-001）
- **事实 6：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D12-inplace-001）
- **事实 7：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D12-inplace-001）
- **事实 8：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D12-inplace-001）
- **事实 9：** 对 MQTT/TLS 调试任务记录输入/输出/缓存 token 并核算单任务成本：本页采用 Wi-Fi STA/AP 配网与断连 作为落地对象，示例值均标注条件（D12-inplace-001）
- **事实 10：** 种子 2245 示例：帧长 93 B、CRC16=0x2D35、RSSI -85 dBm、退避 1 s、输入约 1165 token/输出约 445 token（示例单价折算 USD 0.000883）（D12-inplace-001）

### 适用场景与风险边界（D12-inplace-001）

面向 Wi-Fi STA/AP 配网与断连 的「团队配额与审批流程」（D12-inplace-001）：先列 抓包/日志任务的 Token 计量 的输入/输出与判定阈值，再运行 `python3 tools/token_ledger.py summarize --since 2026-12-01` 对照结果。（记录 S2245-5414/1） 执行顺序采用单变量：先记录基线 `python3 tools/token_ledger.py summarize --since 2026-12-01`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S2245-5414/2）

复核 D12-inplace-001 时逐字确认：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器（S2245-5414）。 将 典型故障现象：拿到 IP 后 DNS 解析失败 列为 D12-inplace-001 的必填证据（编号 S2245-5414）。 复核 D12-inplace-001 时逐字确认：日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1（S2245-5414）。

从风险控制角度，日志样例：I (1567) wifi:state: assoc -> run (0x0)；在 D12-inplace-001 中把它写成失败注入或回归用例（S2245-5414）。 针对 抓包/日志任务的 Token 计量 的落地：只统计成功调用漏掉重试成本；把 D12-inplace-001 的判定结果写入 S2245-5414。 对 D12-inplace-001 的预算口径（S2245-5414）：输入 1181 token、输出 461 token、折算 USD 0.000907；伴随 0xC845/109 B/-46 dBm/2 s 的复算参数。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF ESP32-S3 Wi-Fi 文档 的版本与访问日期（补充：见「团队配额与审批流程」）。（记录 S2245-5414/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S2245-5414/4）

具体到 D12-inplace-001：每次调用有 token 明细。 面向 Wi-Fi STA/AP 配网与断连，用 tshark 摘要替代整份 pcap，10k 包 pcap 摘要通常可压到 2–6k token。（D12-inplace-001）；若偏差超阈值，按 D12-inplace-001 的步骤回退（S2245-5414）。 具体到 D12-inplace-001：按输入/输出单价与缓存价计算单任务成本，记录模型版本与日期 2026-12-16。（D12-inplace-001）。 本页 S2245-5414 复算样例：0xC845（CRC16）、109 B 载荷、-46 dBm、2 s、1181/461 token、USD 0.000907，记录于 D12-inplace-001。

D12-inplace-001 把「团队配额与审批流程」当作可验证工程：对象 Wi-Fi STA/AP 配网与断连，方法 抓包/日志任务的 Token 计量，预算口径 种子 2261 示例：帧长 109 B、CRC16=0xC845、RSSI -46 dBm、退避 2 s、输入约 1181 token/输出约 461 token（示例单价折算 USD 0.000907）。（记录 S2245-5414/5） 本页 D12-inplace-001 的种子算例（S2245-5414）：帧长 109 B、CRC16=0xC845、RSSI -46 dBm、退避 2 s、输入约 1181 token/输出约 461 token（USD 0.000907）。 完成后把本页 D12-inplace-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2245-5414/6）

现场核对项（D12-inplace-001）：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect（补充：见「团队配额与审批流程」）。（D12-inplace-001），同时保留 S2245-5414 的原始输出。 面向 Wi-Fi STA/AP 配网与断连 的交叉验证：2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz（补充：见「团队配额与审批流程」）。（D12-inplace-001），与 S2245-5414 对应的日志/抓包时间窗一并归档（D12-inplace-001）。 对 D12-inplace-001 的验收而言，对 MQTT/TLS 调试任务记录输入/输出/缓存 token 并核算单任务成本：本页采用 Wi-Fi STA/AP 配网与断连 作为落地对象，示例值均标注条件（D12-inplace-001）；核对通过后登记 S2245-5414。

### 核心操作要点（8 条）（D12-inplace-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/token_ledger.py summarize --since 2026-12-01` 的退出码/摘要，再决定是否修改配置或代码。 记录 D12-inplace-001：对象 Wi-Fi STA/AP 配网与断连，方法 抓包/日志任务的 Token 计量，验收命令 `python3 tools/token_ledger.py summarize --since 2026-12-01`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。 本页输入标识 token-metering-mqtt，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 2261 示例：帧长 109 B、CRC16=0xC845、RSSI -46 dBm、退避 2 s、输入约 1181 token/输出约 461 token（示例单价折算 USD 0.000907）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。 核验口径 D12-inplace-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D12-inplace-001：先执行 `python3 tools/token_ledger.py summarize --since 2026-12-01` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D12-inplace-001）：每次调用有 token 明细；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D12-inplace-001）：只统计成功调用漏掉重试成本；次级风险 把 pcap 原文塞入上下文。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D12-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/token_ledger.py summarize --since 2026-12-01` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D12-inplace-001）：下次重跑 `python3 tools/token_ledger.py summarize --since 2026-12-01`，更新来源日期与遗留项清单。

## 可执行示例与模板（D12-inplace-001）

以下命令按 Wi-Fi STA/AP 配网与断连 与 抓包/日志任务的 Token 计量 的路径改写后执行，输出与版本需保存到证据目录（记录 D12-inplace-001）（补充：见「团队配额与审批流程」）。

```bash
python3 tools/token_ledger.py summarize --since 2026-12-01
tshark -r cap.pcap -q -z conv,tcp | wc -l
python3 tools/token_estimate.py evidence.txt
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
# 证据保存与校验：种子 2261 示例：帧长 109 B、CRC16=0xC845、RSSI -46 dBm、退避 2 s、输入约 1181 token/输出约 461 token（示例单价折算 USD 0.000907）
sha256sum evidence_D12-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D12-inplace-001）

```json
{
  "topic": "token-metering-mqtt",
  "domain": "wifi-provision",
  "steps": [
    "记录每次模型调用 token 明细。",
    "聚合到任务/缺陷单维度。"
  ],
  "checks": [
    "每次调用有 token 明细",
    "单任务成本可算",
    "重试计入"
  ],
  "source": "ESP-IDF ESP32-S3 Wi-Fi 文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D12-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「团队配额与审批流程」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「团队配额与审批流程」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「团队配额与审批流程」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「团队配额与审批流程」核对：每次调用有 token 明细 | 是否满足「每次调用有 token 明细」 | 命令 `python3 tools/token_ledger.py summarize… | 通过 / 需复核（D12-inplace-001） |
| 检查维度 5 | 「团队配额与审批流程」核对：单任务成本可算 | 是否满足「单任务成本可算」 | 命令 `python3 tools/token_ledger.py summarize… | 通过 / 需复核（D12-inplace-001） |

## 预算、重试与时间口径（D12-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1181 token / 输出约 461 token | 按示例单价折算 USD 0.000907；种子 2261 示例：帧长 109 B、CRC16=0xC845、RSSI -46 dBm、退避 2 s、输入约 1181 token/输出约 461 token（示例单价折算 USD 0.000907） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -46 dBm，帧长 109 B，CRC16=0xC845 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D12-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 失败样例与纠正（D12-inplace-001）

- **误区 1：** 把「只统计成功调用漏掉重试成本」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D12-inplace-001）。 纠正：把 pcap 原文塞入上下文（记录 D12-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D12-inplace-001）。 纠正：不同模型单价混算（记录 D12-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 把 pcap 原文塞入上下文，必须保留失败输出与 diff（D12-inplace-001）。 纠正：未标注计价日期（记录 D12-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2261 示例：帧长 109 B、CRC16=0xC845、RSSI -46 dBm、退避 2 s、输入约 1181 token/输出约 461 token（示例单价折算 USD 0.000907） 仅作口径说明，上板需仪器与环境记录（D12-inplace-001）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D12-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D12-inplace-001）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D12-inplace-001）。

### 验收核对表（D12-inplace-001）

- [ ] 每次调用有 token 明细（D12-inplace-001）
- [ ] 单任务成本可算（D12-inplace-001）
- [ ] 重试计入（D12-inplace-001）
- [ ] 趋势可追踪（D12-inplace-001）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D12-inplace-001）
- [ ] 日志无 reason 201/202 连续刷屏（D12-inplace-001）
- [ ] 已保存 `python3 tools/token_ledger.py summarize --since 2026-12-01` 的原始输出、退出码与版本/日期（2026-12-16）（D12-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D12-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D12-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D12-inplace-001）

### 关联页面（D12-inplace-001）

- R05 对应新增页：[r05-001-token-metering-mqtt.md](r05-001-token-metering-mqtt.md)
- 同模块关联：[r01-010-cost-retrospective.md](r01-010-cost-retrospective.md)
- 跨模块阅读 D15：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)

### 引用来源与核验（D12-inplace-001）

以下来源用于「团队配额与审批流程」R05 原位补充的口径核对（记录 D12-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-inplace-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-inplace-001）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-inplace-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-inplace-001）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-inplace-001）
