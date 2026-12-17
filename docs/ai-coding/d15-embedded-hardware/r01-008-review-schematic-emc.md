---
title: "原理图审查与 EMC 基础"
description: "原理图审查与 EMC 基础：嵌入式与硬件开发场景主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r01", "嵌入式与硬件开发场景", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "STM32 开发工具与文档入口 · https://www.st.com/en/development-tools/stm32cubemx.html · 2026-12 产品文档入口 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Zephyr 项目文档 · https://docs.zephyrproject.org/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Rust Embedded Book · https://docs.rust-embedded.org/book/ · 2026-12 当前版本 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
manual_ref: "802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data"
---

# 原理图审查与 EMC 基础

本页围绕「原理图审查与 EMC 基础」给出可直接落地的方法、模板与验收口径，属于「嵌入式与硬件开发场景」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **电气约束。** 把电气约束纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 将中断审查表集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 对排查引脚复用冲突导致外设无输出而言，电气约束提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
2. **Bring-up。** 谈到Bring-up，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 当需求发生变化时，Bring-up也是影响分析的入口：先看变更触及哪些约束与验收项。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
3. **量产烧录。** 「原理图审查与 EMC 基础」的实践表明，越早明确量产烧录，后续越不容易在无关细节上反复消耗注意力。 把复位与启动的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 把量产烧录沉淀为模板后，新人不必从零理解「原理图审查与 EMC 基础」，照着字段填写并核对即可上手。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
4. **RTOS 任务。** 面向首板 Bring-up 检查供电与复位落地RTOS 任务时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 从风险控制视角看，RTOS 任务是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
5. **测试夹具。** 对初学者来说，测试夹具是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 在嵌入式与硬件开发场景模块里，测试夹具常与原理图审查一起出现，两者需要在同一份任务记录里互相印证。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
6. **固件架构。** 围绕「原理图审查与 EMC 基础」展开工作时，固件架构应与嵌入式与硬件开发场景的整体流程对齐，而不是临时加一道口头提醒。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 在排查引脚复用冲突导致外设无输出的复核环节，固件架构通常对应一条可勾选的检查项和一个明确的证据存放位置。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
7. **串口日志。** 学习「原理图审查与 EMC 基础」时，不要只记住工具按钮，更要理解串口日志背后的原因：它让结果可追溯、可比较。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 针对「原理图审查与 EMC 基础」，串口日志首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
8. **DMA 缓冲区。** 如果只把DMA 缓冲区当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 「原理图审查与 EMC 基础」中容易出现的问题，大多可以追溯到DMA 缓冲区没有被写清、没有被检查或没有被归档。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。

## 原理与操作框架

### 适用边界与前置条件
针对「原理图审查与 EMC 基础」，电气约束首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。记录「原理图审查与 EMC 基础」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。

