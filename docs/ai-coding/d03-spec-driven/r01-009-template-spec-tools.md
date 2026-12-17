---
title: "规格模板：CLI 工具规格"
description: "规格模板：CLI 工具规格：规格驱动开发主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r01", "规格驱动开发", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Martin Fowler · Specification by Example / 相关实践索引 · https://martinfowler.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Architecture Decision Records 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cucumber · Gherkin Reference · https://cucumber.io/docs/gherkin/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
manual_ref: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps()/set_storage()"
---

# 规格模板：CLI 工具规格

本页围绕「规格模板：CLI 工具规格」给出可直接落地的方法、模板与验收口径，属于「规格驱动开发」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **风险与回滚。** 「规格模板：CLI 工具规格」中容易出现的问题，大多可以追溯到风险与回滚没有被写清、没有被检查或没有被归档。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 把风险与回滚沉淀为模板后，新人不必从零理解「规格模板：CLI 工具规格」，照着字段填写并核对即可上手。 将追踪矩阵集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
2. **PRD 最小字段。** 把PRD 最小字段纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 如果只把PRD 最小字段当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
3. **规格模板。** 对为 CLI 工具定义输入输出与错误码而言，规格模板提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 当为 CLI 工具定义输入输出与错误码涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 在规格驱动开发模块里，规格模板常与任务拆分一起出现，两者需要在同一份任务记录里互相印证。 把需求追踪矩阵的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
4. **Given-When-Then。** 在ADR 模板的产出过程中，Given-When-Then是必须显式记录的字段，而不是事后补一段总结。 把变更控制相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 当需求发生变化时，Given-When-Then也是影响分析的入口：先看变更触及哪些约束与验收项。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
5. **任务拆分。** 谈到任务拆分，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 针对「规格模板：CLI 工具规格」，任务拆分首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
6. **变更控制。** 「规格模板：CLI 工具规格」的实践表明，越早明确变更控制，后续越不容易在无关细节上反复消耗注意力。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 处理「规格模板：CLI 工具规格」时，先把变更控制的合格标准写出来，再讨论用什么工具或模型去完成。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
7. **接口契约。** 面向评审一份缺少边界条件的规格落地接口契约时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 在评审一份缺少边界条件的规格里处理接口契约时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
8. **五阶段流程。** 从风险控制视角看，五阶段流程是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 当团队同时处理规格版本控制与规格模板时，五阶段流程帮助大家使用一致的术语、格式和验收口径。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。

## 原理与操作框架

### 适用边界与前置条件
谈到风险与回滚，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。团队推广「规格模板：CLI 工具规格」时宜从一个小而完整的闭环开始：选一个真实任务，按多代理按规格分工实现模块的步骤走完计划、执行、验证与复盘，再用结果调整模板。不要把「规格模板：CLI 工具规格」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

### 执行步骤
1. 界定范围：说明「规格模板：CLI 工具规格」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 多代理按规格分工实现模块 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新验收标准表，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 风险与回滚 | 风险与回滚的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| PRD 最小字段 | PRD 最小字段的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 规格模板 | 规格模板的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Given-When-Then | Given-When-Then的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「规格模板：CLI 工具规格」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 规格：规格模板：CLI 工具规格

## 需求
- R1：
- R2：

## 接口契约
- 输入/输出/错误码/超时：

## 验收标准（Given-When-Then）
- Given 初始状态，When 执行动作，Then 可观测结果。

## 任务与测试映射
| 需求 | 任务 | 测试 | 证据 |
| --- | --- | --- | --- |
| R1 | T1 | case_1 | 日志/报告 |
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为验收标准表的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 每条验收标准是否可执行
- [ ] 规格版本是否与提交关联
- [ ] 变更是否更新追踪矩阵
- [ ] ADR 是否记录替代方案与后果
- [ ] 测试是否映射到需求编号
- [ ] 接口契约是否覆盖错误码与超时
- [ ] 对「规格模板：CLI 工具规格」的每个结论标注来源、核验日期与适用版本
- [ ] 确认验收标准表已归档，且多代理按规格分工实现模块中的关键步骤可复现

## 常见误区与纠正

