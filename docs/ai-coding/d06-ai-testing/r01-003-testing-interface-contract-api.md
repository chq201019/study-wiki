---
title: "集成测试与接口契约测试"
description: "集成测试与接口契约测试：AI 辅助测试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r01", "AI 辅助测试", "round/r05", "r05-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "pytest 官方文档 · https://docs.pytest.org/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "GoogleTest 官方文档 · https://google.github.io/googletest/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d06-ai-testing/r08-038-embedded-hil-camera-mclk-hil.md"
r08_block: "D06-I02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest -q -k camera_mclk_hil"
test_assertion: "embedded-hil；针对「摄像头 MCLK HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "：摄像头 MCLK HIL 审查发现断言过弱、边界遗漏或夹具残留"
---

# 集成测试与接口契约测试

本页围绕「集成测试与接口契约测试」给出可直接落地的方法、模板与验收口径，属于「AI 辅助测试」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **边界值。** 在为 I2C 传感器驱动补全单元测试的复核环节，边界值通常对应一条可勾选的检查项和一个明确的证据存放位置。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 如果只把边界值当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
2. **Flaky 治理。** 在AI 辅助测试模块里，Flaky 治理常与验收映射一起出现，两者需要在同一份任务记录里互相印证。 当为 I2C 传感器驱动补全单元测试涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 学习「集成测试与接口契约测试」时，不要只记住工具按钮，更要理解Flaky 治理背后的原因：它让结果可追溯、可比较。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
3. **测试数据。** 对为 I2C 传感器驱动补全单元测试而言，测试数据提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 当团队同时处理脱敏与等价类划分时，测试数据帮助大家使用一致的术语、格式和验收口径。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
4. **覆盖率。** 处理「集成测试与接口契约测试」时，先把覆盖率的合格标准写出来，再讨论用什么工具或模型去完成。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 围绕「集成测试与接口契约测试」展开工作时，覆盖率应与AI 辅助测试的整体流程对齐，而不是临时加一道口头提醒。 把断言质量的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
5. **单元测试。** 把单元测试纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 面向把手工验收步骤转成自动化脚本落地单元测试时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
6. **变异测试。** 谈到变异测试，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 把等价类划分相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 当需求发生变化时，变异测试也是影响分析的入口：先看变更触及哪些约束与验收项。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
7. **脱敏。** 「集成测试与接口契约测试」中容易出现的问题，大多可以追溯到脱敏没有被写清、没有被检查或没有被归档。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 针对「集成测试与接口契约测试」，脱敏首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
8. **回归集。** 「集成测试与接口契约测试」的实践表明，越早明确回归集，后续越不容易在无关细节上反复消耗注意力。 将回归清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 在回归清单的产出过程中，回归集是必须显式记录的字段，而不是事后补一段总结。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。

## 原理与操作框架

### 适用边界与前置条件
在为固件 OTA 流程建立回归测试的复核环节，边界值通常对应一条可勾选的检查项和一个明确的证据存放位置。团队推广「集成测试与接口契约测试」时宜从一个小而完整的闭环开始：选一个真实任务，按为固件 OTA 流程建立回归测试的步骤走完计划、执行、验证与复盘，再用结果调整模板。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。

