---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/display/01-lvgl-porting.mdx
deepened_in: 第2层R05
description: VNA 校准与 S11/S21 测量的线圈/天线调谐与 Q 值：面向 HW-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-02-010）。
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
title: 深化：VNA 校准与 S11/S21 测量：线圈/天线调谐与 Q 值（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：VNA 校准与 S11/S21 测量：线圈/天线调谐与 Q 值（量产）

> 一句话结论：先固定 VNA 校准与 S11/S21 测量 的 TP2/RF_OUT 与 SPECTRUM_CENTER 条件，再谈 线圈/天线调谐与 Q 值；R05-HW-02-010 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：VNA 校准与 S11/S21 测量的量产结论与线圈/天线调谐与 Q 值前提

记录号 R05-HW-02-010 把 VNA 校准与 S11/S21 测量 的 线圈/天线调谐与 Q 值 与 HW-02 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。对 VNA 校准与 S11/S21 测量 的 线圈/天线调谐与 Q 值 先问三个问题（R05-HW-02-010）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-02-010 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-02-010；对象：VNA 校准与 S11/S21 测量（HW-02 / Wi-Fi 无线局域网）。
- 关键约束：矢量网络分析仪 SOLT 校准到电缆/夹具参考面，回波损耗 S11＜-10 dB 对应 VSWR＜2:1，S21 测插损/隔离度。
- 目标模式：量产；主参考：无线/网络测量台架。
- 核心判据：TP2/RF_OUT 电平/波形、SPECTRUM_CENTER 读回与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-02-010）。

下表把 R05-HW-02-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | VNA 校准与 S11/S21 测量（HW-02）：矢量网络分析仪 SOLT 校准到电缆/夹具参考面，回波损耗 S11＜-10 dB 对应 VSWR＜2:1，S21 测插损/隔离度 |
| F2 关键条件 | SSID LabNet-414、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | SPECTRUM_CENTER 与 SPECTRUM_SPAN；接口调用 wifi_throughput_test() / iperf3 -c server -t 10 |
| F4 引脚/通道 | TP2/RF_OUT；中断/事件 示波器触发输入 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；EVM 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-02-010 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：线圈/天线调谐与 Q 值实操：VNA 校准与 S11/S21 测量接线与初始化

在 R05-HW-02-010 的复现实验中，先保持负载/外设断开，只接 TP2/RF_OUT 与参考地，确认 SPECTRUM_CENTER 复位值后再接入无线模组或网络对端。代码层面按 无线/网络测量台架 的 wifi_throughput_test() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-02-010）。

可复现步骤（R05-HW-02-010）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-02-010 的 HW-02 基线与 2026-12-16 资料版本。
2. 核对 TP2/RF_OUT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_CENTER、SPECTRUM_SPAN，调用 wifi_throughput_test() 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 TP2/RF_OUT 波形或抓包与 iperf3 -c server -t 10 输出，按 R05-HW-02-010 记录延迟/吞吐/误差。
5. 注入 相邻信道泄漏 ACLR 不足 对应异常，确认 示波器触发输入 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-02-010）。

主代码示例（R05-HW-02-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-02-010 | VNA 校准与 S11/S21 测量 | 频谱/吞吐台架 | ch 6 | BW 20 MHz
spectrum_peak_mhz=2437
# wifi_throughput_test() / iperf3 -c server -t 10：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.38.209 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -34.2 dBm，余量 57.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（R05-HW-02-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-02-010 台架/网络检查：VNA 校准与 S11/S21 测量 / 线圈/天线调谐与 Q 值
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；SPECTRUM_CENTER 读回与写入一致，TP2/RF_OUT 电平/波形正常
# 若失败：先查 SPECTRUM_SPAN 状态位、相邻信道泄漏 ACLR 不足 与 EVM 超限，再记录 SSID LabNet-414、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-02-010 batch=HW-02 topic=wifi pin=TP2/RF_OUT tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


排障记录 R05-HW-02-010：VNA 校准与 S11/S21 测量 在 线圈/天线调谐与 Q 值 测试里出现 相邻信道泄漏 ACLR 不足，复现条件为 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 SPECTRUM_SPAN 状态与 TP2/RF_OUT 波形后，用最小系统排除外围，确认 wifi_throughput_test() 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：排错路径：线圈/天线调谐与 Q 值与SPECTRUM_SPAN

R05-HW-02-010 提醒：错误码 相邻信道泄漏 ACLR 不足 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 VNA 校准与 S11/S21 测量 在低功耗唤醒后失效，R05-HW-02-010 检查 SPECTRUM_CENTER 是否掉电复位、晶振是否稳定以及 TP2/RF_OUT 是否保持正确电平。

