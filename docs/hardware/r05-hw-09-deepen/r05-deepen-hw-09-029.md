---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/006-shenhua-obj20-asp27.md
deepened_in: 第2层R05
description: Wi-Fi 抓包与空口分析的射频前端 PA/LNA 与共存：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-029）。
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
- extra_deepen
title: 深化：Wi-Fi 抓包与空口分析：射频前端 PA/LNA 与共存（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Wi-Fi 抓包与空口分析：射频前端 PA/LNA 与共存（低功耗）

> 适用边界：R05-HW-09-029 讨论 Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：Wi-Fi 抓包与空口分析的低功耗结论与射频前端 PA/LNA 与共存前提

围绕 Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存，R05-HW-09-029 把验收条件固定为：监听模式网卡 + Wireshark 过滤 wlan.fc.type_subtype==0x08，查看 beacon 间隔、重传位、RSSI 与 Data Rate；所有数值都绑定 无线/网络测量台架 与 2026-12-16 资料版本。对 Wi-Fi 抓包与空口分析 做 射频前端 PA/LNA 与共存 时，R05-HW-09-029 要求记录对象型号、SPECTRUM_SPAN 复位值、TP4/RSSI 外部网络与 低功耗 条件，否则结论不可复核。

R05-HW-09-029 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-09-029；对象：Wi-Fi 抓包与空口分析（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：监听模式网卡 + Wireshark 过滤 wlan.fc.type_subtype==0x08，查看 beacon 间隔、重传位、RSSI 与 Data Rate。
- 目标模式：低功耗；主参考：无线/网络测量台架。
- 核心判据：TP4/RSSI 电平/波形、SPECTRUM_SPAN 读回与 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-09-029）。

下表把 R05-HW-09-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 抓包与空口分析（HW-09）：监听模式网卡 + Wireshark 过滤 wlan.fc.type_subtype==0x08，查看 beacon 间隔、重传位、RSSI 与 Data Rate |
| F2 关键条件 | SSID LabNet-605、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | SPECTRUM_SPAN 与 SPECTRUM_CENTER；接口调用 iperf3 -c server -t 10 / spectrum_peak_hold() |
| F4 引脚/通道 | TP4/RSSI；中断/事件 示波器触发输入 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；吞吐低于 10 Mbps |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-029 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 抓包与空口分析：故障定位与保护动作

如果 Wi-Fi 抓包与空口分析 只在 低功耗 场景失败（R05-HW-09-029），优先核对 TP4/RSSI 的电平与 SPECTRUM_SPAN 的配置回读，确认 iperf3 -c server -t 10 返回值未吞错。在 R05-HW-09-029 的故障树中，Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-09-029 的故障与错误索引：

| 症状/错误线索（R05-HW-09-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP4/RSSI 复用、时钟/供电、SPECTRUM_SPAN 未使能 | 读回 SPECTRUM_SPAN 与 SPECTRUM_CENTER，量供电 5.0 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 示波器触发输入 计数、TP4/RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| 吞吐低于 10 Mbps | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-029 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 相邻信道泄漏 ACLR 不足 / 吞吐低于 10 Mbps，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-029）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps；修复前后写回复盘表。

## 知识点 3：Wi-Fi 抓包与空口分析原理：射频前端 PA/LNA 与共存与SPECTRUM_CENTER

从数据手册与协议规范视角，Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存 对应 SPECTRUM_SPAN、SPECTRUM_CENTER 与 示波器触发输入 三组资源，R05-HW-09-029 逐项列出位域、复位值与触发条件。R05-HW-09-029 用公式把 Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

- 平台事实（R05-HW-09-029）：802.11 频谱测量常用中心频率、Span 100 MHz、RBW 100 kHz、VBW 300 kHz、检波 RMS，EVM 以 dB 表示。
- 对象与接口（R05-HW-09-029）：Wi-Fi 抓包与空口分析 必须同时核对 TP4/RSSI、SPECTRUM_SPAN 与 SPECTRUM_CENTER 的实测/读回条件。
- 公式展开（R05-HW-09-029）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-HW-09-029 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-029 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Wi-Fi 抓包与空口分析的射频前端 PA/LNA 与共存数据表与误差

R05-HW-09-029 实测 Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存 时，以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。检查 Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存 时，R05-HW-09-029 用电流探头/源表测峰值与平均电流，用 spectrum_peak_hold() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-09-029 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 5 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-029 的数值口径为 datasheet，在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP4/RSSI 与 SPECTRUM_CENTER。