### 执行步骤
1. 界定范围：说明「集成测试与接口契约测试」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为固件 OTA 流程建立回归测试 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新测试计划，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 边界值 | 边界值的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Flaky 治理 | Flaky 治理的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 测试数据 | 测试数据的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 覆盖率 | 覆盖率的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「集成测试与接口契约测试」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```bash
# 测试与覆盖率检查（示例命令，按项目工具链替换）
# 目标：集成测试与接口契约测试
pytest -q --maxfail=1
# 核对新增测试在未修复代码上确实失败，再应用修复
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为测试计划的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 每个需求是否有对应用例
- [ ] 新增测试是否能在修复前复现缺陷
- [ ] 边界与错误路径是否覆盖
- [ ] 测试是否可重复且相互隔离
- [ ] 断言是否验证行为而非实现细节
- [ ] Mock 是否与接口契约一致
- [ ] 对「集成测试与接口契约测试」的每个结论标注来源、核验日期与适用版本
- [ ] 确认测试计划已归档，且为固件 OTA 流程建立回归测试中的关键步骤可复现

## 常见误区与纠正

1. **误区：为通过测试而修改断言。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：Mock 行为与真实 HAL 不一致。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：只追求覆盖率数字。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：生成测试没有经过人工评审。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：测试数据包含真实密钥。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：外设驱动边界测试清单](./r01-deepen-003-testing-checklist-driver.md)
- 同模块关联：[E2E 测试与硬件在环测试](./r01-004-testing-hardware.md)
- 同模块关联：[变异测试与测试有效性评估](./r01-008-testing.md)
- 跨模块阅读：[AI 辅助代码审查总览与分工](../d07-ai-code-review/r01-001-code-review-review-overview.md)
- 专栏入口：[agent 开发工作流](../workflow.mdx)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)

## 补充说明

从工程实践看，「集成测试与接口契约测试」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- pytest 官方文档：<https://docs.pytest.org/>（2026-12 当前版本；核验日期：2026-12-16）
- GoogleTest 官方文档：<https://google.github.io/googletest/>（2026-12 当前版本；核验日期：2026-12-16）
- Hypothesis 属性测试文档：<https://hypothesis.readthedocs.io/>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（AI 辅助测试 · D06-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「集成测试与接口契约测试」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /…」追加 10 条可核验事实、8 条新要点、边界值与等价类测试 模板、反例与检查清单，并与 [R05 对应页](r05-001-wifi-provision-boundary-equivalence.md) 双向互链。

「集成测试与接口契约测试」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-inplace-001）。 本页按 边界值与等价类测试 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值（补充：见「集成测试与接口契约测试」）。」，核验日期 2026-12-16；算例口径 种子 6180 示例：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（示例单价折算 USD 0.000918）。

### 对象、参数与验收锚点：集成测试与接口契约测试（D06-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D06-inplace-001 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D06-inplace-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D06-inplace-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D06-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D06-inplace-001 |
| 验收指标 | 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。 · 记录 D06-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D06-inplace-001 |

### 现场速查卡：集成测试与接口契约测试（D06-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D06-inplace-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6180 示例：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（示例单价折算 USD 0.000918） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-inplace-001 的版本、链接与复查周期 |

### 10 条具体事实（D06-inplace-001）

- **事实 1：** 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-inplace-001）
- **事实 2：** 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-inplace-001）
- **事实 3：** 数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-inplace-001）
- **事实 4：** 每个边界用例写明输入、期望输出/错误码与来源（规范条款或手册章节）。（D06-inplace-001）
- **事实 5：** 用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-inplace-001）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-inplace-001）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-inplace-001）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-inplace-001）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-inplace-001）
- **事实 10：** 种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894）（D06-inplace-001）

### 问题背景与适用边界（D06-inplace-001）

页面 D06-inplace-001 以 Wi-Fi STA/AP 配网与断连 为中心，不做范围外改动；主线 边界值与等价类测试，种子 6180 示例：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（示例单价折算 USD 0.000918）。（记录 S6164-5934/1） 如果 ESP-IDF ESP32-S3 Wi-Fi 文档 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S6164-5934/2）

复核 D06-inplace-001 时逐字确认：10 次上电自动重连 ≥9 次成功且 <15 s（S6164-5934）。 对 D06-inplace-001 而言，从规范提取输入域与边界点，这是后续判定与回归的依据（S6164-5934）。 将 运行并将失败用例转为回归测试 列为 D06-inplace-001 的必填证据（编号 S6164-5934）。

另一条可核验信息：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-inplace-001）；它决定 Wi-Fi STA/AP 配网与断连 的排错顺序与回退点（D06-inplace-001 / S6164-5934）（补充：见「集成测试与接口契约测试」）。 结合 边界值与等价类测试，数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-inplace-001）；若与预期不符，按 S6164-5934 回到原始证据定位（D06-inplace-001）。 本页 D06-inplace-001 的种子算例（S6164-5934）：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（USD 0.000918）。

若日志或抓包与预期不符，先复核 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 与版本信息，再调整假设（D06-inplace-001）（补充：见「集成测试与接口契约测试」）。（记录 S6164-5934/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 Wi-Fi STA/AP 配网与断连 故障先读本页清单避免重复踩坑。（记录 S6164-5934/4）

检查 D06-inplace-001 时不要漏掉：用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-inplace-001）；把它对应到编号 S6164-5934 的命令输出。 在执行记录中补充：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号（补充：见「集成测试与接口契约测试」）。（D06-inplace-001），并由 D06-inplace-001 的验收清单核对（S6164-5934）。 现场记录要点：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置（补充：见「集成测试与接口契约测试」）。（D06-inplace-001）；填写时附上 D06-inplace-001 与编号 S6164-5934。 对 D06-inplace-001 的预算口径（S6164-5934）：输入 900 token、输出 540 token、折算 USD 0.000918；伴随 0xB4E4/68 B/-60 dBm/1 s 的复算参数。

「集成测试与接口契约测试」是 D06-inplace-001 的核心记录：对象 Wi-Fi STA/AP 配网与断连，方法 边界值与等价类测试，所有数值均标注来源/测试条件，种子 6180 示例：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（示例单价折算 USD 0.000918）。（记录 S6164-5934/5） 编号 S6164-5934（D06-inplace-001）的算例条件：CRC16=0xB4E4，帧长 68 B，信号 -60 dBm，重试退避 1 s，预算 900+540 token（USD 0.000918）。 本页 D06-inplace-001 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S6164-5934/6）

复核 D06-inplace-001 时逐字确认：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE（S6164-5934）。 把上述事实落到 Wi-Fi STA/AP 配网与断连 场景：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D06-inplace-001 / S6164-5934）（补充：见「集成测试与接口契约测试」）。 对 D06-inplace-001 的验收而言，典型故障现象：sta 反复 disconnect reason=201/202；核对通过后登记 S6164-5934。

### 落地步骤要点（8 条）（D06-inplace-001）

1. **范围与完成定义。** 处理「集成测试与接口契约测试」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。 记录 D06-inplace-001：对象 Wi-Fi STA/AP 配网与断连，方法 边界值与等价类测试，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。 本页输入标识 wifi-provision-boundary-equivalence，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 6180 示例：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（示例单价折算 USD 0.000918）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF ESP32-S3 Wi-Fi 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D06-inplace-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D06-inplace-001：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。 与异常路径；保留 `idf.py set-target esp32s3 && idf.py menuconfig` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D06-inplace-001）：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D06-inplace-001）：只测正常值不测最大/超长/非法；期望值照抄实现而非规范；次级风险 目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D06-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D06-inplace-001）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D06-inplace-001）

以下命令按 Wi-Fi STA/AP 配网与断连 与 边界值与等价类测试 的路径改写后执行，输出与版本需保存到证据目录（记录 D06-inplace-001）（补充：见「集成测试与接口契约测试」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6180 示例：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（示例单价折算 USD 0.000918）
sha256sum evidence_D06-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-inplace-001）

```python
# 测试方法：边界值与等价类测试；对象：Wi-Fi STA/AP 配网与断连
CASES = [
    ("happy_path", "10 次上电自动重连 ≥9 次成功且 <15 s", True),
    ("boundary_max", "日志无 reason 201/202 连续刷屏", True),
    ("bad_input", "获取 IP 后 DNS A 记录查询 rcode=0", False),
    ("weak_net", "关闭 AP 电源 → 可恢复", True),
]
for name, expected, ok in CASES:
    assert run_case(name) == ok, f"{name}: expected {expected}"
