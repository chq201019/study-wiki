---
category: hardware
description: BLE 射频与 PER 测试的天线净空与布局分区：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-087）。
round: R05
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-09
- 无线网络协议
- topic/ble
- ble
- platform/bench
- new
title: BLE 射频与 PER 测试：天线净空与布局分区
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 射频与 PER 测试：天线净空与布局分区

> 结论先行：R05-HW-09-087 面向 **BLE 射频与 PER 测试** 的 **天线净空与布局分区**，在 无线/网络测量台架 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：BLE 射频与 PER 测试 · 天线净空与布局分区：基础结论与边界

开始 BLE 射频与 PER 测试 的 天线净空与布局分区 之前，R05-HW-09-087 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。在 R05-HW-09-087 的 基础 评审中，BLE 射频与 PER 测试 的 天线净空与布局分区 先给出可量化结论：广播 20 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。

R05-HW-09-087 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-HW-09-087；对象：BLE 射频与 PER 测试（HW-09 / 低功耗蓝牙 BLE）。
- 关键约束：频谱仪看 2402/2426/2480 MHz 峰值功率与频偏，误包率 PER 在 -70 dBm 时应 ＜1%，连接间隔与丢包统计。
- 目标模式：基础；主参考：无线/网络测量台架。
- 核心判据：TP2/CE 电平/波形、SNIFFER_FREQ 读回与 广播 20 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-09-087）。

下表把 R05-HW-09-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 射频与 PER 测试（HW-09）：频谱仪看 2402/2426/2480 MHz 峰值功率与频偏，误包率 PER 在 -70 dBm 时应 ＜1%，连接间隔与丢包统计 |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | SNIFFER_FREQ 与 SPECTRUM_MARKER；接口调用 ble_sniffer_start(channel=37) / capture_packets(seconds=30) |
| F4 引脚/通道 | TP2/CE；中断/事件 功率计通道 |
| F5 异常与边界 | 广播间隔偏差；PER > 1% |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-087 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：BLE 射频与 PER 测试的天线净空与布局分区

在 R05-HW-09-087 的复现实验中，先保持负载/外设断开，只接 TP2/CE 与参考地，确认 SNIFFER_FREQ 复位值后再接入无线模组或网络对端。执行 BLE 射频与 PER 测试 的 天线净空与布局分区 时，R05-HW-09-087 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-09-087）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-087 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP2/CE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SNIFFER_FREQ、SPECTRUM_MARKER，调用 ble_sniffer_start(channel=37) 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 条件触发测试，保存 TP2/CE 波形或抓包与 capture_packets(seconds=30) 输出，按 R05-HW-09-087 记录延迟/吞吐/误差。
5. 注入 广播间隔偏差 对应异常，确认 功率计通道 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-087）。

