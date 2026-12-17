---
category: hardware
description: Wi-Fi 抓包与空口分析的量产校准与测试点：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-035）。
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
- topic/wifi
- wifi
- topic/network
- network
- platform/bench
- new
title: Wi-Fi 抓包与空口分析：量产校准与测试点（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 抓包与空口分析：量产校准与测试点（弱网）

> 本页速览：围绕 **Wi-Fi 抓包与空口分析** 的 **量产校准与测试点**，以记录号 R05-HW-09-035 固定 HW-09 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：Wi-Fi 抓包与空口分析的量产校准与测试点（R05-HW-09-035）

从工程判定看，Wi-Fi 抓包与空口分析 的 量产校准与测试点 在 R05-HW-09-035 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。开始 Wi-Fi 抓包与空口分析 的 量产校准与测试点 之前，R05-HW-09-035 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-09-035 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-09-035；对象：Wi-Fi 抓包与空口分析（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：监听模式网卡 + Wireshark 过滤 wlan.fc.type_subtype==0x08，查看 beacon 间隔、重传位、RSSI 与 Data Rate。
- 目标模式：弱网；主参考：无线/网络测量台架。
- 核心判据：TP3/GND 电平/波形、SPECTRUM_CENTER 读回与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-HW-09-035）。

下表把 R05-HW-09-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 抓包与空口分析（HW-09）：监听模式网卡 + Wireshark 过滤 wlan.fc.type_subtype==0x08，查看 beacon 间隔、重传位、RSSI 与 Data Rate |
| F2 关键条件 | SSID LabNet-923、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPECTRUM_CENTER 与 SNIFFER_CH；接口调用 spectrum_peak_hold() / wifi_throughput_test() |
| F4 引脚/通道 | TP3/GND；中断/事件 sniffer 时间戳 |
| F5 异常与边界 | 吞吐低于 10 Mbps；EVM 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-035 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 抓包与空口分析的量产校准与测试点实测与复核

为了让第二个人复现 R05-HW-09-035，每次调整只改一个变量，并保存调整前后 TP3/GND 波形、SPECTRUM_CENTER 读回与串口/抓包日志。R05-HW-09-035 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Wi-Fi 抓包与空口分析 的期望值来自 F6 公式而非经验估计。

R05-HW-09-035 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥33.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 吞吐低于 10 Mbps | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-035 的数值口径为 datasheet，在 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP3/GND 与 SNIFFER_CH。

## 知识点 3：Wi-Fi 抓包与空口分析原理与量产校准与测试点机制

在 弱网 场景，R05-HW-09-035 还把 Wi-Fi 抓包与空口分析 的 量产校准与测试点 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 33.8 dB 以上余量。对于 Wi-Fi 抓包与空口分析，R05-HW-09-035 提醒量程与协议参数是两件事：spectrum_peak_hold() 的配置参数需与 TP3/GND 的硬件电平和 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-09-035）：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口（R05-HW-09-035）：Wi-Fi 抓包与空口分析 必须同时核对 TP3/GND、SPECTRUM_CENTER 与 SNIFFER_CH 的实测/读回条件。
- 公式展开（R05-HW-09-035）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

R05-HW-09-035 的公式口径按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-035 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：量产校准与测试点实操：Wi-Fi 抓包与空口分析接线与初始化

R05-HW-09-035 的代码骨架只依赖本平台的 spectrum_peak_hold() 与 wifi_throughput_test()，不混入其他芯片寄存器；移植时替换板级适配即可。R05-HW-09-035 的复现环境固定为 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark，按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 配置后执行 spectrum_peak_hold()，并保存 TP3/GND 与日志。

可复现步骤（R05-HW-09-035）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-035 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP3/GND 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_CENTER、SNIFFER_CH，调用 spectrum_peak_hold() 并立即读回。
4. 以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP3/GND 波形或抓包与 wifi_throughput_test() 输出，按 R05-HW-09-035 记录延迟/吞吐/误差。
5. 注入 吞吐低于 10 Mbps 对应异常，确认 sniffer 时间戳 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-035）。