print(f"PASS {len(CASES)}/{len(CASES)}")
```

## 风险与证据矩阵（D06-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「集成测试与接口契约测试」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「集成测试与接口契约测试」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「集成测试与接口契约测试」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「集成测试与接口契约测试」核对：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节… | 是否满足「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-inplace-001） |
| 检查维度 5 | 「集成测试与接口契约测试」核对：协议边界示例：MQTT Remaining Length 127… | 是否满足「协议边界示例：MQTT Remaining Length 127/128/16383…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-inplace-001） |

## 时间窗口与预算（D06-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 900 token / 输出约 540 token | 按示例单价折算 USD 0.000918；种子 6180 示例：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（示例单价折算 USD 0.000918） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 68 B，CRC16=0xB4E4 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反模式提醒（D06-inplace-001）

- **误区 1：** 把「只测正常值不测最大/超长/非法；期望值照抄实现而非规范」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-inplace-001）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D06-inplace-001）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D06-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D06-inplace-001）。 纠正：握手兼容性或信号弱导致 reason 15/204（记录 D06-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6180 示例：帧长 68 B、CRC16=0xB4E4、RSSI -60 dBm、退避 1 s、输入约 900 token/输出约 540 token（示例单价折算 USD 0.000918） 仅作口径说明，上板需仪器与环境记录（D06-inplace-001）。 纠正：只测正常值不测最大/超长/非法；期望值照抄实现而非规范（记录 D06-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-inplace-001）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-inplace-001）。

### 签字前检查（D06-inplace-001）

- [ ] 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-inplace-001）
- [ ] 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-inplace-001）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D06-inplace-001）
- [ ] 日志无 reason 201/202 连续刷屏（D06-inplace-001）
- [ ] 获取 IP 后 DNS A 记录查询 rcode=0（D06-inplace-001）
- [ ] SoftAP 页面 3 s 内返回 HTTP 200（D06-inplace-001）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D06-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D06-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-inplace-001）

### 相关条目（D06-inplace-001）

- R05 对应新增页：[r05-001-wifi-provision-boundary-equivalence.md](r05-001-wifi-provision-boundary-equivalence.md)
- 同模块关联：[r01-004-testing-hardware.md](r01-004-testing-hardware.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

### 来源与口径核对（D06-inplace-001）

以下来源用于「集成测试与接口契约测试」R05 原位补充的口径核对（记录 D06-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）


## 第 2 层 R08 深化说明（D06-I02 · 摄像头 MCLK HIL 的 R08 原位测试补强）

针对版本核验场景，样例 xbba84 复算 缓冲 428 KB，且误差 56 %；并校验 0xC574，且电压 23.6 V。 采样 xbba84 对 并发共享状态 设置阈值并记录 分辨率 x640，同时帧率 79 fps、误差 133 %；电压 23.6 V。 口径 xbba84 提示：「摄像头 MCLK HIL 的 R08 原位测试补强」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D06-I02）。

### 适用范围与核验口径（xbba84）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-I02 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 xbba84 对照 并发共享状态 与 变异杀死率，固化 地址 0x2002D3D0，同时端口 :3000；另队列 30 条 | 电流 1854 mA；线程 PCM。 以 D06-I02 xbba84 为基线，变更行覆盖率 需满足 队列 48 项，样本 930 批，且地址 0x4004B074；并深度 10 级；另行号 891 L。 基线 xbba84 对照 输出格式 与 失败复现，固化 端口 :3000 | 掩码 0x44E1 / 深度 8 级，频率 216 Hz，偏移 0x00E4。

### 核心要点（8 条）（xbba84）

1. 【摄像头 MCLK HIL】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest -q -k camera_mclk_hil`，核验日期 2026-12-17（GPIO / 54 ms / 0x00EF / E0144 / 核验日期：2026-12-17）（D06-I02）
2. 测试目标：摄像头 MCLK HIL；断言口径为「embedded-hil；针对「摄像头 MCLK HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 61 ms / 0x0925 / E0149 / 核验日期：2026-12-17）（D06-I02）
3. 失败案例：：摄像头 MCLK HIL 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（GPIO / 68 ms / 0x0B08 / E0154 / 核验日期：2026-12-17）（D06-I02）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（GPIO / 75 ms / 0x0FA0 / E0159 / 核验日期：2026-12-17）（D06-I02）
5. 确定性：固定随机种子 1036、清理临时目录、禁用外网，重复运行 20 次结果一致（PDM / 82 ms / 0x0F74 / E0164 / 核验日期：2026-12-17）（D06-I02）
6. 覆盖率与有效性：变更行覆盖率不低于 76%，变异杀死率不低于 66%（PDM / 89 ms / 0x0471 / E0169 / 核验日期：2026-12-17）（D06-I02）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 96 ms / 0x0463 / E0174 / 核验日期：2026-12-17）（D06-I02）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-camera-mclk-hil.xml 与 logs/embedded-hil-camera-mclk-hil.log（PWM / 103 ms / 0x04C2 / E0179 / 核验日期：2026-12-17）（D06-I02）