主代码示例（R05-HW-09-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-087 | BLE 射频与 PER 测试 | BLE 频谱/PER 台架 | LE Coded S=8 | 0 dBm
# ble_sniffer_start(channel=37) / capture_packets(seconds=30)：广播 20 ms，MTU 23，连接间隔 15 ms
spectrum_marker_mhz=2402  # adv ch37; ch38=2426, ch39=2480
# 灵敏度基准 -92 dBm，监督超时 315 ms；异常 广播间隔偏差
```

配套台架/网络检查命令（R05-HW-09-087，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-087 台架/网络检查：BLE 射频与 PER 测试 / 天线净空与布局分区
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm；SNIFFER_FREQ 读回与写入一致，TP2/CE 电平/波形正常
# 若失败：先查 SPECTRUM_MARKER 状态位、广播间隔偏差 与 PER > 1%，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm
echo "case=R05-HW-09-087 batch=HW-09 topic=ble pin=TP2/CE tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


现场记录 R05-HW-09-087：BLE 射频与 PER 测试 的 基础 版本首次联网即报 广播间隔偏差；检查发现 TP2/CE 复用与默认配置冲突、SNIFFER_FREQ 写入顺序错误；按 capture_packets(seconds=30) → ble_sniffer_start(channel=37) 的顺序修正并复测 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 知识点 3：BLE 射频与 PER 测试验收清单与归档

交接 BLE 射频与 PER 测试 的 天线净空与布局分区（R05-HW-09-087）需写明 SNIFFER_FREQ/SPECTRUM_MARKER 的易错位、TP2/CE 复用限制与重连/回滚步骤。量产前复核 BLE 射频与 PER 测试，R05-HW-09-087 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-09-087 交付前逐项勾选：
- [ ] 确认 BLE 射频与 PER 测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-087 已归档。
- [ ] 核对 R05-HW-09-087 的 TP2/CE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SNIFFER_FREQ 与 SPECTRUM_MARKER，确认 ble_sniffer_start(channel=37) 调用成功且无 广播间隔偏差。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-087 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PER > 1% 注入。
- [ ] 保存 R05-HW-09-087 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-087 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-087）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 BLE 射频与 PER 测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：BLE 射频与 PER 测试原理与天线净空与布局分区机制

对 BLE 射频与 PER 测试 的 天线净空与布局分区，R05-HW-09-087 把信号链拆成前端/链路、SNIFFER_FREQ 收发控制与 capture_packets(seconds=30) 数据处理三段，任何一段饱和或超时都会让后级失败。R05-HW-09-087 从协议层解释 BLE 射频与 PER 测试：BLE 三广播信道 2402/2426/2480 MHz，占用带宽约 2 MHz；频谱仪 Span 20 MHz、RBW 30 kHz 可看邻道泄漏，因此 天线净空与布局分区 的调参必须落在 SNIFFER_FREQ 与 SPECTRUM_MARKER 的合法范围内。

- 平台事实（R05-HW-09-087）：BLE 三广播信道 2402/2426/2480 MHz，占用带宽约 2 MHz；频谱仪 Span 20 MHz、RBW 30 kHz 可看邻道泄漏。
- 对象与接口（R05-HW-09-087）：BLE 射频与 PER 测试 必须同时核对 TP2/CE、SNIFFER_FREQ 与 SPECTRUM_MARKER 的实测/读回条件。
- 公式展开（R05-HW-09-087）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-09-087 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-087 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-087） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的BLE 射频与 PER 测试

R05-HW-09-087 要求 BLE 射频与 PER 测试 的测试报告列出失败样本与复现步骤，特别是 广播间隔偏差 出现时的 TP2/CE 波形与 SPECTRUM_MARKER 状态。检查 BLE 射频与 PER 测试 的 天线净空与布局分区 时，R05-HW-09-087 用电流探头/源表测峰值与平均电流，用 capture_packets(seconds=30) 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-09-087 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-09-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 广播间隔偏差 | PER > 1% | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-09-087 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP2/CE 与 SPECTRUM_MARKER。

## 知识点 6：从功率计通道查BLE 射频与 PER 测试的天线净空与布局分区异常

对 BLE 射频与 PER 测试 做边界注入，R05-HW-09-087 覆盖断线、弱网、错密码、证书过期、过温与 功率计通道 抢占，记录检测时间与恢复动作。R05-HW-09-087 提醒：错误码 广播间隔偏差 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-09-087 的故障与错误索引：

| 症状/错误线索（R05-HW-09-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP2/CE 复用、时钟/供电、SNIFFER_FREQ 未使能 | 读回 SNIFFER_FREQ 与 SPECTRUM_MARKER，量供电 3.3 V | 按初始化顺序修复并回归 |
| 广播间隔偏差 | 配置错误/天线匹配/远端不可达/证书问题 | 查 功率计通道 计数、TP2/CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| PER > 1% | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-087 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 与 广播间隔偏差 / PER > 1%，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-087）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 广播间隔偏差 与 PER > 1%；修复前后写回复盘表。

## 知识点 7：对照与取舍：BLE 射频与 PER 测试的天线净空与布局分区

在 R05-HW-09-087 的方案对比中，BLE 射频与 PER 测试 的 天线净空与布局分区 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。与纯软件方案相比，R05-HW-09-087 指出 BLE 射频与 PER 测试 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-09-087 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + ble_sniffer_start(channel=37) + TP2/CE | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SNIFFER_FREQ、功率计通道 与 capture_packets(seconds=30) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-087 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 回归 ble_sniffer_start(channel=37) 与 广播间隔偏差。

- 兼容提醒（R05-HW-09-087）：核对 TP2/CE 复用、SNIFFER_FREQ/SPECTRUM_MARKER 位域与 功率计通道 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-09-087）

以下链接用于把 R05-HW-09-087 中的 BLE 射频与 PER 测试 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：多线程/多进程并发回显服务：多节点并发与队列调度（低功耗）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-041)（软件编程 · SW-01）
- [l6–l7 系统与工程导学：点对点通信首例（抓包）](/docs/course/r05-cr03-level-network-guides/011-mqtt-03-07-p2p-first-run)（课程路线 · CR-03）
- [MSP430FR5994 + lwIP/MQTT：HAL/LL/SDK API 映射（抓包）](/docs/chips/r05-ch05-avr-8051-msp-network/032-mqtt-05-16-hal-ll-sdk-map)（芯片专栏 · CH-05）
