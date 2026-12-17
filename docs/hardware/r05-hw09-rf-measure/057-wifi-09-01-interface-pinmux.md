---
category: hardware
description: Wi-Fi 抓包与空口分析的接口与引脚复用映射：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-091）。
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
title: Wi-Fi 抓包与空口分析：接口与引脚复用映射（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 抓包与空口分析：接口与引脚复用映射（验收）

> 先看结论：Wi-Fi 抓包与空口分析 在 验收 场景下做 接口与引脚复用映射，关键不是单次 ping 或读数，而是 SPECTRUM_SPAN、TP3/GND 与 示波器触发输入 三者同时可复现（R05-HW-09-091）。

## 知识点 1：Wi-Fi 抓包与空口分析的接口与引脚复用映射：验收适用条件

围绕 Wi-Fi 抓包与空口分析 的 接口与引脚复用映射，R05-HW-09-091 把验收条件固定为：监听模式网卡 + Wireshark 过滤 wlan.fc.type_subtype==0x08，查看 beacon 间隔、重传位、RSSI 与 Data Rate；所有数值都绑定 无线/网络测量台架 与 2026-12-16 资料版本。R05-HW-09-091 将 Wi-Fi 抓包与空口分析 的 接口与引脚复用映射 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-09-091 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-09-091；对象：Wi-Fi 抓包与空口分析（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：监听模式网卡 + Wireshark 过滤 wlan.fc.type_subtype==0x08，查看 beacon 间隔、重传位、RSSI 与 Data Rate。
- 目标模式：验收；主参考：无线/网络测量台架。
- 核心判据：TP3/GND 电平/波形、SPECTRUM_SPAN 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-09-091）。

下表把 R05-HW-09-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 抓包与空口分析（HW-09）：监听模式网卡 + Wireshark 过滤 wlan.fc.type_subtype==0x08，查看 beacon 间隔、重传位、RSSI 与 Data Rate |
| F2 关键条件 | SSID LabNet-609、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPECTRUM_SPAN 与 SPECTRUM_CENTER；接口调用 wifi_throughput_test() / spectrum_peak_hold() |
| F4 引脚/通道 | TP3/GND；中断/事件 示波器触发输入 |
| F5 异常与边界 | EVM 超限；相邻信道泄漏 ACLR 不足 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-091 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 抓包与空口分析故障树与接口与引脚复用映射错误码

若 Wi-Fi 抓包与空口分析 的 接口与引脚复用映射 只在带载或远距离失败，R05-HW-09-091 会对比空载与满载、近场与远场的 SPECTRUM_SPAN 读回、RSSI/SNR 与日志差异。R05-HW-09-091 提醒：错误码 EVM 超限 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-09-091 的故障与错误索引：

| 症状/错误线索（R05-HW-09-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP3/GND 复用、时钟/供电、SPECTRUM_SPAN 未使能 | 读回 SPECTRUM_SPAN 与 SPECTRUM_CENTER，量供电 1.8 V | 按初始化顺序修复并回归 |
| EVM 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 示波器触发输入 计数、TP3/GND 波形与抓包 | 修正配置、匹配或证书后重试 |
| 相邻信道泄漏 ACLR 不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-091 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 EVM 超限 / 相邻信道泄漏 ACLR 不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-091）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EVM 超限 与 相邻信道泄漏 ACLR 不足；修复前后写回复盘表。

## 知识点 3：Wi-Fi 抓包与空口分析接线、配置与代码

在 R05-HW-09-091 的 验收 流程中，先把 Wi-Fi 抓包与空口分析 降为最小系统：只保留供电、TP3/GND 与串口，确认 SPECTRUM_SPAN 默认值后再加协议栈。R05-HW-09-091 的代码骨架只依赖本平台的 wifi_throughput_test() 与 spectrum_peak_hold()，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-09-091）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-091 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP3/GND 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_SPAN、SPECTRUM_CENTER，调用 wifi_throughput_test() 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP3/GND 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-09-091 记录延迟/吞吐/误差。
5. 注入 EVM 超限 对应异常，确认 示波器触发输入 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-091）。