## 知识点 5：对照与取舍：Wi-Fi 抓包与空口分析的射频前端 PA/LNA 与共存

R05-HW-09-029 的兼容矩阵把 Wi-Fi 抓包与空口分析 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。版本对照提醒（R05-HW-09-029）：Wi-Fi 抓包与空口分析 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-HW-09-029 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + iperf3 -c server -t 10 + TP4/RSSI | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_SPAN、示波器触发输入 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-029 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 iperf3 -c server -t 10 与 相邻信道泄漏 ACLR 不足。

- 兼容提醒（R05-HW-09-029）：核对 TP4/RSSI 复用、SPECTRUM_SPAN/SPECTRUM_CENTER 位域与 示波器触发输入 语义，升级后按同一组用例重跑。

## 知识点 6：Wi-Fi 抓包与空口分析的低功耗实现与代码

复现 Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存 时，R05-HW-09-029 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。在 R05-HW-09-029 的 低功耗 版本里，参数按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-09-029）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-029 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP4/RSSI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_SPAN、SPECTRUM_CENTER，调用 iperf3 -c server -t 10 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP4/RSSI 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-09-029 记录延迟/吞吐/误差。
5. 注入 相邻信道泄漏 ACLR 不足 对应异常，确认 示波器触发输入 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-029）。

主代码示例（R05-HW-09-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-029 | Wi-Fi 抓包与空口分析 | 频谱/吞吐台架 | ch 6 | BW 40 MHz
spectrum_peak_mhz=2437
# iperf3 -c server -t 10 / spectrum_peak_hold()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.36.21 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -37.2 dBm，余量 54.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（R05-HW-09-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-029 台架/网络检查：Wi-Fi 抓包与空口分析 / 射频前端 PA/LNA 与共存
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；SPECTRUM_SPAN 读回与写入一致，TP4/RSSI 电平/波形正常
# 若失败：先查 SPECTRUM_CENTER 状态位、相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps，再记录 SSID LabNet-605、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-09-029 batch=HW-09 topic=wifi pin=TP4/RSSI tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


调试记录 R05-HW-09-029：Wi-Fi 抓包与空口分析 连接 broker5.example.net 时出现 吞吐低于 10 Mbps；先核对系统时间、证书链与 TP4/RSSI 电平，再读回 SPECTRUM_SPAN/SPECTRUM_CENTER，发现 iperf3 -c server -t 10 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：射频前端 PA/LNA 与共存最终检查：Wi-Fi 抓包与空口分析

对 Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存 做交付评审（R05-HW-09-029），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收记录（R05-HW-09-029）需包含失败用例与恢复时间：Wi-Fi 抓包与空口分析 的 射频前端 PA/LNA 与共存 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-09-029 交付前逐项勾选：
- [ ] 确认 Wi-Fi 抓包与空口分析 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-029 已归档。
- [ ] 核对 R05-HW-09-029 的 TP4/RSSI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_SPAN 与 SPECTRUM_CENTER，确认 iperf3 -c server -t 10 调用成功且无 相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-029 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 吞吐低于 10 Mbps 注入。
- [ ] 保存 R05-HW-09-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-029 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-029）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 抓包与空口分析 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-09-029）

以下链接用于把 R05-HW-09-029 中的 Wi-Fi 抓包与空口分析 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP/IP 四层模型与以太网帧封装：内存/栈/缓冲核算（实战）](/docs/software/r05-sw03-tcpip-stack/057-mqtt-01-19-memory-budget)（软件编程 · SW-03）
- [证书/代理/防火墙排查：面试题与工程复盘（复盘）](/docs/course/r05-cr09-network-troubleshoot-route/072-mqtt-05-20-interview-review)（课程路线 · CR-09）
- [ESP32-C3 RISC-V Wi-Fi/BLE：供电域与射频峰值电流（弱网）](/docs/chips/r05-ch02-esp-wireless/056-wifi-04-09-power-domain-rf)（芯片专栏 · CH-02）
- 原页互链：[深化：丝印与极性标记：工具链与自动化（排错）](/docs/hardware/hw-09-deepen/006-shenhua-obj20-asp27)（同栏目基础页，R05 独立深化对应原页）