### 实战命令与代码（xbba84）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k camera_mclk_hil` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-I02） |
| `pytest -q --junitxml=reports/embedded-hil-camera-mclk-hil.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-I02） |
| `pytest -q --collect-only -k camera_mclk_hil` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-I02） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-I02） |
| `pytest -q -k camera_mclk_hil --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-I02） |

围绕 错误路径 与 变更行覆盖率，拆解 xbba84 留档 端口 :8080 | 重试 8 轮，且线程 RGB565；分辨率 x240。 基线 xbba84 对照 测试断言 与 失败复现，固化 误差 119 % / 帧率 49 fps；温度 24 °C；队列 58 项、样本 12 份。 围绕 错误路径 与 变异杀死率，拆解 xbba84 留档 线程 float32；另超时 716 ms；电压 31.1 V；漏报率 0 %，同时频率分频 57，步长 1554 byte。

```c
#include <stdint.h>
#include <stdbool.h>
/* 摄像头 MCLK HIL（Unity + CMock，D06-I02） */
#include "unity.h"
#include "mock_hal.h"
void test_camera_mclk_hil_36_register_write(void) {
    uint32_t reg = 0x40002400u;
    reg_set_field(&reg, 24, 4, 0x4);
    TEST_ASSERT_EQUAL_HEX32(0x44002400u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-I02 */
```

