---
title: "规格模板：嵌入式外设驱动规格"
description: "规格模板：嵌入式外设驱动规格：规格驱动开发主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

# 规格模板：嵌入式外设驱动规格

「规格模板：嵌入式外设驱动规格」要解决的问题不是多知道几个技巧，而是把Spec→Plan→Tasks→Implement→Verify 流程、PRD/ADR/接口契约、验收标准与追踪矩阵变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **PRD 最小字段。** 在规格驱动开发模块里，PRD 最小字段常与规格模板一起出现，两者需要在同一份任务记录里互相印证。 把交付证据的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 在评审一份缺少边界条件的规格的复核环节，PRD 最小字段通常对应一条可勾选的检查项和一个明确的证据存放位置。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
2. **交付证据。** 对初学者来说，交付证据是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把PRD 最小字段相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 谈到交付证据，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 当团队为固件升级功能编写 PRD涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
3. **接口契约。** 面向多代理按规格分工实现模块落地接口契约时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 围绕「规格模板：嵌入式外设驱动规格」展开工作时，接口契约应与规格驱动开发的整体流程对齐，而不是临时加一道口头提醒。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
4. **实现偏差。** 处理「规格模板：嵌入式外设驱动规格」时，先把实现偏差的合格标准写出来，再讨论用什么工具或模型去完成。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 当需求发生变化时，实现偏差也是影响分析的入口：先看变更触及哪些约束与验收项。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
5. **规格版本控制。** 当团队同时处理ADR 决策记录与Given-When-Then时，规格版本控制帮助大家使用一致的术语、格式和验收口径。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 在ADR 模板的产出过程中，规格版本控制是必须显式记录的字段，而不是事后补一段总结。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
6. **风险与回滚。** 把风险与回滚纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 将任务清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 「规格模板：嵌入式外设驱动规格」中容易出现的问题，大多可以追溯到风险与回滚没有被写清、没有被检查或没有被归档。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
7. **规格漂移。** 针对「规格模板：嵌入式外设驱动规格」，规格漂移首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 如果只把规格漂移当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
8. **需求追踪矩阵。** 「规格模板：嵌入式外设驱动规格」的实践表明，越早明确需求追踪矩阵，后续越不容易在无关细节上反复消耗注意力。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 对团队为固件升级功能编写 PRD而言，需求追踪矩阵提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。

## 原理与操作框架

### 适用边界与前置条件
把PRD 最小字段纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。不要把「规格模板：嵌入式外设驱动规格」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。不要把「规格模板：嵌入式外设驱动规格」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

### 执行步骤
1. 界定范围：说明「规格模板：嵌入式外设驱动规格」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 需求变更后重新评估任务拆分 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新ADR 模板，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| PRD 最小字段 | PRD 最小字段的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 交付证据 | 交付证据的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 接口契约 | 接口契约的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 实现偏差 | 实现偏差的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「规格模板：嵌入式外设驱动规格」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# ADR-001：规格模板：嵌入式外设驱动规格

- 状态：提议 / 已接受 / 已废弃
- 背景：
- 决策：
- 替代方案：
- 后果：
- 核验日期：2026-12-16
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为ADR 模板的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 每条需求是否有唯一编号
- [ ] 实现偏差是否登记
- [ ] 测试是否映射到需求编号
- [ ] 规格版本是否与提交关联
- [ ] ADR 是否记录替代方案与后果
- [ ] 接口契约是否覆盖错误码与超时
- [ ] 对「规格模板：嵌入式外设驱动规格」的每个结论标注来源、核验日期与适用版本
- [ ] 确认ADR 模板已归档，且需求变更后重新评估任务拆分中的关键步骤可复现

## 常见误区与纠正