### 执行步骤
1. 界定范围：说明「原理图审查与 EMC 基础」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 审查中断服务函数中的阻塞调用 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新寄存器配置表，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 电气约束 | 电气约束的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Bring-up | Bring-up的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 量产烧录 | 量产烧录的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| RTOS 任务 | RTOS 任务的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「原理图审查与 EMC 基础」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```text
Bring-up 记录：原理图审查与 EMC 基础
1. 电源轨电压与上电时序：
2. 复位波形与启动模式引脚：
3. 调试器连接与芯片 ID：
4. 串口日志与时钟频率：
5. 外设自检与仪器证据：
6. 版本/板卡 revision 与遗留问题：
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为寄存器配置表的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 中断与 DMA 是否有边界约束
- [ ] 引脚复用与上下拉是否符合板级设计
- [ ] 电气电平与驱动能力是否匹配
- [ ] 量产脚本是否校验固件版本与签名
- [ ] 时钟源与分频是否计算并实测
- [ ] Bring-up 是否按电源到通信顺序执行
- [ ] 对「原理图审查与 EMC 基础」的每个结论标注来源、核验日期与适用版本
- [ ] 确认寄存器配置表已归档，且审查中断服务函数中的阻塞调用中的关键步骤可复现

## 常见误区与纠正

1. **误区：在中断里调用阻塞或打印函数。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：原理图审查只看连接不看电源与地。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：DMA 缓冲区生命周期管理错误。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有测量供电与复位就debug通信。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：忽略外部晶振频率与 PLL 配置。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：EMC 问题排查表](./r01-deepen-008-emc.md)
- 同模块关联：[量产测试与固件交付](./r01-009-testing-firmware-production.md)
- 同模块关联：[数据手册与参考手册阅读](./r01-003-datasheet-reference-manual.md)
- 跨模块阅读：[团队流程与治理总览](../d16-team-governance/r01-001-team-workflow-governance.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- ESP-IDF 文档：<https://docs.espressif.com/projects/esp-idf/en/latest/>（2026-12 当前文档；核验日期：2026-12-16）
- STM32 开发工具与文档入口：<https://www.st.com/en/development-tools/stm32cubemx.html>（2026-12 产品文档入口；核验日期：2026-12-16）
- RP2040 数据手册：<https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf>（2026-12 当前版本；核验日期：2026-12-16）
- Zephyr 项目文档：<https://docs.zephyrproject.org/>（2026-12 当前版本；核验日期：2026-12-16）
- Rust Embedded Book：<https://docs.rust-embedded.org/book/>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（嵌入式与硬件开发场景 · D15-inplace-002）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「原理图审查与 EMC 基础」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「设计并审查 BLE GATT 服务表、连接参数与通知/写入处理；结合 Wireshark/tcpdump 抓包与空口分析（Linux…」追加 10 条可核验事实、8 条新要点、固件 BLE GATT 服务实现 模板、反例与检查清单，并与 [R05 对应页](r05-002-fw-ble-gatt.md) 双向互链。

「原理图审查与 EMC 基础」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-inplace-002）。 本页按 固件 BLE GATT 服务实现 组织：验收命令为 `btmon -w ble.btsnoop`，通过标准为「GATT 表声明一致」，核验日期 2026-12-16；算例口径 种子 5385 示例：帧长 113 B、CRC16=0xCC39、RSSI -90 dBm、退避 1 s、输入约 1505 token/输出约 225 token（示例单价折算 USD 0.000721）。

### 本页信息卡：原理图审查与 EMC 基础（D15-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D15-inplace-002 |
| 主题焦点 | 设计并审查 BLE GATT 服务表、连接参数与通知/写入处理；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi… · 记录 D15-inplace-002 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D15-inplace-002 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D15-inplace-002 |
| 主验证命令 | `btmon -w ble.btsnoop` · 记录 D15-inplace-002 |
| 验收指标 | GATT 表声明一致 · 记录 D15-inplace-002 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D15-inplace-002 |

### 协议字段与现象速查：原理图审查与 EMC 基础（D15-inplace-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象 抓包分析（D15-inplace-002） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5385 示例：帧长 113 B、CRC16=0xCC39、RSSI -90 dBm、退避 1 s、输入约 1505 token/输出约 225 token（示例单价折算 USD 0.000721） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-inplace-002 的版本、链接与复查周期 |

### 本页事实清单（D15-inplace-002）

- **事实 1：** GATT 服务/特性 UUID 与权限（read/write/notify）在表里集中定义，长度/句柄与实现一致。（D15-inplace-002）
- **事实 2：** 通知数据 ≤MTU-3，需处理订阅状态与发送失败；配置 CCCD 0x2902。（D15-inplace-002）
- **事实 3：** 连接参数满足 timeout >(1+latency)×interval×2，断开后清理状态并重新广播。（D15-inplace-002）
- **事实 4：** MTU 协商、DLE 与长包处理按栈能力配置，注意内存拷贝与回调不能阻塞。（D15-inplace-002）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D15-inplace-002）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D15-inplace-002）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D15-inplace-002）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D15-inplace-002）
- **事实 9：** 设计并审查 BLE GATT 服务表、连接参数与通知/写入处理：本页采用 Wireshark/tcpdump 抓包与空口分析 作为落地对象，示例值均标注条件（D15-inplace-002）
- **事实 10：** 种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697）（D15-inplace-002）

### 适用场景与风险边界（D15-inplace-002）

本页 D15-inplace-002 处理「原理图审查与 EMC 基础」，对象锁定为 Wireshark/tcpdump 抓包与空口分析，方法以 固件 BLE GATT 服务实现 为主线，先固定 种子 5385 示例：帧长 113 B、CRC16=0xCC39、RSSI -90 dBm、退避 1 s、输入约 1505 token/输出约 225 token（示例单价折算 USD 0.000721）。（记录 S5369-3873/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S5369-3873/2）

围绕 D15-inplace-002，MTU 为 23 时发送超长包；该条对应记录编号 S5369-3873。 在 D15-inplace-002 的核查（编号 S5369-3873）中，notify 100 次收到 ≥99。 现场核对项（D15-inplace-002）：定义 GATT 服务表与回调，同时保留 S5369-3873 的原始输出。

在 Wireshark/tcpdump 抓包与空口分析 任务里，生成初始化/广播/连接/断开代码，随后用 D15-inplace-002/S5369-3873 的记录对照预期。 面向 Wireshark/tcpdump 抓包与空口分析 的交叉验证：GATT 服务/特性 UUID 与权限（read/write/notify）在表里集中定义，长度/句柄与实现一致。（D15-inplace-002），与 S5369-3873 对应的日志/抓包时间窗一并归档（D15-inplace-002）。 对 D15-inplace-002 的预算口径（S5369-3873）：输入 1505 token、输出 225 token、折算 USD 0.000721；伴随 0xCC39/113 B/-90 dBm/1 s 的复算参数（补充：见「原理图审查与 EMC 基础」）。

风险前置检查：特征长度声明与实现不一致；同时避免 断开后未重新广播。两项都要写成失败注入或回归用例（补充：见「原理图审查与 EMC 基础」）。（记录 S5369-3873/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S5369-3873/4）

本页证据要求写明：连接参数满足 timeout >(1+latency)×interval×2，断开后清理状态并重新广播。（D15-inplace-002），并据此记录 S5369-3873。 从风险控制角度，tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D15-inplace-002）；在 D15-inplace-002 中把它写成失败注入或回归用例（S5369-3873）。 在 D15-inplace-002 的证据表中补一行：802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D15-inplace-002）（编号 S5369-3873）。 对 D15-inplace-002 的预算口径（S5369-3873）：输入 1505 token、输出 225 token、折算 USD 0.000721；伴随 0xCC39/113 B/-90 dBm/1 s 的复算参数（补充：见「原理图审查与 EMC 基础」）。

面向 Wireshark/tcpdump 抓包与空口分析 的「原理图审查与 EMC 基础」（D15-inplace-002）：先列 固件 BLE GATT 服务实现 的输入/输出与判定阈值，再运行 `btmon -w ble.btsnoop` 对照结果。（记录 S5369-3873/5） 编号 S5369-3873（D15-inplace-002）的算例条件：CRC16=0xCC39，帧长 113 B，信号 -90 dBm，重试退避 1 s，预算 1505+225 token（USD 0.000721）。 完成后把本页 D15-inplace-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S5369-3873/6）

在 D15-inplace-002 的核查（编号 S5369-3873）中，设计并审查 BLE GATT 服务表、连接参数与通知/写入处理：本页采用 Wireshark/tcpdump 抓包与空口分析 作为落地对象，示例值均标注条件（D15-inplace-002）。 结合 固件 BLE GATT 服务实现，snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式；若与预期不符，按 S5369-3873 回到原始证据定位（D15-inplace-002）。 工作底稿里应保留这一条：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s（D15-inplace-002 / S5369-3873）。

### 方法要点（8 条）（D15-inplace-002）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `btmon -w ble.btsnoop` 的退出码/摘要，再决定是否修改配置或代码。 记录 D15-inplace-002：对象 Wireshark/tcpdump 抓包与空口分析，方法 固件 BLE GATT 服务实现，验收命令 `btmon -w ble.btsnoop`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。 本页输入标识 fw-ble-gatt，来源锚点 tcpdump 手册页，算例/预算 种子 5385 示例：帧长 113 B、CRC16=0xCC39、RSSI -90 dBm、退避 1 s、输入约 1505 token/输出约 225 token（示例单价折算 USD 0.000721）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 5385 示例：帧长 113 B、CRC16=0xCC39、RSSI -90 dBm、退避 1 s、输入约 1505 token/输出约 225 token（示例单价折算 USD 0.000721） 仅用于说明计算口径。 核验口径 D15-inplace-002：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `btmon -w ble.btsnoop` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D15-inplace-002：先执行 `btmon -w ble.btsnoop` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D15-inplace-002）：GATT 表声明一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D15-inplace-002）：特征长度声明与实现不一致；次级风险 断开后未重新广播。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D15-inplace-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D15-inplace-002）：下次重跑 `btmon -w ble.btsnoop`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D15-inplace-002）

以下命令按 Wireshark/tcpdump 抓包与空口分析 与 固件 BLE GATT 服务实现 的路径改写后执行，输出与版本需保存到证据目录（记录 D15-inplace-002）（补充：见「原理图审查与 EMC 基础」）。

```bash
btmon -w ble.btsnoop
bluetoothctl  # connect; gatt.list-attributes
west build -b nrf52840dk_nrf52840 && west flash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 5385 示例：帧长 113 B、CRC16=0xCC39、RSSI -90 dBm、退避 1 s、输入约 1505 token/输出约 225 token（示例单价折算 USD 0.000721）
sha256sum evidence_D15-inplace-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-inplace-002）