主代码示例（R05-HW-09-091，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-091 | Wi-Fi 抓包与空口分析 | 频谱/吞吐台架 | ch 1 | BW 20 MHz
spectrum_peak_mhz=2412
# wifi_throughput_test() / spectrum_peak_hold()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.62.23 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -44.2 dBm，余量 45.8 dB；异常 EVM 超限
```

配套台架/网络检查命令（R05-HW-09-091，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-091 台架/网络检查：Wi-Fi 抓包与空口分析 / 接口与引脚复用映射
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；SPECTRUM_SPAN 读回与写入一致，TP3/GND 电平/波形正常
# 若失败：先查 SPECTRUM_CENTER 状态位、EVM 超限 与 相邻信道泄漏 ACLR 不足，再记录 SSID LabNet-609、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-09-091 batch=HW-09 topic=wifi pin=TP3/GND tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


调试记录 R05-HW-09-091：Wi-Fi 抓包与空口分析 连接 broker8.example.net 时出现 相邻信道泄漏 ACLR 不足；先核对系统时间、证书链与 TP3/GND 电平，再读回 SPECTRUM_SPAN/SPECTRUM_CENTER，发现 wifi_throughput_test() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：对照与取舍：Wi-Fi 抓包与空口分析的接口与引脚复用映射

从物料与维护角度，R05-HW-09-091 建议把 Wi-Fi 抓包与空口分析 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-HW-09-091 提醒移植 Wi-Fi 抓包与空口分析 时不要只改引脚：SPECTRUM_SPAN 位域、示波器触发输入 触发条件与 spectrum_peak_hold() 错误码语义都要逐项核对。

R05-HW-09-091 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + wifi_throughput_test() + TP3/GND | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_SPAN、示波器触发输入 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-091 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_throughput_test() 与 EVM 超限。

- 兼容提醒（R05-HW-09-091）：核对 TP3/GND 复用、SPECTRUM_SPAN/SPECTRUM_CENTER 位域与 示波器触发输入 语义，升级后按同一组用例重跑。

## 知识点 5：接口与引脚复用映射背后的射频/协议与SPECTRUM_SPAN

在 无线/网络测量台架 上配置 Wi-Fi 抓包与空口分析，R05-HW-09-091 先通过 wifi_throughput_test() 初始化，再读回 SPECTRUM_SPAN 确认时钟、信道与安全配置真正生效。R05-HW-09-091 指出 Wi-Fi 抓包与空口分析 的 接口与引脚复用映射 的核心折中是功耗、带宽与可靠性：20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 三个指标需同时标定条件。

- 平台事实（R05-HW-09-091）：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口（R05-HW-09-091）：Wi-Fi 抓包与空口分析 必须同时核对 TP3/GND、SPECTRUM_SPAN 与 SPECTRUM_CENTER 的实测/读回条件。
- 公式展开（R05-HW-09-091）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-HW-09-091 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-091 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-091） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Wi-Fi 抓包与空口分析放行清单与维护要点

对 Wi-Fi 抓包与空口分析 的 接口与引脚复用映射 做交付评审（R05-HW-09-091），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。如果 Wi-Fi 抓包与空口分析 涉及射频或安全配置，R05-HW-09-091 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-09-091 交付前逐项勾选：
- [ ] 确认 Wi-Fi 抓包与空口分析 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-091 已归档。
- [ ] 核对 R05-HW-09-091 的 TP3/GND 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_SPAN 与 SPECTRUM_CENTER，确认 wifi_throughput_test() 调用成功且无 EVM 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-091 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 相邻信道泄漏 ACLR 不足 注入。
- [ ] 保存 R05-HW-09-091 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-091 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-091）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 抓包与空口分析 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi 抓包与空口分析的接口与引脚复用映射：期望值、容差与实测位

R05-HW-09-091 实测 Wi-Fi 抓包与空口分析 的 接口与引脚复用映射 时，以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。复核 Wi-Fi 抓包与空口分析 的 接口与引脚复用映射（R05-HW-09-091）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms。

R05-HW-09-091 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EVM 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-091 的数值口径为 datasheet，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP3/GND 与 SPECTRUM_CENTER。

## 交叉链接（R05-HW-09-091）

以下链接用于把 R05-HW-09-091 中的 Wi-Fi 抓包与空口分析 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [WebSocket 帧与心跳：鉴权/ACL 与访问控制（复盘）](/docs/software/r05-sw04-app-protocols/086-mqtt-10-14-auth-acl)（软件编程 · SW-04）
- [网络协议面试题库：验收标准与自测](/docs/course/r05-cr10-network-cert-interview/048-mqtt-02-14-acceptance-selfcheck)（课程路线 · CR-10）
- [STM32F407 ETH MAC + LwIP：HAL/LL/SDK API 映射（清单）](/docs/chips/r05-ch01-stm32-network/047-ethernet-01-16-hal-ll-sdk-map)（芯片专栏 · CH-01）