1. **误区：规格与实现分叉后不回写。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：没有记录被否决的替代方案。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把设计文档当成一次性任务。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：验收标准不可执行。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：需求变更没有影响分析。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：接口契约深化：版本兼容与废弃策略](./r01-deepen-007-interface-contract-version-api.md)
- 同模块关联：[规格模板：固件功能需求规格](./r01-008-template-spec-firmware.md)
- 同模块关联：[需求追踪矩阵：从需求到测试到提交](./r01-012-testing.md)
- 跨模块阅读：[编辑器与 CLI 代理实战总览](../d04-editor-cli-agents/r01-001-overview.md)
- 专栏入口：[agent 开发工作流](../workflow.mdx)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Martin Fowler · Specification by Example / 相关实践索引：<https://martinfowler.com/>（2026-12-16 访问；核验日期：2026-12-16）
- Architecture Decision Records 官方索引：<https://adr.github.io/>（2026-12-16 访问；核验日期：2026-12-16）
- Cucumber · Gherkin Reference：<https://cucumber.io/docs/gherkin/>（2026-12 当前文档；核验日期：2026-12-16）
- OpenAPI Specification：<https://spec.openapis.org/oas/latest.html>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（规格驱动开发 · D03-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「规格模板：嵌入式外设驱动规格」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「为 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /…」追加 10 条可核验事实、8 条新要点、产品需求文档 PRD 模板、反例与检查清单，并与 [R05 对应页](r05-001-wifi-provision-prd.md) 双向互链。

「规格模板：嵌入式外设驱动规格」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-inplace-001）。 本页按 产品需求文档 PRD 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用（补充：见「规格模板：嵌入式外设驱动规格」）。」，核验日期 2026-12-16；算例口径 种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673）。

### 事实与参数锚点：规格模板：嵌入式外设驱动规格（D03-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D03-inplace-001 |
| 主题焦点 | 为 Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D03-inplace-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D03-inplace-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D03-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D03-inplace-001 |
| 验收指标 | PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。 · 记录 D03-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D03-inplace-001 |

### 协议参数与错误码速查：规格模板：嵌入式外设驱动规格（D03-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D03-inplace-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-inplace-001 的版本、链接与复查周期 |

### 核验事实列表（D03-inplace-001）

- **事实 1：** PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-inplace-001）
- **事实 2：** 非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）。（D03-inplace-001）
- **事实 3：** PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-inplace-001）
- **事实 4：** 硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4）。（D03-inplace-001）
- **事实 5：** 不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-inplace-001）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D03-inplace-001）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-inplace-001）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D03-inplace-001）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D03-inplace-001）
- **事实 10：** 种子 3137 示例：帧长 25 B、CRC16=0x31F1、RSSI -42 dBm、退避 4 s、输入约 657 token/输出约 377 token（示例单价折算 USD 0.00065）（D03-inplace-001）

### 工程边界与上下文（D03-inplace-001）

D03-inplace-001 把「规格模板：嵌入式外设驱动规格」当作可验证工程：对象 Wi-Fi STA/AP 配网与断连，方法 产品需求文档 PRD，预算口径 种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673）。（记录 S3137-7178/1） 操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档 的版本与章节，再对照本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异。（记录 S3137-7178/2）

围绕 D03-inplace-001，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D03-inplace-001）；该条对应记录编号 S3137-7178。 现场核对项（D03-inplace-001）：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置（补充：见「规格模板：嵌入式外设驱动规格」）。（D03-inplace-001），同时保留 S3137-7178 的原始输出。 现场记录要点：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；填写时附上 D03-inplace-001 与编号 S3137-7178。

在 Wi-Fi STA/AP 配网与断连 任务里，ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps()/set_storage()，随后用 D03-inplace-001/S3137-7178 的记录对照预期。 面向 Wi-Fi STA/AP 配网与断连 的交叉验证：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器，与 S3137-7178 对应的日志/抓包时间窗一并归档（D03-inplace-001）。 本页 D03-inplace-001 的种子算例（S3137-7178）：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（USD 0.000673）。

操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档 的版本与章节，再对照本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异（补充：见「规格模板：嵌入式外设驱动规格」）。（记录 S3137-7178/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D03-inplace-001 记录不得只留结论。（记录 S3137-7178/4）

把以下内容写入 D03-inplace-001 的复现记录：典型故障现象：拿到 IP 后 DNS 解析失败（S3137-7178）。 执行 产品需求文档 PRD 时注意：日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1；最终由 D03-inplace-001 的清单核验（S3137-7178）。 将 日志样例：W (3200) wifi:reason 204 handshake timeout 列为 D03-inplace-001 的必填证据（编号 S3137-7178）。 本页 S3137-7178 复算样例：0xCD01（CRC16）、41 B 载荷、-58 dBm、8 s、673/393 token、USD 0.000673，记录于 D03-inplace-001。

