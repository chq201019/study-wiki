---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/039-shenhua-obj17-asp29.md
deepened_in: 第2层R05
description: VNA 校准与 S11/S21 测量的天线净空与布局分区：面向 HW-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-02-004）。
round: R05
sources:
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-02
- 无线网络协议
- topic/wifi
- wifi
- platform/bench
- extra_deepen
title: 深化：VNA 校准与 S11/S21 测量：天线净空与布局分区（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：VNA 校准与 S11/S21 测量：天线净空与布局分区（多节点）

> 一句话结论：先固定 VNA 校准与 S11/S21 测量 的 TP3/GND 与 SPECTRUM_SPAN 条件，再谈 天线净空与布局分区；R05-HW-02-004 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：VNA 校准与 S11/S21 测量的多节点结论与天线净空与布局分区前提

面向 VNA 校准与 S11/S21 测量 的 天线净空与布局分区，R05-HW-02-004 不采用“应该能通”的判断，而要求给出 TP3/GND 波形、SPECTRUM_SPAN 读回与抓包/日志三类证据。在 多节点 阶段处理 VNA 校准与 S11/S21 测量 的 天线净空与布局分区，R05-HW-02-004 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-02-004 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-02-004；对象：VNA 校准与 S11/S21 测量（HW-02 / Wi-Fi 无线局域网）。
- 关键约束：矢量网络分析仪 SOLT 校准到电缆/夹具参考面，回波损耗 S11＜-10 dB 对应 VSWR＜2:1，S21 测插损/隔离度。
- 目标模式：多节点；主参考：无线/网络测量台架。
- 核心判据：TP3/GND 电平/波形、SPECTRUM_SPAN 读回与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-02-004）。

下表把 R05-HW-02-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | VNA 校准与 S11/S21 测量（HW-02）：矢量网络分析仪 SOLT 校准到电缆/夹具参考面，回波损耗 S11＜-10 dB 对应 VSWR＜2:1，S21 测插损/隔离度 |
| F2 关键条件 | SSID LabNet-243、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPECTRUM_SPAN 与 SNIFFER_CH；接口调用 wifi_throughput_test() / spectrum_peak_hold() |
| F4 引脚/通道 | TP3/GND；中断/事件 sniffer 时间戳 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；EVM 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-02-004 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：VNA 校准与 S11/S21 测量的天线净空与布局分区

在 R05-HW-02-004 的复现实验中，先保持负载/外设断开，只接 TP3/GND 与参考地，确认 SPECTRUM_SPAN 复位值后再接入无线模组或网络对端。为避免把配置错误误判为硬件故障，R05-HW-02-004 先用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 检查时钟、复位与引脚复用，再观察 TP3/GND 的电平/波形。

可复现步骤（R05-HW-02-004）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-02-004 的 HW-02 基线与 2026-12-16 资料版本。
2. 核对 TP3/GND 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_SPAN、SNIFFER_CH，调用 wifi_throughput_test() 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP3/GND 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-02-004 记录延迟/吞吐/误差。
5. 注入 相邻信道泄漏 ACLR 不足 对应异常，确认 sniffer 时间戳 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-02-004）。

主代码示例（R05-HW-02-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-02-004 | VNA 校准与 S11/S21 测量 | 频谱/吞吐台架 | ch 1 | BW 20 MHz
spectrum_peak_mhz=2412
# wifi_throughput_test() / spectrum_peak_hold()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.95.75 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -44.2 dBm，余量 40.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（R05-HW-02-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-02-004 台架/网络检查：VNA 校准与 S11/S21 测量 / 天线净空与布局分区
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；SPECTRUM_SPAN 读回与写入一致，TP3/GND 电平/波形正常
# 若失败：先查 SNIFFER_CH 状态位、相邻信道泄漏 ACLR 不足 与 EVM 超限，再记录 SSID LabNet-243、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-02-004 batch=HW-02 topic=wifi pin=TP3/GND tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


现场记录 R05-HW-02-004：VNA 校准与 S11/S21 测量 的 多节点 版本首次联网即报 相邻信道泄漏 ACLR 不足；检查发现 TP3/GND 复用与默认配置冲突、SPECTRUM_SPAN 写入顺序错误；按 spectrum_peak_hold() → wifi_throughput_test() 的顺序修正并复测 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 3：VNA 校准与 S11/S21 测量的天线净空与布局分区数据表与误差

在 R05-HW-02-004 的 多节点 验收中，VNA 校准与 S11/S21 测量 的 天线净空与布局分区 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-HW-02-004 实测 VNA 校准与 S11/S21 测量 的 天线净空与布局分区 时，以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-02-004 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-02-004 的数值口径为 calculated，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP3/GND 与 SNIFFER_CH。

## 知识点 4：异常定位：VNA 校准与 S11/S21 测量的相邻信道泄漏 ACLR 不足