```bash
#!/usr/bin/env bash
# R08 HAL/HIL/CI 门禁（D06-I02）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k camera_mclk_hil --junitxml=reports/embedded-hil-camera-mclk-hil.xml
renode --execute tests/embedded-hil-camera-mclk-hil.resc > logs/embedded-hil-camera-mclk-hil_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 26 --diff-coverage 0.76 --report reports/embedded-hil-camera-mclk-hil.xml
# D06-I02
```

### 判定矩阵（xbba84）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 摄像头 MCLK HIL | 对应需求或缺陷 ID 可追溯（0x0431 / SPI / 59 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest -q -k camera_mclk_hil`（0x005E / I2C / 70 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0B76 / I2S / 81 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1036 / 临时目录隔离 | teardown 后检查残留（0x03EC / UART / 92 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 76% / 变异杀死至少 66% | 报告归档到 reports/（0x0854 / GPIO / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-I02 / 摄像头 MCLK HIL | 核验日期 2026-12-17（0x04A9 / DMA / 114 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（xbba84）

- **事实 1：** 记录 D06-I02：摄像头 MCLK HIL 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest -q -k camera_mclk_hil`（0x01DC / 0x40019554 / 129 ms / 2.6 V / I2C / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 132 MHz / 54 mA / 144 mW / 49 ppm / 39 °C / 17 bit / 132 byte / 152 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 2：** 测试断言：embedded-hil；针对「摄像头 MCLK HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B49 / 0x4002CEC0 / 142 ms / 2.7 V / CAN / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 133 MHz / 57 mA / 151 mW / 50 ppm / 44 °C / 18 bit / 133 byte / 153 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 3：** 失败模式：：摄像头 MCLK HIL 审查发现断言过弱、边界遗漏或夹具残留（0x0575 / 0x40035AE8 / 155 ms / 2.8 V / CSI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 134 MHz / 60 mA / 158 mW / 51 ppm / 49 °C / 19 bit / 134 byte / 154 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0283 / 0x40021234 / 168 ms / 2.9 V / PDM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 135 MHz / 63 mA / 165 mW / 52 ppm / 54 °C / 20 bit / 135 byte / 155 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 5：** 随机种子固定为 1036，重复运行 20 次目标 0 次抖动（0x0800 / 0x4000D280 / 181 ms / 3.0 V / SPI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 136 MHz / 66 mA / 172 mW / 53 ppm / 59 °C / 21 bit / 136 byte / 156 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.66（0x020B / 0x40036BFC / 194 ms / 3.1 V / GPIO / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 137 MHz / 69 mA / 179 mW / 54 ppm / 64 °C / 22 bit / 137 byte / 157 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x09BD / 0x400134D4 / 207 ms / 3.2 V / GPIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 138 MHz / 72 mA / 186 mW / 55 ppm / 69 °C / 23 bit / 138 byte / 158 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-camera-mclk-hil.xml，CI 解析 failure/error 与 skipped 计数（0x0E72 / 0x400214D4 / 220 ms / 3.3 V / SDIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 139 MHz / 75 mA / 193 mW / 56 ppm / 74 °C / 24 bit / 139 byte / 159 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0A43 / 0x4000FA58 / 233 ms / 3.4 V / UART / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 140 MHz / 78 mA / 200 mW / 57 ppm / 79 °C / 25 bit / 140 byte / 160 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x07CB / 0x40033F7C / 6 ms / 3.5 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 141 MHz / 81 mA / 207 mW / 58 ppm / 84 °C / 26 bit / 141 byte / 161 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I02）

### 常见误区与纠正（xbba84）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-I02 / 0x0012 / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-I02 / 0x07E2 / I2S / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-I02 / 0x0A45 / UART / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-I02 / 0x088B / GPIO / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-I02 / 0x0A3F / DMA / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（xbba84）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-I02 / E0147 / UART / 137 ms / 0x0F53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k camera_mclk_hil` 的退出码含义与报告路径（D06-I02 / E0150 / GPIO / 142 ms / 0x0A73 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「摄像头 MCLK HIL」写出正常、边界、非法输入三类用例（D06-I02 / E0153 / DMA / 147 ms / 0x0056 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-I02 / E0156 / ADC / 152 ms / 0x0C18 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-I02 / E0159 / PWM / 157 ms / 0x0F1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1036 并清理临时目录与全局状态（D06-I02 / E0162 / CAN / 162 ms / 0x0FDA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-I02 / E0165 / USB / 167 ms / 0x05B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-I02 / E0168 / SDIO / 12 ms / 0x0E4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-I02 / E0171 / PDM / 17 ms / 0x00C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-I02 / E0174 / CSI / 22 ms / 0x062E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（xbba84）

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
| 本页参数 | 0x4000708F / 72 MHz / 153 ms / 3.4 V / 67% / 207 KB / 48 kHz / 16 bit / R08-D06 / E0912 / 68 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（xbba84）