```json
{
  "topic": "fw-ble-gatt",
  "domain": "packet-capture",
  "steps": [
    "定义 GATT 服务表与回调。",
    "生成初始化/广播/连接/断开代码。"
  ],
  "checks": [
    "GATT 表声明一致",
    "连接 10 min 稳定",
    "notify 100 次收到 ≥99"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D15-inplace-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「原理图审查与 EMC 基础」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「原理图审查与 EMC 基础」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「原理图审查与 EMC 基础」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「原理图审查与 EMC 基础」核对：GATT 表声明一致 | 是否满足「GATT 表声明一致」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D15-inplace-002） |
| 检查维度 5 | 「原理图审查与 EMC 基础」核对：连接 10 min 稳定 | 是否满足「连接 10 min 稳定」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D15-inplace-002） |

## 成本与时间口径（D15-inplace-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1505 token / 输出约 225 token | 按示例单价折算 USD 0.000721；种子 5385 示例：帧长 113 B、CRC16=0xCC39、RSSI -90 dBm、退避 1 s、输入约 1505 token/输出约 225 token（示例单价折算 USD 0.000721） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -90 dBm，帧长 113 B，CRC16=0xCC39 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-inplace-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 失败样例与纠正（D15-inplace-002）

- **误区 1：** 把「特征长度声明与实现不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-inplace-002）。 纠正：断开后未重新广播（记录 D15-inplace-002）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页 的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析 匹配（D15-inplace-002）。 纠正：通知在回调中直接阻塞（记录 D15-inplace-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 断开后未重新广播，必须保留失败输出与 diff（D15-inplace-002）。 纠正：MTU 为 23 时发送超长包（记录 D15-inplace-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5385 示例：帧长 113 B、CRC16=0xCC39、RSSI -90 dBm、退避 1 s、输入约 1505 token/输出约 225 token（示例单价折算 USD 0.000721） 仅作口径说明，上板需仪器与环境记录（D15-inplace-002）。 纠正：未切换到 monitor mode 或信道不匹配（记录 D15-inplace-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-inplace-002）。 纠正：过滤表达式把关键握手过滤掉（记录 D15-inplace-002）。

### 放行检查（D15-inplace-002）

- [ ] GATT 表声明一致（D15-inplace-002）
- [ ] 连接 10 min 稳定（D15-inplace-002）
- [ ] notify 100 次收到 ≥99（D15-inplace-002）
- [ ] 断开重连 100 次正常（D15-inplace-002）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D15-inplace-002）
- [ ] 关键握手/重连序列完整呈现（D15-inplace-002）
- [ ] 已保存 `btmon -w ble.btsnoop` 的原始输出、退出码与版本/日期（2026-12-16）（D15-inplace-002）
- [ ] 已核对 tcpdump 手册页 的适用版本/章节并标注来源（D15-inplace-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-inplace-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-inplace-002）

### 相关条目（D15-inplace-002）

- R05 对应新增页：[r05-002-fw-ble-gatt.md](r05-002-fw-ble-gatt.md)
- 同模块关联：[r01-007-uart-logic-analyzer-oscilloscope.md](r01-007-uart-logic-analyzer-oscilloscope.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

### 来源与口径核对（D15-inplace-002）

以下来源用于「原理图审查与 EMC 基础」R05 原位补充的口径核对（记录 D15-inplace-002），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-inplace-002）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-inplace-002）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-inplace-002）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-inplace-002）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-inplace-002）
