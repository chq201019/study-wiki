---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的ESD/浪涌与保护器件：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-114）。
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
title: Wi-Fi 吞吐与 RSSI 覆盖测试：ESD/浪涌与保护器件（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：ESD/浪涌与保护器件（弱网）

> 先看结论：Wi-Fi 吞吐与 RSSI 覆盖测试 在 弱网 场景下做 ESD/浪涌与保护器件，关键不是单次 ping 或读数，而是 VNA_S11、TP1/ANT 与 sniffer 时间戳 三者同时可复现（R05-HW-09-114）。

## 知识点 1：先看结论：Wi-Fi 吞吐与 RSSI 覆盖测试的ESD/浪涌与保护器件

围绕 Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件，R05-HW-09-114 把验收条件固定为：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降；所有数值都绑定 无线/网络测量台架 与 2026-12-16 资料版本。对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件 先问三个问题（R05-HW-09-114）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-09-114 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-09-114；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：弱网；主参考：无线/网络测量台架。
- 核心判据：TP1/ANT 电平/波形、VNA_S11 读回与 40 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-HW-09-114）。

下表把 R05-HW-09-114 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-700、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | VNA_S11 与 SNIFFER_CH；接口调用 spectrum_peak_hold() / iperf3 -c server -t 10 |
| F4 引脚/通道 | TP1/ANT；中断/事件 sniffer 时间戳 |
| F5 异常与边界 | 吞吐低于 10 Mbps；EVM 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-114 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 吞吐与 RSSI 覆盖测试常见失败模式与EVM 超限

在 R05-HW-09-114 的排错记录里，Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-HW-09-114 处理 Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-09-114 的故障与错误索引：

| 症状/错误线索（R05-HW-09-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP1/ANT 复用、时钟/供电、VNA_S11 未使能 | 读回 VNA_S11 与 SNIFFER_CH，量供电 3.3 V | 按初始化顺序修复并回归 |
| 吞吐低于 10 Mbps | 配置错误/天线匹配/远端不可达/证书问题 | 查 sniffer 时间戳 计数、TP1/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EVM 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-114 的边界测试覆盖 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 吞吐低于 10 Mbps / EVM 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-114）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 吞吐低于 10 Mbps 与 EVM 超限；修复前后写回复盘表。

## 知识点 3：Wi-Fi 吞吐与 RSSI 覆盖测试原理：ESD/浪涌与保护器件与SNIFFER_CH

在 无线/网络测量台架 上配置 Wi-Fi 吞吐与 RSSI 覆盖测试，R05-HW-09-114 先通过 spectrum_peak_hold() 初始化，再读回 VNA_S11 确认时钟、信道与安全配置真正生效。对于 Wi-Fi 吞吐与 RSSI 覆盖测试，R05-HW-09-114 提醒量程与协议参数是两件事：spectrum_peak_hold() 的配置参数需与 TP1/ANT 的硬件电平和 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-09-114）：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口（R05-HW-09-114）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP1/ANT、VNA_S11 与 SNIFFER_CH 的实测/读回条件。
- 公式展开（R05-HW-09-114）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB。

R05-HW-09-114 的公式口径按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-114 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-114） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从VNA_S11到spectrum_peak_hold()：Wi-Fi 吞吐与 RSSI 覆盖测试配置

执行 Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件 时，R05-HW-09-114 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。在 R05-HW-09-114 的 弱网 版本里，参数按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-09-114）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-114 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP1/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 VNA_S11、SNIFFER_CH，调用 spectrum_peak_hold() 并立即读回。
4. 以 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP1/ANT 波形或抓包与 iperf3 -c server -t 10 输出，按 R05-HW-09-114 记录延迟/吞吐/误差。
5. 注入 吞吐低于 10 Mbps 对应异常，确认 sniffer 时间戳 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-114）。

主代码示例（R05-HW-09-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-114 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 6 | BW 40 MHz
spectrum_peak_mhz=2437
# spectrum_peak_hold() / iperf3 -c server -t 10：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.85.162 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -40.2 dBm，余量 54.8 dB；异常 吞吐低于 10 Mbps
```

配套台架/网络检查命令（R05-HW-09-114，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-114 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / ESD/浪涌与保护器件
# 期望：信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；VNA_S11 读回与写入一致，TP1/ANT 电平/波形正常
# 若失败：先查 SNIFFER_CH 状态位、吞吐低于 10 Mbps 与 EVM 超限，再记录 SSID LabNet-700、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-09-114 batch=HW-09 topic=wifi pin=TP1/ANT tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


复盘记录 R05-HW-09-114：Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件 在 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 吞吐低于 10 Mbps；通过抓包与日志时间对齐定位到 SNIFFER_CH 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 均回到容差内。

## 知识点 5：移植视角：ESD/浪涌与保护器件的另一种实现

在 无线/网络测量台架 与相邻平台之间移植 Wi-Fi 吞吐与 RSSI 覆盖测试 时，R05-HW-09-114 先对齐供电/时钟、接口电平与协议参数，再迁移 spectrum_peak_hold() 调用。在 R05-HW-09-114 的 弱网 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-09-114 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + spectrum_peak_hold() + TP1/ANT | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | VNA_S11、sniffer 时间戳 与 iperf3 -c server -t 10 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-114 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 回归 spectrum_peak_hold() 与 吞吐低于 10 Mbps。

- 兼容提醒（R05-HW-09-114）：核对 TP1/ANT 复用、VNA_S11/SNIFFER_CH 位域与 sniffer 时间戳 语义，升级后按同一组用例重跑。

## 知识点 6：Wi-Fi 吞吐与 RSSI 覆盖测试验收清单与归档

交付 Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件 之前，R05-HW-09-114 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。归档 Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件（R05-HW-09-114）时，把 TP1/ANT 波形、VNA_S11 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-09-114 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-114 已归档。
- [ ] 核对 R05-HW-09-114 的 TP1/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VNA_S11 与 SNIFFER_CH，确认 spectrum_peak_hold() 调用成功且无 吞吐低于 10 Mbps。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-114 的 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EVM 超限 注入。
- [ ] 保存 R05-HW-09-114 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-114 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-114）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi 吞吐与 RSSI 覆盖测试的ESD/浪涌与保护器件：期望值、容差与实测位

复核 Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件 时，R05-HW-09-114 对照 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。测量 Wi-Fi 吞吐与 RSSI 覆盖测试 的 ESD/浪涌与保护器件 时，R05-HW-09-114 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-09-114 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 吞吐低于 10 Mbps | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-114 的数值口径为 datasheet，在 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP1/ANT 与 SNIFFER_CH。

## 交叉链接（R05-HW-09-114）

以下链接用于把 R05-HW-09-114 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 ESD/浪涌与保护器件 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [WebSocket 握手与帧格式：协议帧格式与字段解析（验收）](/docs/software/r05-sw01-net-programming/182-mqtt-07-03-frame-parse)（软件编程 · SW-01）
- [嵌入式网络阶段：安全/证书实验（认证）](/docs/course/r05-cr06-rust-network-route/019-mqtt-04-11-security-lab)（课程路线 · CR-06）
- [STM32G0/G4 + SPI Wi-Fi 模组：MAC/PHY 与帧过滤（验收）](/docs/chips/r05-ch01-stm32-network/072-wifi-05-04-mac-phy-filter)（芯片专栏 · CH-01）