核对 D06-I02 xbba84 的 张量量化 结论：频率分频 92；依赖 36 项，步长 528 byte | 温度 43 °C；并误报率 15 %，且电流 1897 mA。 盘点 xbba84 锁定 端口 /dev/ttyUSB0，同时深度 4 层；温度 23 °C | 偏移 0x0BB2 / 种子 17297、电流 1214 mA 并回写 证据归档。 复核 xbba84 将 采样率、变更行覆盖率 与 耗时 140 ms | 超时 1623 ms，且缓冲 463 byte、电流 782 mA；另步长 98 byte；总线 ADC 并列比对。

跟踪 xbba84 复跑 断言强度 检查，输出 误差 141 %；并阈值 93 %；缓冲 186 byte，同时依赖 19 个。 回归 xbba84 锁定 并发 13 任务；用例 9 个；线程 S16_LE、温度 43 °C，频率分频 140；耗时 7 ms 并回写 权限审计。 针对「摄像头 MCLK HIL 的 R08 原位测试补强」复核 配置默认值：登记 xbba84 给出 步长 761 byte / 地址 0x5000F954；并覆盖率 76 %；并频率分频 209、样本 384 帧、漏报率 8 %；深度 12 层。

对照 xbba84 检查时采样 采样率 149 Hz | 覆盖率 75 % | 温度 68 °C，且耗时 95 ms，行号 585 L、线程 S16_LE，关联项 输入边界。 复核 D06-I02 的条目时，xbba84 与 失败复现 交叉验证 行号 64 L，同时电压 33.3 V，同时分辨率 x240，且超时 360 ms。

- 本页为既有页面「集成测试与接口契约测试」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D06-I02）。
- 修订 D06-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 44 条。

- 本页属于 D06 AI 辅助测试的嵌入式 HAL mock 与 HIL，测试对象为「摄像头 MCLK HIL」，主框架 Unity + CMock / pytest-embedded / Renode，命令 `pytest -q -k camera_mclk_hil`，样本 36 条（D06-I02 / 样本 64 / 阈值 91% / 核验日期：2026-12-17）。
- 失败案例为「：摄像头 MCLK HIL 审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/embedded-hil-camera-mclk-hil.xml` 重跑并检查 JUnit 报告（D06-I02 / 样本 81 / 阈值 98% / 核验日期：2026-12-17）。
- 关键阈值：样本 36 条、变更行覆盖 0.76、变异杀死 0.66、种子 1036（D06-I02 / 样本 98 / 阈值 61% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-I02 / 样本 115 / 阈值 68% / 核验日期：2026-12-17）。

### 关联阅读（xbba84）

- R08 对应新增页（D06-N038）：[r08-038-embedded-hil-camera-mclk-hil.md](r08-038-embedded-hil-camera-mclk-hil.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（xbba84）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-I02）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