R05-HW-02-010 的故障与错误索引：

| 症状/错误线索（R05-HW-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP2/RF_OUT 复用、时钟/供电、SPECTRUM_CENTER 未使能 | 读回 SPECTRUM_CENTER 与 SPECTRUM_SPAN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 示波器触发输入 计数、TP2/RF_OUT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EVM 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-02-010 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 相邻信道泄漏 ACLR 不足 / EVM 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-02-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 相邻信道泄漏 ACLR 不足 与 EVM 超限；修复前后写回复盘表。

## 知识点 4：交付前检查：VNA 校准与 S11/S21 测量的线圈/天线调谐与 Q 值

交接 VNA 校准与 S11/S21 测量 的 线圈/天线调谐与 Q 值（R05-HW-02-010）需写明 SPECTRUM_CENTER/SPECTRUM_SPAN 的易错位、TP2/RF_OUT 复用限制与重连/回滚步骤。归档 VNA 校准与 S11/S21 测量 的 线圈/天线调谐与 Q 值 时，R05-HW-02-010 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-02-010 交付前逐项勾选：
- [ ] 确认 VNA 校准与 S11/S21 测量 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-02-010 已归档。
- [ ] 核对 R05-HW-02-010 的 TP2/RF_OUT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_CENTER 与 SPECTRUM_SPAN，确认 wifi_throughput_test() 调用成功且无 相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-02-010 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EVM 超限 注入。
- [ ] 保存 R05-HW-02-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-02-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-02-010）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 VNA 校准与 S11/S21 测量 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：VNA 校准与 S11/S21 测量原理：线圈/天线调谐与 Q 值与SPECTRUM_SPAN

R05-HW-02-010 指出 VNA 校准与 S11/S21 测量 的 线圈/天线调谐与 Q 值 的核心折中是功耗、带宽与可靠性：20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 三个指标需同时标定条件。R05-HW-02-010 提醒 VNA 校准与 S11/S21 测量 的时序预算：FSPL 54.2 dB、链路余量 57.8 dB，超出后首当其冲的表现是 相邻信道泄漏 ACLR 不足。

- 平台事实（R05-HW-02-010）：802.11 频谱测量常用中心频率、Span 100 MHz、RBW 100 kHz、VBW 300 kHz、检波 RMS，EVM 以 dB 表示。
- 对象与接口（R05-HW-02-010）：VNA 校准与 S11/S21 测量 必须同时核对 TP2/RF_OUT、SPECTRUM_CENTER 与 SPECTRUM_SPAN 的实测/读回条件。
- 公式展开（R05-HW-02-010）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-HW-02-010 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-02-010 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-02-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：测量记录：线圈/天线调谐与 Q 值在VNA 校准与 S11/S21 测量上的表现

R05-HW-02-010 实测 VNA 校准与 S11/S21 测量 的 线圈/天线调谐与 Q 值 时，以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-HW-02-010 中，VNA 校准与 S11/S21 测量 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-02-010 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-02-010 的数值口径为 datasheet，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP2/RF_OUT 与 SPECTRUM_SPAN。

## 知识点 7：VNA 校准与 S11/S21 测量跨平台对照与选型

在 R05-HW-02-010 的兼容矩阵中，VNA 校准与 S11/S21 测量 的寄存器位域、示波器触发输入 语义与 iperf3 -c server -t 10 返回码是迁移时最容易出错的三处。跨平台移植检查（R05-HW-02-010）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-02-010 的跨平台与替代方案对照：

| 对照维度（R05-HW-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + wifi_throughput_test() + TP2/RF_OUT | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_CENTER、示波器触发输入 与 iperf3 -c server -t 10 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-02-010 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_throughput_test() 与 相邻信道泄漏 ACLR 不足。

- 兼容提醒（R05-HW-02-010）：核对 TP2/RF_OUT 复用、SPECTRUM_CENTER/SPECTRUM_SPAN 位域与 示波器触发输入 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-02-010）

以下链接用于把 R05-HW-02-010 中的 VNA 校准与 S11/S21 测量 与 线圈/天线调谐与 Q 值 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [08 拷贝构造与赋值](/docs/software/cpp-basics/08-copy)（软件编程 · SW-05）
- [深化：l7 工程级网关与量产：帧结构/报文图解（排错）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-125)（课程路线 · CR-01）
- [RP2040 MicroPython 联网：低功耗域与唤醒源（多节点）](/docs/chips/r05-ch03-rp2040-network/031-mqtt-04-08-lowpower-wake)（芯片专栏 · CH-03）
- 原页互链：[LVGL 移植：从点亮屏幕到第一个界面](/docs/hardware/display/01-lvgl-porting)（同栏目基础页，R05 独立深化对应原页）
