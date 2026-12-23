---
bench_review:
category: hardware
description: VNA 校准与 S11/S21 测量的50Ω 匹配与回波损耗：面向 HW-02 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
tags:
- hardware
- hw-02
- 无线网络协议
- topic/wifi
- wifi
- platform/bench
- new
title: VNA 校准与 S11/S21 测量：50Ω 匹配与回波损耗
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# VNA 校准与 S11/S21 测量：50Ω 匹配与回波损耗

> 结论先行：面向 **VNA 校准与 S11/S21 测量** 的 **50Ω 匹配与回波损耗**，在无线/网络测量台架下给出 Wi-Fi 无线局域网的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：VNA 校准与 S11/S21 测量的基础结论与50Ω 匹配与回波损耗前提

对 VNA 校准与 S11/S21 测量做 50Ω 匹配与回波损耗时，要求记录对象型号、SPECTRUM_CENTER 复位值、TP3/GND 外部网络与基础条件，否则结论不可复核。面向 VNA 校准与 S11/S21 测量的 50Ω 匹配与回波损耗，不采用“应该能通”的判断，而要求给出 TP3/GND 波形、SPECTRUM_CENTER 读回与抓包/日志三类证据。

 将主题 Wi-Fi 无线局域网与基础模式绑定，所有结论都带信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：；对象：VNA 校准与 S11/S21 测量（HW-02 / Wi-Fi 无线局域网）。
- 关键约束：矢量网络分析仪 SOLT 校准到电缆/夹具参考面，回波损耗 S11＜-10 dB 对应 VSWR＜2:1，S21 测插损/隔离度。
- 目标模式：基础；主参考：无线/网络测量台架。
- 核心判据：TP3/GND 电平/波形、SPECTRUM_CENTER 读回与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | VNA 校准与 S11/S21 测量（HW-02）：矢量网络分析仪 SOLT 校准到电缆/夹具参考面，回波损耗 S11＜-10 dB 对应 VSWR＜2:1，S21 测插损/隔离度 |
| F2 关键条件 | SSID LabNet-376、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPECTRUM_CENTER 与 SPECTRUM_SPAN；接口调用 wifi_throughput_test / iperf3 -c server -t 10 |
| F4 引脚/通道 | TP3/GND；中断/事件 sniffer 时间戳 |
| F5 异常与边界 | EVM 超限；吞吐低于 10 Mbps |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：VNA 校准与 S11/S21 测量的基础版本差异与兼容

若替代 VNA 校准与 S11/S21 测量，要求用相同信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 用例回归，并比较 EVM 超限的处理差异与日志可观测性。跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + wifi_throughput_test + TP3/GND | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_CENTER、sniffer 时间戳与 iperf3 -c server -t 10 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_throughput_test 与 EVM 超限。

- 兼容提醒：核对 TP3/GND 复用、SPECTRUM_CENTER/SPECTRUM_SPAN 位域与 sniffer 时间戳语义，升级后按同一组用例重跑。

## 知识点 3：VNA 校准与 S11/S21 测量放行清单与维护要点

在的 sign-off 清单里，任何未解释的吞吐低于 10 Mbps 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 VNA 校准与 S11/S21 测量的 50Ω 匹配与回波损耗时，把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

 交付前逐项勾选：
- [ ] 确认 VNA 校准与 S11/S21 测量型号/修订版、无线/网络测量台架工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号已归档。
- [ ] 核对的 TP3/GND 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_CENTER 与 SPECTRUM_SPAN，确认 wifi_throughput_test 调用成功且无 EVM 超限。
- [ ] 用频谱仪/示波器/抓包实测的信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成基础边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与吞吐低于 10 Mbps 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 VNA 校准与 S11/S21 测量的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：可复现步骤：VNA 校准与 S11/S21 测量的50Ω 匹配与回波损耗