围绕「规格模板：嵌入式外设驱动规格」（记录 D03-inplace-001），工程对象是 Wi-Fi STA/AP 配网与断连，本轮用 产品需求文档 PRD 把现象、证据与验收拆成可复跑步骤，种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673）。（记录 S3137-7178/5） 本页 S3137-7178 复算样例：0xCD01（CRC16）、41 B 载荷、-58 dBm、8 s、673/393 token、USD 0.000673，记录于 D03-inplace-001。 本页算例/预算口径：种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3137-7178/6）

检查 D03-inplace-001 时不要漏掉：规格与测试/接口契约不一致；把它对应到编号 S3137-7178 的命令输出。 执行 产品需求文档 PRD 时注意：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；最终由 D03-inplace-001 的清单核验（S3137-7178）。 工作底稿里应保留这一条：非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）（D03-inplace-001 / S3137-7178）。

### 方法要点（8 条）（D03-inplace-001）

1. **范围与完成定义。** 「规格模板：嵌入式外设驱动规格」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法 产品需求文档 PRD，禁止把示例值当实测，任何范围外优化另立任务。 记录 D03-inplace-001：对象 Wi-Fi STA/AP 配网与断连，方法 产品需求文档 PRD，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 wifi-provision-prd，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。 核验口径 D03-inplace-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D03-inplace-001：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D03-inplace-001）：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D03-inplace-001）：PRD 缺少可测字段或版本引用；次级风险 规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673） 记录。 边界记录（D03-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D03-inplace-001）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D03-inplace-001）

以下命令按 Wi-Fi STA/AP 配网与断连 与 产品需求文档 PRD 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-inplace-001）（补充：见「规格模板：嵌入式外设驱动规格」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673）
sha256sum evidence_D03-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 产品需求文档 PRD 字段模板（D03-inplace-001）

```yaml
- field: "背景与问题陈述"
- field: "目标用户/使用场景"
- field: "功能需求（编号 FR-01…）"
- field: "非功能需求（吞吐/延迟/功耗/安全）"
- field: "硬件/协议约束与型号"
- field: "验收指标与不在范围"
  source: "ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因…"
  acceptance: "10 次上电自动重连 ≥9 次成功且 <15 s"
  status: draft
```

## 记录与判定表（D03-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「规格模板：嵌入式外设驱动规格」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「规格模板：嵌入式外设驱动规格」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「规格模板：嵌入式外设驱动规格」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「规格模板：嵌入式外设驱动规格」核对：PRD 每条需求有唯一编号（FR-01），可被后续接口契约… | 是否满足「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-inplace-001） |
| 检查维度 5 | 「规格模板：嵌入式外设驱动规格」核对：非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s… | 是否满足「非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D03-inplace-001） |

## 预算、重试与时间口径（D03-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 673 token / 输出约 393 token | 按示例单价折算 USD 0.000673；种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -58 dBm，帧长 41 B，CRC16=0xCD01 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 典型失败与修正（D03-inplace-001）

- **误区 1：** 把「PRD 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-inplace-001）。 纠正：规格与测试/接口契约不一致（记录 D03-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D03-inplace-001）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D03-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-inplace-001）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D03-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3153 示例：帧长 41 B、CRC16=0xCD01、RSSI -58 dBm、退避 8 s、输入约 673 token/输出约 393 token（示例单价折算 USD 0.000673） 仅作口径说明，上板需仪器与环境记录（D03-inplace-001）。 纠正：PRD 缺少可测字段或版本引用（记录 D03-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-inplace-001）。 纠正：规格与测试/接口契约不一致（记录 D03-inplace-001）。

### 验收核对表（D03-inplace-001）

- [ ] PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-inplace-001）
- [ ] 非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）。（D03-inplace-001）
- [ ] PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-inplace-001）
- [ ] 硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4）。（D03-inplace-001）
- [ ] 不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-inplace-001）
- [ ] 字段带型号/版本/来源章节（D03-inplace-001）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D03-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D03-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-inplace-001）

### 相关条目（D03-inplace-001）

- R05 对应新增页：[r05-001-wifi-provision-prd.md](r05-001-wifi-provision-prd.md)
- 同模块关联：[r01-009-template-spec-tools.md](r01-009-template-spec-tools.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

### 来源与口径核对（D03-inplace-001）

以下来源用于「规格模板：嵌入式外设驱动规格」R05 原位补充的口径核对（记录 D03-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）