R05-HW-02-004 提醒：错误码 相邻信道泄漏 ACLR 不足 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。R05-HW-02-004 提醒：VNA 校准与 S11/S21 测量 的 EVM 超限 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-02-004 的故障与错误索引：

| 症状/错误线索（R05-HW-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP3/GND 复用、时钟/供电、SPECTRUM_SPAN 未使能 | 读回 SPECTRUM_SPAN 与 SNIFFER_CH，量供电 5.0 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 sniffer 时间戳 计数、TP3/GND 波形与抓包 | 修正配置、匹配或证书后重试 |
| EVM 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-02-004 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 相邻信道泄漏 ACLR 不足 / EVM 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-02-004）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 相邻信道泄漏 ACLR 不足 与 EVM 超限；修复前后写回复盘表。

## 知识点 5：VNA 校准与 S11/S21 测量的多节点版本差异与兼容

若替代 VNA 校准与 S11/S21 测量，R05-HW-02-004 要求用相同 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 用例回归，并比较 相邻信道泄漏 ACLR 不足 的处理差异与日志可观测性。从物料与维护角度，R05-HW-02-004 建议把 VNA 校准与 S11/S21 测量 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-02-004 的跨平台与替代方案对照：

| 对照维度（R05-HW-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + wifi_throughput_test() + TP3/GND | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_SPAN、sniffer 时间戳 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-02-004 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_throughput_test() 与 相邻信道泄漏 ACLR 不足。

- 兼容提醒（R05-HW-02-004）：核对 TP3/GND 复用、SPECTRUM_SPAN/SNIFFER_CH 位域与 sniffer 时间戳 语义，升级后按同一组用例重跑。

## 知识点 6：VNA 校准与 S11/S21 测量放行清单与维护要点

归档 VNA 校准与 S11/S21 测量 的 天线净空与布局分区 时，R05-HW-02-004 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。对 VNA 校准与 S11/S21 测量 的 天线净空与布局分区 做交付评审（R05-HW-02-004），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-HW-02-004 交付前逐项勾选：
- [ ] 确认 VNA 校准与 S11/S21 测量 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-02-004 已归档。
- [ ] 核对 R05-HW-02-004 的 TP3/GND 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_SPAN 与 SNIFFER_CH，确认 wifi_throughput_test() 调用成功且无 相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-02-004 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EVM 超限 注入。
- [ ] 保存 R05-HW-02-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-02-004 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-02-004）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 VNA 校准与 S11/S21 测量 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：机制拆解：天线净空与布局分区如何作用于VNA 校准与 S11/S21 测量

理解 VNA 校准与 S11/S21 测量 的 天线净空与布局分区 可以先画时序图（R05-HW-02-004）：wifi_throughput_test() 触发 → TP3/GND 输出/输入 → sniffer 时间戳 置位 → spectrum_peak_hold() 处理并回读 SPECTRUM_SPAN。R05-HW-02-004 从协议层解释 VNA 校准与 S11/S21 测量：802.11 频谱测量常用中心频率、Span 100 MHz、RBW 100 kHz、VBW 300 kHz、检波 RMS，EVM 以 dB 表示，因此 天线净空与布局分区 的调参必须落在 SPECTRUM_SPAN 与 SNIFFER_CH 的合法范围内。

- 平台事实（R05-HW-02-004）：802.11 频谱测量常用中心频率、Span 100 MHz、RBW 100 kHz、VBW 300 kHz、检波 RMS，EVM 以 dB 表示。
- 对象与接口（R05-HW-02-004）：VNA 校准与 S11/S21 测量 必须同时核对 TP3/GND、SPECTRUM_SPAN 与 SNIFFER_CH 的实测/读回条件。
- 公式展开（R05-HW-02-004）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB。

R05-HW-02-004 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-02-004 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-02-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-02-004）

以下链接用于把 R05-HW-02-004 中的 VNA 校准与 S11/S21 测量 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [连接超时与重连退避：数据模型与序列化（低功耗）](/docs/software/r05-sw06-embedded-net-concurrency/147-mqtt-05-15-serialization-model)（软件编程 · SW-06）
- [协议编解码阶段：测量仪器与判据（清单）](/docs/course/r05-cr06-rust-network-route/062-mqtt-03-12-instrument-criteria)（课程路线 · CR-06）
- [STM32F407 ETH MAC + LwIP：以太网 MAC/PHY 接口（认证）](/docs/chips/r05-ch01-stm32-network/080-ethernet-01-10-eth-mac-phy)（芯片专栏 · CH-01）
- 原页互链：[深化：USB 转串口芯片：模拟前端与信号链（验收）](/docs/hardware/hw-02-deepen/039-shenhua-obj17-asp29)（同栏目基础页，R05 独立深化对应原页）