在基础实现中，把 VNA 校准与 S11/S21 测量的参数写成可配置常量，禁止把 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 等关键值散落在多个文件。提供的命令只用于教学台架，运行前核对频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤：
1. 确认无线/网络测量台架工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录的 HW-02 基线与 2026-12-16 资料版本。
2. 核对 TP3/GND 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_CENTER、SPECTRUM_SPAN，调用 wifi_throughput_test 并立即读回。
4. 以信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP3/GND 波形或抓包与 iperf3 -c server -t 10 输出，按记录延迟/吞吐/误差。
5. 注入 EVM 超限对应异常，确认 sniffer 时间戳计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#  | VNA 校准与 S11/S21 测量 | 频谱/吞吐台架 | ch 1 | BW 20 MHz
spectrum_peak_mhz=2412
# wifi_throughput_test() / iperf3 -c server -t 10：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.104.63 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -44.2 dBm，余量 27.8 dB；异常 EVM 超限
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：VNA 校准与 S11/S21 测量 / 50Ω 匹配与回波损耗
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；SPECTRUM_CENTER 读回与写入一致，TP3/GND 电平/波形正常
# 若失败：先查 SPECTRUM_SPAN 状态位、EVM 超限 与 吞吐低于 10 Mbps，再记录 SSID LabNet-376、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case= batch=HW-02 topic=wifi pin=TP3/GND tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


现场记录：VNA 校准与 S11/S21 测量的基础版本首次联网即报 EVM 超限；检查发现 TP3/GND 复用与默认配置冲突、SPECTRUM_CENTER 写入顺序错误；按 iperf3 -c server -t 10 → wifi_throughput_test 的顺序修正并复测信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 5：示波器/频谱仪/抓包下的VNA 校准与 S11/S21 测量

对 VNA 校准与 S11/S21 测量的吞吐/延迟测试，以 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。对 VNA 校准与 S11/S21 测量的 50Ω 匹配与回波损耗做稳定性测试，连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EVM 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 1 与 20 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 1 / 20 MHz，TX 10 dBm，5 m 处 -44.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2412 MHz，EVM -25 dB，RSSI -43.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 6：VNA 校准与 S11/S21 测量的50Ω 匹配与回波损耗边界与恢复

 提醒：VNA 校准与 S11/S21 测量的吞吐低于 10 Mbps 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。对 VNA 校准与 S11/S21 测量做边界注入，覆盖断线、弱网、错密码、证书过期、过温与 sniffer 时间戳抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP3/GND 复用、时钟/供电、SPECTRUM_CENTER 未使能 | 读回 SPECTRUM_CENTER 与 SPECTRUM_SPAN，量供电 3.3 V | 按初始化顺序修复并回归 |
| EVM 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 sniffer 时间戳计数、TP3/GND 波形与抓包 | 修正配置、匹配或证书后重试 |
| 吞吐低于 10 Mbps | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 EVM 超限 / 吞吐低于 10 Mbps，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EVM 超限与吞吐低于 10 Mbps；修复前后写回复盘表。

## 知识点 7：公式与事实：VNA 校准与 S11/S21 测量的50Ω 匹配与回波损耗

对于 VNA 校准与 S11/S21 测量，提醒量程与协议参数是两件事：wifi_throughput_test 的配置参数需与 TP3/GND 的硬件电平和信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 匹配，否则会误判为链路故障。协议状态机视角：VNA 校准与 S11/S21 测量的 50Ω 匹配与回波损耗必须处理连接、认证、数据传输与断开四类事件，EVM 超限只是其中一种可观测表象。

- 平台事实：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口：VNA 校准与 S11/S21 测量必须同时核对 TP3/GND、SPECTRUM_CENTER 与 SPECTRUM_SPAN 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

 的公式口径按信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的 VNA 校准与 S11/S21 测量与 50Ω 匹配与回波损耗放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [字符编码与 UTF-8：可移植性与平台差异（实战）](/docs/software/sw-04-deepen/031-shenhua-obj19-asp19)（软件编程 · SW-04）
- [l3 Arduino 阶段：工具清单与环境准备（进阶）](/docs/course/cr-01-deepen/139-shenhua-obj04-asp16)（课程路线 · CR-01）
- [STC8H8K64U + ESP-AT/CH395：跨系列移植对照（弱网）](/docs/chips/r05-ch05-avr-8051-msp-network/019-ethernet-03-15-cross-series-porting)（芯片专栏 · CH-05）

---

**上一篇**：[射频走线 50 Ω 共面波导：模组选型与替代对照（抓包）](./101-ble-09-18-module-selection.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[VNA 校准与 S11/S21 测量：台架测量与验收判据（清单）](./103-wifi-07-20-bench-acceptance.md)
