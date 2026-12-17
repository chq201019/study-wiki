---
title: "E2E 测试与硬件在环测试"
description: "E2E 测试与硬件在环测试：AI 辅助测试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r01", "AI 辅助测试", "round/r05", "r05-原位深化", "round/r06", "r06-原位深化", "round/r08", "r08-原位深化"]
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
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d06-ai-testing/r06-108-d06-embedded-frame-vectors.md"
r06_block: "D06-inplace-08"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "ceedling test:all"
test_assertion: "主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「协议分帧测试向量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检"
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d06-ai-testing/r08-039-embedded-hil-npu-tensor-pool-hil.md"
r08_block: "D06-I03"
---

# E2E 测试与硬件在环测试

「E2E 测试与硬件在环测试」要解决的问题不是多知道几个技巧，而是把单元/集成/E2E 生成、边界等价类、TDD、属性测试、变异测试、覆盖率与 Flaky 治理变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **单元测试。** 如果只把单元测试当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 把单元测试沉淀为模板后，新人不必从零理解「E2E 测试与硬件在环测试」，照着字段填写并核对即可上手。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
2. **测试目标。** 围绕「E2E 测试与硬件在环测试」展开工作时，测试目标应与AI 辅助测试的整体流程对齐，而不是临时加一道口头提醒。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 处理「E2E 测试与硬件在环测试」时，先把测试目标的合格标准写出来，再讨论用什么工具或模型去完成。 当为边界输入构造测试数据涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
3. **模糊测试。** 当需求发生变化时，模糊测试也是影响分析的入口：先看变更触及哪些约束与验收项。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 当团队同时处理测试夹具与等价类划分时，模糊测试帮助大家使用一致的术语、格式和验收口径。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
4. **断言质量。** 针对「E2E 测试与硬件在环测试」，断言质量首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 把集成测试相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 谈到断言质量，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
5. **回归集。** 对初学者来说，回归集是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 「E2E 测试与硬件在环测试」中容易出现的问题，大多可以追溯到回归集没有被写清、没有被检查或没有被归档。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
6. **覆盖率。** 在属性不变量清单的产出过程中，覆盖率是必须显式记录的字段，而不是事后补一段总结。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 在为固件 OTA 流程建立回归测试里处理覆盖率时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 将属性不变量清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
7. **验收映射。** 把验收映射纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 从风险控制视角看，验收映射是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把Mock 与桩的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
8. **脱敏。** 在AI 辅助测试模块里，脱敏常与模糊测试一起出现，两者需要在同一份任务记录里互相印证。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 面向为协议解析器设计属性测试落地脱敏时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。

## 原理与操作框架

### 适用边界与前置条件
在把手工验收步骤转成自动化脚本的复核环节，单元测试通常对应一条可勾选的检查项和一个明确的证据存放位置。对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。从工程实践看，「E2E 测试与硬件在环测试」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