主代码示例（R05-HW-09-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-035 | Wi-Fi 抓包与空口分析 | 频谱/吞吐台架 | ch 11 | BW 20 MHz
spectrum_peak_mhz=2462
# spectrum_peak_hold() / wifi_throughput_test()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.165.142 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -44.2 dBm，余量 33.8 dB；异常 吞吐低于 10 Mbps
```

配套台架/网络检查命令（R05-HW-09-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-035 台架/网络检查：Wi-Fi 抓包与空口分析 / 量产校准与测试点
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；SPECTRUM_CENTER 读回与写入一致，TP3/GND 电平/波形正常
# 若失败：先查 SNIFFER_CH 状态位、吞吐低于 10 Mbps 与 EVM 超限，再记录 SSID LabNet-923、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-09-035 batch=HW-09 topic=wifi pin=TP3/GND tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


现场记录 R05-HW-09-035：Wi-Fi 抓包与空口分析 的 弱网 版本首次联网即报 吞吐低于 10 Mbps；检查发现 TP3/GND 复用与默认配置冲突、SPECTRUM_CENTER 写入顺序错误；按 wifi_throughput_test() → spectrum_peak_hold() 的顺序修正并复测 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 5：量产校准与测试点最终检查：Wi-Fi 抓包与空口分析

交接 Wi-Fi 抓包与空口分析 的 量产校准与测试点（R05-HW-09-035）需写明 SPECTRUM_CENTER/SNIFFER_CH 的易错位、TP3/GND 复用限制与重连/回滚步骤。维护建议（R05-HW-09-035）：为 Wi-Fi 抓包与空口分析 的 量产校准与测试点 建立月度回归，覆盖 吞吐低于 10 Mbps、EVM 超限 与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 三类回归项。

R05-HW-09-035 交付前逐项勾选：
- [ ] 确认 Wi-Fi 抓包与空口分析 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-035 已归档。
- [ ] 核对 R05-HW-09-035 的 TP3/GND 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_CENTER 与 SNIFFER_CH，确认 spectrum_peak_hold() 调用成功且无 吞吐低于 10 Mbps。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-035 的 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EVM 超限 注入。
- [ ] 保存 R05-HW-09-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-035 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-035）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 抓包与空口分析 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从sniffer 时间戳查Wi-Fi 抓包与空口分析的量产校准与测试点异常

若 Wi-Fi 抓包与空口分析 的 量产校准与测试点 只在带载或远距离失败，R05-HW-09-035 会对比空载与满载、近场与远场的 SPECTRUM_CENTER 读回、RSSI/SNR 与日志差异。R05-HW-09-035 的排错原则是先复现后修复：固定 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，记录 吞吐低于 10 Mbps/EVM 超限 的首次出现时间与前后日志。

R05-HW-09-035 的故障与错误索引：

| 症状/错误线索（R05-HW-09-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP3/GND 复用、时钟/供电、SPECTRUM_CENTER 未使能 | 读回 SPECTRUM_CENTER 与 SNIFFER_CH，量供电 5.0 V | 按初始化顺序修复并回归 |
| 吞吐低于 10 Mbps | 配置错误/天线匹配/远端不可达/证书问题 | 查 sniffer 时间戳 计数、TP3/GND 波形与抓包 | 修正配置、匹配或证书后重试 |
| EVM 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-035 的边界测试覆盖 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 吞吐低于 10 Mbps / EVM 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-035）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 吞吐低于 10 Mbps 与 EVM 超限；修复前后写回复盘表。

## 知识点 7：Wi-Fi 抓包与空口分析的弱网版本差异与兼容

R05-HW-09-035 的选型结论是：Wi-Fi 抓包与空口分析 在 弱网 场景具备 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 的可行路径，但需预留天线、功耗与散热余量。若将 Wi-Fi 抓包与空口分析 用于量产，R05-HW-09-035 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-09-035 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + spectrum_peak_hold() + TP3/GND | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_CENTER、sniffer 时间戳 与 wifi_throughput_test() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-035 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 spectrum_peak_hold() 与 吞吐低于 10 Mbps。

- 兼容提醒（R05-HW-09-035）：核对 TP3/GND 复用、SPECTRUM_CENTER/SNIFFER_CH 位域与 sniffer 时间戳 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-09-035）

以下链接用于把 R05-HW-09-035 中的 Wi-Fi 抓包与空口分析 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ICMP 与网络排错工具：重连退避与超时预算（弱网）](/docs/software/r05-sw03-tcpip-stack/090-mqtt-13-04-retry-timeout)（软件编程 · SW-03）
- [传输线与阻抗阶段：学习目标与先修评估（弱网）](/docs/course/r05-cr05-rf-cert-route/053-wifi-01-01-goals-prereq)（课程路线 · CR-05）
- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：网络协议栈与内存（认证）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-012)（芯片专栏 · CH-02）