1. **误区：验收标准不可执行。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：需求变更没有影响分析。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：任务拆分粒度与验收脱节。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：把设计文档当成一次性任务。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：没有记录被否决的替代方案。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：ADR 深化：替代方案比较与后果记录](./r01-deepen-009-topic.md)
- 同模块关联：[规格模板：Web 服务接口规格](./r01-010-template-spec-api.md)
- 同模块关联：[规格驱动开发与测试驱动开发的结合](./r01-014-testing-spec-driver.md)
- 跨模块阅读：[编辑器与 CLI 代理实战总览](../d04-editor-cli-agents/r01-001-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 补充说明

团队推广「规格模板：CLI 工具规格」时宜从一个小而完整的闭环开始：选一个真实任务，按团队为固件升级功能编写 PRD的步骤走完计划、执行、验证与复盘，再用结果调整模板。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Martin Fowler · Specification by Example / 相关实践索引：<https://martinfowler.com/>（2026-12-16 访问；核验日期：2026-12-16）
- Architecture Decision Records 官方索引：<https://adr.github.io/>（2026-12-16 访问；核验日期：2026-12-16）
- Cucumber · Gherkin Reference：<https://cucumber.io/docs/gherkin/>（2026-12 当前文档；核验日期：2026-12-16）
- OpenAPI Specification：<https://spec.openapis.org/oas/latest.html>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（规格驱动开发 · D03-inplace-003）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「规格模板：CLI 工具规格」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「为 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /…」追加 10 条可核验事实、8 条新要点、接口契约 模板、反例与检查清单，并与 [R05 对应页](r05-003-wifi-provision-contract.md) 双向互链。

「规格模板：CLI 工具规格」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-inplace-003）。 本页按 接口契约 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…」，核验日期 2026-12-16；算例口径 种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964）。

### 事实速查与参数表：规格模板：CLI 工具规格（D03-inplace-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D03-inplace-003 |
| 主题焦点 | 为 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D03-inplace-003 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D03-inplace-003 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D03-inplace-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D03-inplace-003 |
| 验收指标 | 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON… · 记录 D03-inplace-003 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D03-inplace-003 |

### 参数、时序与日志速查：规格模板：CLI 工具规格（D03-inplace-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D03-inplace-003） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-inplace-003 的版本、链接与复查周期 |

### 事实与参数记录（D03-inplace-003）

- **事实 1：** 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-inplace-003）
- **事实 2：** 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-inplace-003）
- **事实 3：** 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-inplace-003）
- **事实 4：** 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-inplace-003）
- **事实 5：** 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-inplace-003）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-inplace-003）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-inplace-003）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D03-inplace-003）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D03-inplace-003）
- **事实 10：** 种子 3331 示例：帧长 99 B、CRC16=0x6A13、RSSI -71 dBm、退避 2 s、输入约 851 token/输出约 571 token（示例单价折算 USD 0.00094）（D03-inplace-003）

### 对象拆解与边界（D03-inplace-003）

D03-inplace-003 把「规格模板：CLI 工具规格」当作可验证工程：对象 Wi-Fi STA/AP 配网与断连，方法 接口契约，预算口径 种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964）。（记录 S3331-5913/1） 如果 ESP-IDF ESP32-S3 Wi-Fi 文档 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S3331-5913/2）

在 D03-inplace-003 的证据表中补一行：典型故障现象：sta 反复 disconnect reason=201/202（编号 S3331-5913）。 把以下内容写入 D03-inplace-003 的复现记录：典型故障现象：隐藏 SSID/中文 SSID 配网失败（S3331-5913）。 在 D03-inplace-003 的核查（编号 S3331-5913）中，日志样例：I (1567) wifi:state: assoc -> run (0x0)。

把上述事实落到 Wi-Fi STA/AP 配网与断连 场景：日志样例：W (3200) wifi:reason 204 handshake timeout，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D03-inplace-003 / S3331-5913）（补充：见「规格模板：CLI 工具规格」）。 面向 Wi-Fi STA/AP 配网与断连，规格与测试/接口契约不一致；若偏差超阈值，按 D03-inplace-003 的步骤回退（S3331-5913）。 本页 D03-inplace-003 的种子算例（S3331-5913）：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（USD 0.000964）。

风险前置检查：接口契约 缺少可测字段或版本引用；同时避免 规格与测试/接口契约不一致。两项都要写成失败注入或回归用例（补充：见「规格模板：CLI 工具规格」）。（记录 S3331-5913/3） 本页算例/预算口径：种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3331-5913/4）

对 D03-inplace-003 而言，密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），这是后续判定与回归的依据（S3331-5913）。 另一条可核验信息：错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理；它决定 Wi-Fi STA/AP 配网与断连 的排错顺序与回退点（D03-inplace-003 / S3331-5913）。 本页证据要求写明：寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位），并据此记录 S3331-5913。 编号 S3331-5913（D03-inplace-003）的算例条件：CRC16=0x0523，帧长 115 B，信号 -87 dBm，重试退避 4 s，预算 867+587 token（USD 0.000964）。

本页 D03-inplace-003 的讨论边界限定在 Wi-Fi STA/AP 配网与断连：不做无关 refactor，只围绕 接口契约 收集可验证证据，种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964）。（记录 S3331-5913/5） 对 D03-inplace-003 的预算口径（S3331-5913）：输入 867 token、输出 587 token、折算 USD 0.000964；伴随 0x0523/115 B/-87 dBm/4 s 的复算参数。 本页 D03-inplace-003 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3331-5913/6）

将 填写接口契约字段并标注来源 列为 D03-inplace-003 的必填证据（编号 S3331-5913）。 执行 接口契约 时注意：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-inplace-003）；最终由 D03-inplace-003 的清单核验（S3331-5913）。 具体到 D03-inplace-003：契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-inplace-003）。

### 交付要点（8 条）（D03-inplace-003）

1. **范围与完成定义。** 「规格模板：CLI 工具规格」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法 接口契约，禁止把示例值当实测，任何范围外优化另立任务。 记录 D03-inplace-003：对象 Wi-Fi STA/AP 配网与断连，方法 接口契约，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。 本页输入标识 wifi-provision-contract，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964） 仅用于说明计算口径。 核验口径 D03-inplace-003：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py set-target esp32s3 && idf.py menuconfig` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D03-inplace-003：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON… 与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D03-inplace-003）：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D03-inplace-003）：接口契约 缺少可测字段或版本引用；次级风险 规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D03-inplace-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D03-inplace-003）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D03-inplace-003）

以下命令按 Wi-Fi STA/AP 配网与断连 与 接口契约 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-inplace-003）（补充：见「规格模板：CLI 工具规格」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964）
sha256sum evidence_D03-inplace-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 接口契约 字段模板（D03-inplace-003）

```yaml
- field: "接口/协议名称与版本"
- field: "端点/主题/资源/寄存器地址"
- field: "字段/参数/单位/范围"
- field: "错误码与重试语义"
- field: "超时/重连/QoS/幂等"
- field: "示例请求与响应"
  source: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因…"
  acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
  status: draft
```

## 记录与判定表（D03-inplace-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「规格模板：CLI 工具规格」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「规格模板：CLI 工具规格」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「规格模板：CLI 工具规格」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「规格模板：CLI 工具规格」核对：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS… | 是否满足「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-inplace-003） |
| 检查维度 5 | 「规格模板：CLI 工具规格」核对：错误语义必须列全：CONNACK 0x04/0x05、ATT… | 是否满足「错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-inplace-003） |

## token/重试预算表（D03-inplace-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 867 token / 输出约 587 token | 按示例单价折算 USD 0.000964；种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -87 dBm，帧长 115 B，CRC16=0x0523 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-inplace-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反例与修正（D03-inplace-003）

- **误区 1：** 把「接口契约 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-inplace-003）。 纠正：规格与测试/接口契约不一致（记录 D03-inplace-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D03-inplace-003）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D03-inplace-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-inplace-003）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D03-inplace-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3347 示例：帧长 115 B、CRC16=0x0523、RSSI -87 dBm、退避 4 s、输入约 867 token/输出约 587 token（示例单价折算 USD 0.000964） 仅作口径说明，上板需仪器与环境记录（D03-inplace-003）。 纠正：接口契约 缺少可测字段或版本引用（记录 D03-inplace-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-inplace-003）。 纠正：规格与测试/接口契约不一致（记录 D03-inplace-003）。

### 交付前自查（D03-inplace-003）

- [ ] 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-inplace-003）
- [ ] 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-inplace-003）
- [ ] 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-inplace-003）
- [ ] 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-inplace-003）
- [ ] 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-inplace-003）
- [ ] 字段带型号/版本/来源章节（D03-inplace-003）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D03-inplace-003）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D03-inplace-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-inplace-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-inplace-003）

### 参考与互链（D03-inplace-003）

- R05 对应新增页：[r05-003-wifi-provision-contract.md](r05-003-wifi-provision-contract.md)
- 同模块关联：[r01-008-template-spec-firmware.md](r01-008-template-spec-firmware.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

### 引用来源与核验（D03-inplace-003）

以下来源用于「规格模板：CLI 工具规格」R05 原位补充的口径核对（记录 D03-inplace-003），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