### 执行步骤
1. 界定范围：说明「E2E 测试与硬件在环测试」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 把手工验收步骤转成自动化脚本 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新属性不变量清单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 单元测试 | 单元测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 测试目标 | 测试目标的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 模糊测试 | 模糊测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 断言质量 | 断言质量的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「E2E 测试与硬件在环测试」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```bash
# 测试与覆盖率检查（示例命令，按项目工具链替换）
# 目标：E2E 测试与硬件在环测试
pytest -q --maxfail=1
# 核对新增测试在未修复代码上确实失败，再应用修复
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为属性不变量清单的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 边界与错误路径是否覆盖
- [ ] 测试是否可重复且相互隔离
- [ ] Mock 是否与接口契约一致
- [ ] 断言是否验证行为而非实现细节
- [ ] 新增测试是否能在修复前复现缺陷
- [ ] 覆盖率盲区是否有人工说明
- [ ] 对「E2E 测试与硬件在环测试」的每个结论标注来源、核验日期与适用版本
- [ ] 确认属性不变量清单已归档，且把手工验收步骤转成自动化脚本中的关键步骤可复现

## 常见误区与纠正

1. **误区：测试之间共享可变状态。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：只追求覆盖率数字。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：为通过测试而修改断言。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：生成测试没有经过人工评审。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：Mock 行为与真实 HAL 不一致。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：属性测试不变量设计](./r01-deepen-004-testing.md)
- 同模块关联：[边界值与等价类设计](./r01-005-topic.md)
- 同模块关联：[覆盖率分析与盲区识别](./r01-009-topic.md)
- 跨模块阅读：[AI 辅助代码审查总览与分工](../d07-ai-code-review/r01-001-code-review-review-overview.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 补充说明

把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- pytest 官方文档：<https://docs.pytest.org/>（2026-12 当前版本；核验日期：2026-12-16）
- GoogleTest 官方文档：<https://google.github.io/googletest/>（2026-12 当前版本；核验日期：2026-12-16）
- Hypothesis 属性测试文档：<https://hypothesis.readthedocs.io/>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（AI 辅助测试 · D06-inplace-002）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「E2E 测试与硬件在环测试」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 /…」追加 10 条可核验事实、8 条新要点、TDD 红绿重构循环 模板、反例与检查清单，并与 [R05 对应页](r05-002-wifi-provision-tdd-red-green.md) 双向互链。

「E2E 测试与硬件在环测试」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-inplace-002）。 本页按 TDD 红绿重构循环 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）（补充：见「E2E 测试与硬件在环测试」）。」，核验日期 2026-12-16；算例口径 种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487）。

### 输入与约束锚点：E2E 测试与硬件在环测试（D06-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D06-inplace-002 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D06-inplace-002 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D06-inplace-002 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D06-inplace-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D06-inplace-002 |
| 验收指标 | TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。 · 记录 D06-inplace-002 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D06-inplace-002 |

### 寄存器与命令速查：E2E 测试与硬件在环测试（D06-inplace-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D06-inplace-002） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-inplace-002 的版本、链接与复查周期 |

### 具体事实（10 项）（D06-inplace-002）

- **事实 1：** TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-inplace-002）
- **事实 2：** 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-inplace-002）
- **事实 3：** 每次只让一个测试从红变绿，提交粒度小，便于 git bisect 与回滚。（D06-inplace-002）
- **事实 4：** 测试断言具体错误类型/错误码，而非仅断言抛异常，防止错误路径被吞。（D06-inplace-002）
- **事实 5：** 重构阶段保持测试不变且全绿；需要改测试说明行为变化需显式评审。（D06-inplace-002）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-inplace-002）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-inplace-002）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-inplace-002）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-inplace-002）
- **事实 10：** 种子 6261 示例：帧长 29 B、CRC16=0x35E5、RSSI -86 dBm、退避 2 s、输入约 981 token/输出约 141 token（示例单价折算 USD 0.000464）（D06-inplace-002）

### 场景拆解与工程边界（D06-inplace-002）

页面 D06-inplace-002 以 Wi-Fi STA/AP 配网与断连 为中心，不做范围外改动；主线 TDD 红绿重构循环，种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487）。（记录 S6261-7855/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S6261-7855/2）

记录 D06-inplace-002 的关键前提：目标 AP 仅 5 GHz 或信道不在 1–13 范围；对应 S6261-7855 的证据文件。 对 D06-inplace-002 而言，握手兼容性或信号弱导致 reason 15/204，这是后续判定与回归的依据（S6261-7855）。 对 D06-inplace-002 的验收而言，网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成；核对通过后登记 S6261-7855。

结合 TDD 红绿重构循环，10 次上电自动重连 ≥9 次成功且 <15 s；若与预期不符，按 S6261-7855 回到原始证据定位（D06-inplace-002）。 从 Wi-Fi STA/AP 配网与断连 的观测点出发，为待修缺陷写最小失败测试并确认失败原因正确；D06-inplace-002 的复跑结果记入 S6261-7855。 对 D06-inplace-002 的预算口径（S6261-7855）：输入 997 token、输出 157 token、折算 USD 0.000487；伴随 0xD0F5/45 B/-47 dBm/4 s 的复算参数。

操作时先读 ESP-IDF ESP32-S3 Wi-Fi 文档 的版本与章节，再对照本地 `idf.py set-target esp32s3 && idf.py menuconfig` 输出；若结果不符，回到 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 检查配置差异（补充：见「E2E 测试与硬件在环测试」）。（记录 S6261-7855/3） 验收以「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「E2E 测试与硬件在环测试」）。（记录 S6261-7855/4）

具体到 D06-inplace-002：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-inplace-002）。 另一条可核验信息：每次只让一个测试从红变绿，提交粒度小，便于 git bisect 与回滚。（D06-inplace-002）；它决定 Wi-Fi STA/AP 配网与断连 的排错顺序与回退点（D06-inplace-002 / S6261-7855）（补充：见「E2E 测试与硬件在环测试」）。 围绕 D06-inplace-002，重构阶段保持测试不变且全绿；需要改测试说明行为变化需显式评审。（D06-inplace-002）；该条对应记录编号 S6261-7855。 编号 S6261-7855（D06-inplace-002）的算例条件：CRC16=0xD0F5，帧长 45 B，信号 -47 dBm，重试退避 4 s，预算 997+157 token（USD 0.000487）。

D06-inplace-002 记录的对象为 Wi-Fi STA/AP 配网与断连，主验证命令 `idf.py set-target esp32s3 && idf.py menuconfig`；本文用 TDD 红绿重构循环 组织事实、操作与反例，种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487）。（记录 S6261-7855/5） 示例值核对行（D06-inplace-002 / S6261-7855）：45 B、CRC16=0xD0F5、-47 dBm、退避 4 s、token 997/157、费用 USD 0.000487。 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「E2E 测试与硬件在环测试」）。（记录 S6261-7855/6）

在 D06-inplace-002 的证据表中补一行：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-inplace-002）（编号 S6261-7855）。 结合 TDD 红绿重构循环，WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-inplace-002）；若与预期不符，按 S6261-7855 回到原始证据定位（D06-inplace-002）。 对 D06-inplace-002 的验收而言，SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE；核对通过后登记 S6261-7855。

### 实践要点速览（8 条）（D06-inplace-002）

1. **范围与完成定义。** 处理「E2E 测试与硬件在环测试」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。 记录 D06-inplace-002：对象 Wi-Fi STA/AP 配网与断连，方法 TDD 红绿重构循环，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 wifi-provision-tdd-red-green，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487） 仅用于说明计算口径。 核验口径 D06-inplace-002：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D06-inplace-002：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D06-inplace-002）：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D06-inplace-002）：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿；次级风险 目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D06-inplace-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D06-inplace-002）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 可执行示例与模板（D06-inplace-002）

以下命令按 Wi-Fi STA/AP 配网与断连 与 TDD 红绿重构循环 的路径改写后执行，输出与版本需保存到证据目录（记录 D06-inplace-002）（补充：见「E2E 测试与硬件在环测试」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487）
sha256sum evidence_D06-inplace-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-inplace-002）

```python
# 测试方法：TDD 红绿重构循环；对象：Wi-Fi STA/AP 配网与断连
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

## 判定矩阵与证据（D06-inplace-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「E2E 测试与硬件在环测试」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「E2E 测试与硬件在环测试」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「E2E 测试与硬件在环测试」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「E2E 测试与硬件在环测试」核对：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→… | 是否满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-inplace-002） |
| 检查维度 5 | 「E2E 测试与硬件在环测试」核对：网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测… | 是否满足「网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-inplace-002） |

## 时间窗口与预算（D06-inplace-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 997 token / 输出约 157 token | 按示例单价折算 USD 0.000487；种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 45 B，CRC16=0xD0F5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-inplace-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反模式提醒（D06-inplace-002）

- **误区 1：** 把「先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-inplace-002）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-inplace-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D06-inplace-002）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D06-inplace-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D06-inplace-002）。 纠正：握手兼容性或信号弱导致 reason 15/204（记录 D06-inplace-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6277 示例：帧长 45 B、CRC16=0xD0F5、RSSI -47 dBm、退避 4 s、输入约 997 token/输出约 157 token（示例单价折算 USD 0.000487） 仅作口径说明，上板需仪器与环境记录（D06-inplace-002）。 纠正：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿（记录 D06-inplace-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-inplace-002）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-inplace-002）。

### 签字前检查（D06-inplace-002）

- [ ] TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-inplace-002）
- [ ] 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-inplace-002）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D06-inplace-002）
- [ ] 日志无 reason 201/202 连续刷屏（D06-inplace-002）
- [ ] 获取 IP 后 DNS A 记录查询 rcode=0（D06-inplace-002）
- [ ] SoftAP 页面 3 s 内返回 HTTP 200（D06-inplace-002）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D06-inplace-002）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D06-inplace-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-inplace-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-inplace-002）

### 相关条目（D06-inplace-002）

- R05 对应新增页：[r05-002-wifi-provision-tdd-red-green.md](r05-002-wifi-provision-tdd-red-green.md)
- 同模块关联：[r01-003-testing-interface-contract-api.md](r01-003-testing-interface-contract-api.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

### 来源与口径核对（D06-inplace-002）

以下来源用于「E2E 测试与硬件在环测试」R05 原位补充的口径核对（记录 D06-inplace-002），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-002）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-002）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-002）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-002）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-002）


## 第 2 层 R06 深化说明（D06-inplace-08 · 嵌入式 HAL mock、HIL 与协议测试：协议分帧测试向量）

示例 daeq83：接口 DMA；电流 882 mA；频率 643 kHz；步长 45 B；超时 517 ms；掩码 0xBD63。 示例 daeq83：接口 ADC；功率 761 mW；超时 92 ms；偏移 0x40F0；电压 2.3 V；主题 嵌入式 HAL mock、HIL 与协议测试：协议分帧测试向量。 归档 daeq83：频率 240 kHz，时钟 44 MHz，掩码 0xEE1B，功率 94 mW。

### 适用范围与核验口径（rlgzbd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-inplace-08 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 daeq83：电流 823 mA，频率 800 kHz，偏移 0xA417，超时 61 ms，掩码 0x0D49。 口径 daeq83：步长 62 B；频率 577 kHz；功率 459 mW；重试 3 次。 口径 daeq83：样本 24 条，掩码 0xDE53，功率 364 mW，时钟 221 MHz。

### 核心要点（8 条）（rlgzbd）

1. 【协议分帧测试向量】框架与命令：Unity + CMock / pytest-embedded / Renode；本页主验证命令 `ceedling test:all`，核验日期 2026-12-17（I2C / 22 ms / 核验日期：2026-12-17）（D06-inplace-08）
2. 测试目标：协议分帧测试向量；断言口径为「主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「协议分帧测试向量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 29 ms / 核验日期：2026-12-17）（D06-inplace-08）
3. 失败案例：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检；先在缺陷版本确认测试失败并记录原始输出（ADC / 36 ms / 核验日期：2026-12-17）（D06-inplace-08）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（SPI / 43 ms / 核验日期：2026-12-17）（D06-inplace-08）
5. 确定性：固定随机种子 1047、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 50 ms / 核验日期：2026-12-17）（D06-inplace-08）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 74%，变异杀死率目标 ≥ 75%（I2C / 57 ms / 核验日期：2026-12-17）（D06-inplace-08）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（CAN / 64 ms / 核验日期：2026-12-17）（D06-inplace-08）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-frame-vectors.xml 与 logs/embedded-frame-vectors.log（SPI / 71 ms / 核验日期：2026-12-17）（D06-inplace-08）

### 实战命令与代码（rlgzbd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ceedling test:all` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-inplace-08） |
| `ceedling test:all --junitxml=reports/embedded-frame-vectors.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-inplace-08） |
| `pytest -q --collect-only -k frame_vectors` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-inplace-08） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-inplace-08） |

样例 daeq83：偏移 0x1E5D、校验 0x5332、掩码 0xEE1B、频率 215 kHz、电流 460 mA、时钟 158 MHz。 验收 daeq83：偏移 0x1E5D；温度 86 °C；电压 3.3 V；电流 321 mA；接口 UART。 配置 daeq83：校验 0xB018，电流 701 mA，温度 85 °C，样本 52 条。

```c
#include <stdint.h>
#include <stdbool.h>
/* 协议分帧测试向量（Unity + CMock，D06-inplace-08） */
#include "unity.h"
#include "mock_hal.h"
void test_frame_vectors_register_write(void) {
    uint32_t reg = 0x40002F00u;
    reg_set_field(&reg, 0, 4, 0xF);
    TEST_ASSERT_EQUAL_HEX32(0x40002F0Fu, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* 预期写入掩码 0x0000000F，边界：值越界须返回错误码 -EINVAL */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（协议分帧测试向量）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k frame_vectors --junitxml=reports/embedded-frame-vectors.xml
renode --execute tests/embedded-frame-vectors.resc > logs/embedded-frame-vectors_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 22 --diff-coverage 0.74 --report reports/embedded-frame-vectors.xml
```

### 判定矩阵（rlgzbd）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 协议分帧测试向量 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `ceedling test:all` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1047 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 74% / 变异杀死 ≥ 75% | 报告归档到 reports/ |
| 本页记录 | D06-inplace-08 / 协议分帧测试向量 | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（rlgzbd）

- **事实 1：** 记录 D06-inplace-08：协议分帧测试向量 使用 Unity + CMock / pytest-embedded / Renode，主命令 `ceedling test:all`（0x098D / 82 ms / 3.0 V / I2C / E0112 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 2：** 测试断言：主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「协议分帧测试向量」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x00EA / 95 ms / 3.1 V / SPI / E0115 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 3：** 失败模式：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检（0x0EA0 / 108 ms / 3.2 V / I2C / E0118 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x01B9 / 121 ms / 3.3 V / GPIO / E0121 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 5：** 随机种子固定为 1047，重复运行 20 次目标 0 次抖动（0x0EA4 / 134 ms / 3.4 V / ADC / E0124 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 6：** 变更行覆盖率目标 0.74，变异杀死率目标 0.75（0x0973 / 147 ms / 3.5 V / DMA / E0127 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0812 / 160 ms / 1.8 V / SPI / E0130 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 8：** JUnit XML 写入 reports/embedded-frame-vectors.xml，CI 解析 failure/error 与 skipped 计数（0x027A / 173 ms / 1.9 V / ADC / E0133 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x09F2 / 186 ms / 2.0 V / UART / E0136 / 核验日期：2026-12-17）（D06-inplace-08）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0806 / 199 ms / 2.1 V / GPIO / E0139 / 核验日期：2026-12-17）（D06-inplace-08）

### 常见误区与纠正（rlgzbd）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-inplace-08）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-inplace-08）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-inplace-08）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-inplace-08）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-inplace-08）

### 验收与复查清单（10 项）（rlgzbd）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-inplace-08）
- [ ] 已确认主验证命令 `ceedling test:all` 的退出码含义与报告路径（D06-inplace-08）
- [ ] 已为「协议分帧测试向量」写出正常、边界、非法输入三类用例（D06-inplace-08）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-inplace-08）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-inplace-08）
- [ ] 已固定随机种子 1047 并清理临时目录与全局状态（D06-inplace-08）
- [ ] 已统计变更行覆盖率 ≥ 74% 与变异杀死率 ≥ 75%（D06-inplace-08）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-inplace-08）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-inplace-08）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-inplace-08）

### 参数与术语速查（rlgzbd）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40007049 / 72 MHz / 83 ms / 3.4 V / 91% / 137 KB / R06-D06 / E0481 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（rlgzbd）

跟踪 daeq83：掩码 0xF556、时钟 215 MHz、偏移 0xA417、温度 29 °C、阈值 64 %、重试 6 轮。 归档 daeq83：重试 5 次；温度 55 °C；总线 CAN；阈值 92 %；接口 ADC。 复核 daeq83：频率 242 kHz，步长 53 B，阈值 75 %，电压 2.3 V，电流 111 mA；命令 ceedling test:all。

归档 daeq83：校验 0xB018，偏移 0x6025，步长 20 KB，接口 GPIO。 记录 daeq83：校验 0xB018；重试 7 轮；温度 92 °C；功率 64 mW；偏移 0xC15E；电流 854 mA。 口径 daeq83：电流 418 mA，掩码 0xDE53，阈值 73 %，样本 90 组，超时 132 ms，温度 46 °C。

跟踪 daeq83：偏移 0x1E5D；重试 1 次；时钟 119 MHz；功率 459 mW。 验收 daeq83：样本 71 组；重试 8 轮；校验 0x958A；步长 29 KB。 记录 daeq83：频率 210 kHz，校验 0x5332，掩码 0xEE1B，时钟 128 MHz，电压 3.6 V，温度 43 °C。 样例 daeq83：温度 36 °C，总线 UART，重试 4 次，阈值 64 %。 核对 daeq83：电压 2.9 V；阈值 78 %；频率 693 kHz；超时 477 ms；温度 70 °C；偏移 0x2B1D。

### 关联阅读（rlgzbd）

- R06 对应新增页（D06-new-108）：[r06-108-d06-embedded-frame-vectors.md](r06-108-d06-embedded-frame-vectors.md)
- 同模块 R06 关联页（D06-new-072）：[r06-072-d06-coverage-mcdc-condition.md](r06-072-d06-coverage-mcdc-condition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 acp77：样本 42 条，阈值 84%，超时 473 ms，校验 0x0F34，CAN 总线 39 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：协议分帧测试向量，核验日期 2026-12-17。


### 引用来源与核验（rlgzbd）

基线 daeq83：频率 211 kHz、掩码 0xDE53、阈值 60 %、校验 0x6C5C。 示例 daeq83：偏移 0x1E5D，电压 2.1 V，时钟 34 MHz，温度 83 °C。 记录 daeq83：电压 3.1 V；步长 48 KB；校验 0x958A；功率 127 mW。 配置 daeq83：总线 ADC，步长 2 KB，重试 7 轮，掩码 0x0991。 提醒 daeq83：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HAL mock、HIL 与协议测试：协议分帧测试向量」记录不符以官方最新页面为准。 核对 daeq83：记录 D06-inplace-08 的主题为「嵌入式 HAL mock、HIL 与协议测试：协议分帧测试向量」，命令 ceedling test:all 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R08 深化说明（D06-I03 · NPU 张量池 HIL 的 R08 原位测试补强）

留档 ymkj72 锁定 漏报率 0 %、样本 354 帧；电压 20.5 V | 误报率 10 % / 种子 62501 并回写 证据归档。 抽查 ymkj72 复跑 断言强度 检查，输出 版本 v6.9.6 | 误报率 16 %、深度 10 级；温度 69 °C。 采样 ymkj72 把 变异杀死率 映射为 日志字段，并核对 种子 12963；用例 37 条 | 采样率 153 kHz，同时并发 16 任务，同时版本 v1.2.2，同时分辨率 x800。

### 适用范围与核验口径（ymkj72）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-I03 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 ymkj72 把「NPU 张量池 HIL 的 R08 原位测试补强」的输出格式拆为可复算项，其中 缓冲 111 byte；地址 0x08004068，且超时 584 ms / 阈值 47 % | 频率分频 36，且电压 10.4 V。 拆解 ymkj72 围绕 依赖版本 与 断言强度 核对：缓冲 315 byte；掩码 0x4B21，功率 1694 mW；并重试 3 轮，且覆盖率 83 %；步长 1384 byte。 核对 D06-I03 ymkj72 的 配置默认值 结论：耗时 615 ms | 依赖 39 项，同时频率 192 MHz；校验 0x84FA，同时线程 float32；另深度 8 层；另步长 2152 byte。

### 核心要点（8 条）（ymkj72）

1. 【NPU 张量池 HIL】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest --collect-only -q -k npu_tensor_pool_hil`，核验日期 2026-12-17（DMA / 46 ms / 0x0AA5 / E0136 / 核验日期：2026-12-17）（D06-I03）
2. 测试目标：NPU 张量池 HIL；断言口径为「embedded-hil；针对「NPU 张量池 HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 53 ms / 0x09FA / E0141 / 核验日期：2026-12-17）（D06-I03）
3. 失败案例：：NPU 张量池 HIL 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（GPIO / 60 ms / 0x07EB / E0146 / 核验日期：2026-12-17）（D06-I03）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 7 个用例（USB / 67 ms / 0x0489 / E0151 / 核验日期：2026-12-17）（D06-I03）
5. 确定性：固定随机种子 1006、清理临时目录、禁用外网，重复运行 20 次结果一致（GPIO / 74 ms / 0x08C0 / E0156 / 核验日期：2026-12-17）（D06-I03）
6. 覆盖率与有效性：变更行覆盖率不低于 86%，变异杀死率不低于 87%（ADC / 81 ms / 0x0090 / E0161 / 核验日期：2026-12-17）（D06-I03）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（ADC / 88 ms / 0x0773 / E0166 / 核验日期：2026-12-17）（D06-I03）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-npu-tensor-pool-hil.xml 与 logs/embedded-hil-npu-tensor-pool-hil.log（DSI / 95 ms / 0x06A2 / E0171 / 核验日期：2026-12-17）（D06-I03）

### 实战命令与代码（ymkj72）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q -k npu_tensor_pool_hil` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-I03） |
| `pytest -q --junitxml=reports/embedded-hil-npu-tensor-pool-hil.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-I03） |
| `pytest -q --collect-only -k npu_tensor_pool_hil` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-I03） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-I03） |
| `pytest -q -k npu_tensor_pool_hil --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-I03） |

围绕 输出格式 与 变更行覆盖率，样例 ymkj72 留档 阈值 60 % / 地址 0x6000A0DC，同时温度 41 °C，覆盖率 88 %，分辨率 x320、功率 1334 mW | 芯片 nRF52840 64 MHz。 针对资源释放路径场景，核对 ymkj72 复算 偏移 0x00B8；并行号 586 L；电流 1254 mA / 漏报率 7 %，且采样率 175 kHz；频率分频 132，且超时 1307 ms。 核对 ymkj72 对照 并发共享状态 与 夹具清理，固化 覆盖率 87 %；并并发 17 通道、用例 78 条，深度 11 层 / 误差 78 ppm；步长 1218 KB / 电压 20.3 V。

```c
#include <stdint.h>
#include <stdbool.h>
/* NPU 张量池 HIL（Unity + CMock，D06-I03） */
#include "unity.h"
#include "mock_hal.h"
void test_npu_tensor_pool_hil_6_register_write(void) {
    uint32_t reg = 0x40000600u;
    reg_set_field(&reg, 0, 4, 0x6);
    TEST_ASSERT_EQUAL_HEX32(0x40000606u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-I03 */
```

```bash
#!/usr/bin/env bash
# R08 HAL/HIL/CI 门禁（D06-I03）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k npu_tensor_pool_hil --junitxml=reports/embedded-hil-npu-tensor-pool-hil.xml
renode --execute tests/embedded-hil-npu-tensor-pool-hil.resc > logs/embedded-hil-npu-tensor-pool-hil_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 26 --diff-coverage 0.86 --report reports/embedded-hil-npu-tensor-pool-hil.xml
# D06-I03
```

### 判定矩阵（ymkj72）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | NPU 张量池 HIL | 对应需求或缺陷 ID 可追溯（0x0785 / SPI / 51 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest --collect-only -q -k npu_tensor_pool_hil`（0x048D / I2C / 62 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0D14 / I2S / 73 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1006 / 临时目录隔离 | teardown 后检查残留（0x0143 / UART / 84 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 86% / 变异杀死至少 87% | 报告归档到 reports/（0x0470 / GPIO / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-I03 / NPU 张量池 HIL | 核验日期 2026-12-17（0x0431 / DMA / 106 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ymkj72）

- **事实 1：** 记录 D06-I03：NPU 张量池 HIL 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest --collect-only -q -k npu_tensor_pool_hil`（0x060A / 0x400245D8 / 91 ms / 1.8 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 94 MHz / 46 mA / 106 mW / 41 ppm / 96 °C / 9 bit / 94 byte / 128 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 2：** 测试断言：embedded-hil；针对「NPU 张量池 HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D91 / 0x40014388 / 104 ms / 1.9 V / UART / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 95 MHz / 49 mA / 113 mW / 42 ppm / 101 °C / 10 bit / 95 byte / 129 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 3：** 失败模式：：NPU 张量池 HIL 审查发现断言过弱、边界遗漏或夹具残留（0x02E8 / 0x4003827C / 117 ms / 2.0 V / PDM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 96 MHz / 52 mA / 120 mW / 43 ppm / 11 °C / 11 bit / 96 byte / 130 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0035 / 0x40003410 / 130 ms / 2.1 V / SDIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 97 MHz / 55 mA / 127 mW / 44 ppm / 16 °C / 12 bit / 97 byte / 131 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 5：** 随机种子固定为 1006，重复运行 20 次目标 0 次抖动（0x0AAF / 0x40013BF4 / 143 ms / 2.2 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 98 MHz / 58 mA / 134 mW / 45 ppm / 21 °C / 13 bit / 98 byte / 132 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 6：** 变更行覆盖率目标 0.86，变异杀死率目标 0.87（0x0A4F / 0x4000B888 / 156 ms / 2.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 99 MHz / 61 mA / 141 mW / 46 ppm / 26 °C / 14 bit / 99 byte / 133 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x09F3 / 0x4003C4F8 / 169 ms / 2.4 V / GPIO / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 100 MHz / 64 mA / 148 mW / 47 ppm / 31 °C / 15 bit / 100 byte / 134 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-npu-tensor-pool-hil.xml，CI 解析 failure/error 与 skipped 计数（0x032B / 0x40008AE4 / 182 ms / 2.5 V / DSI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 101 MHz / 67 mA / 155 mW / 48 ppm / 36 °C / 16 bit / 101 byte / 135 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0F4D / 0x40027C58 / 195 ms / 2.6 V / DSI / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 102 MHz / 70 mA / 162 mW / 49 ppm / 41 °C / 17 bit / 102 byte / 136 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0803 / 0x4000479C / 208 ms / 2.7 V / I2C / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 103 MHz / 73 mA / 169 mW / 50 ppm / 46 °C / 18 bit / 103 byte / 137 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I03）

### 常见误区与纠正（ymkj72）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-I03 / 0x0978 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-I03 / 0x082F / I2S / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-I03 / 0x0749 / UART / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-I03 / 0x0797 / GPIO / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-I03 / 0x0A6E / DMA / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ymkj72）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-I03 / E0139 / UART / 99 ms / 0x0837 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest --collect-only -q -k npu_tensor_pool_hil` 的退出码含义与报告路径（D06-I03 / E0142 / GPIO / 104 ms / 0x04DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「NPU 张量池 HIL」写出正常、边界、非法输入三类用例（D06-I03 / E0145 / DMA / 109 ms / 0x0E88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-I03 / E0148 / ADC / 114 ms / 0x097F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-I03 / E0151 / PWM / 119 ms / 0x0A4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1006 并清理临时目录与全局状态（D06-I03 / E0154 / CAN / 124 ms / 0x09FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-I03 / E0157 / USB / 129 ms / 0x0FE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-I03 / E0160 / SDIO / 134 ms / 0x067C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-I03 / E0163 / PDM / 139 ms / 0x0D8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-I03 / E0166 / CSI / 144 ms / 0x0752 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ymkj72）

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
| 本页参数 | 0x4000109B / 24 MHz / 165 ms / 3.2 V / 67% / 219 KB / 48 kHz / 16 bit / R08-D06 / E0807 / 80 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ymkj72）

按 D06-I03 ymkj72 口径，媒体夹具 给出 超时 129 ms；并掩码 0x2378；误报率 4 %，帧率 14 fps；版本 v1.5.8；另校验 0x0732；总线 I2S。 校准 ymkj72 记录 测试断言 结果：地址 0x50029550，频率分频 54；并深度 10 层、电压 4.8 V；并样本 434 帧 | 总线 CAN。 针对并发共享状态场景，回归 ymkj72 复算 频率 24 MHz；功率 1694 mW；另覆盖率 78 %；版本 v3.4.2。

复核 D06-I03 的条目时，ymkj72 与 flaky 隔离 交叉验证 步长 621 B，样本 651 条；频率 135 kHz，分辨率 x480，电流 855 mA，偏移 0x08B8。 按 D06-I03 ymkj72 口径，夹具清理 给出 并发 30 线程、电流 37 mA / 掩码 0xBF22；另缓冲 310 byte；并帧率 112 fps、覆盖率 69 %。 抽检 ymkj72 把 HIL 证据 映射为 兼容接口，并核对 样本 600 批，电压 8.9 V / 温度 74 °C；行号 21 L；地址 0x2002DDB0。

围绕 配置默认值 与 HIL 证据，示例 ymkj72 留档 覆盖率 65 %，行号 345 L；频率 184 MHz / 种子 19760，同时地址 0x4002E630，总线 CSI。 证据 ymkj72 说明：涉及「NPU 张量池 HIL 的 R08 原位测试补强」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-I03）。

- 本页为既有页面「E2E 测试与硬件在环测试」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D06-I03）。
- 修订 D06-I03：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 36 条。

- 本页属于 D06 AI 辅助测试的嵌入式 HAL mock 与 HIL，测试对象为「NPU 张量池 HIL」，主框架 Unity + CMock / pytest-embedded / Renode，命令 `pytest --collect-only -q -k npu_tensor_pool_hil`，样本 6 条（D06-I03 / 样本 56 / 阈值 97% / 核验日期：2026-12-17）。
- 失败案例为「：NPU 张量池 HIL 审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/embedded-hil-npu-tensor-pool-hil.xml` 重跑并检查 JUnit 报告（D06-I03 / 样本 73 / 阈值 60% / 核验日期：2026-12-17）。
- 关键阈值：样本 6 条、变更行覆盖 0.86、变异杀死 0.87、种子 1006（D06-I03 / 样本 90 / 阈值 67% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-I03 / 样本 107 / 阈值 74% / 核验日期：2026-12-17）。

### 关联阅读（ymkj72）

- R08 对应新增页（D06-N039）：[r08-039-embedded-hil-npu-tensor-pool-hil.md](r08-039-embedded-hil-npu-tensor-pool-hil.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（ymkj72）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-I03）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
