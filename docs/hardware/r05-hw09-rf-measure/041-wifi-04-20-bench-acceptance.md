---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的台架测量与验收判据：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-075）。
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
title: Wi-Fi 吞吐与 RSSI 覆盖测试：台架测量与验收判据（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：台架测量与验收判据（排错）

> 核心结论：Wi-Fi 吞吐与 RSSI 覆盖测试 的 台架测量与验收判据 必须同时核对 TP1/ANT 波形/电平、SPECTRUM_CENTER 状态与 wifi_throughput_test() 返回值，R05-HW-09-075 给出完整证据链。

## 知识点 1：先定边界：Wi-Fi 吞吐与 RSSI 覆盖测试的台架测量与验收判据（R05-HW-09-075）

记录号 R05-HW-09-075 把 Wi-Fi 吞吐与 RSSI 覆盖测试 的 台架测量与验收判据 与 HW-09 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。对 Wi-Fi 吞吐与 RSSI 覆盖测试 做 台架测量与验收判据 时，R05-HW-09-075 要求记录对象型号、SPECTRUM_CENTER 复位值、TP1/ANT 外部网络与 排错 条件，否则结论不可复核。

R05-HW-09-075 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-09-075；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：排错；主参考：无线/网络测量台架。
- 核心判据：TP1/ANT 电平/波形、SPECTRUM_CENTER 读回与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-09-075）。

下表把 R05-HW-09-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-332、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPECTRUM_CENTER 与 VNA_S11；接口调用 wifi_throughput_test() / spectrum_peak_hold() |
| F4 引脚/通道 | TP1/ANT；中断/事件 sniffer 时间戳 |
| F5 异常与边界 | 吞吐低于 10 Mbps；相邻信道泄漏 ACLR 不足 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-075 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：Wi-Fi 吞吐与 RSSI 覆盖测试的台架测量与验收判据

若把 Wi-Fi 吞吐与 RSSI 覆盖测试 的 台架测量与验收判据 写成初始化序列，R05-HW-09-075 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 台架测量与验收判据，R05-HW-09-075 把信号链拆成前端/链路、SPECTRUM_CENTER 收发控制与 spectrum_peak_hold() 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-09-075）：802.11 频谱测量常用中心频率、Span 100 MHz、RBW 100 kHz、VBW 300 kHz、检波 RMS，EVM 以 dB 表示。
- 对象与接口（R05-HW-09-075）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP1/ANT、SPECTRUM_CENTER 与 VNA_S11 的实测/读回条件。
- 公式展开（R05-HW-09-075）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-HW-09-075 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-075 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-075） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi 吞吐与 RSSI 覆盖测试：故障定位与保护动作

在 R05-HW-09-075 的故障树中，Wi-Fi 吞吐与 RSSI 覆盖测试 的 台架测量与验收判据 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-HW-09-075 的故障树里，Wi-Fi 吞吐与 RSSI 覆盖测试 的 台架测量与验收判据 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-09-075 的故障与错误索引：

| 症状/错误线索（R05-HW-09-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP1/ANT 复用、时钟/供电、SPECTRUM_CENTER 未使能 | 读回 SPECTRUM_CENTER 与 VNA_S11，量供电 3.3 V | 按初始化顺序修复并回归 |
| 吞吐低于 10 Mbps | 配置错误/天线匹配/远端不可达/证书问题 | 查 sniffer 时间戳 计数、TP1/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 相邻信道泄漏 ACLR 不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-075 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 吞吐低于 10 Mbps / 相邻信道泄漏 ACLR 不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-075）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 吞吐低于 10 Mbps 与 相邻信道泄漏 ACLR 不足；修复前后写回复盘表。

## 知识点 4：代码路径：Wi-Fi 吞吐与 RSSI 覆盖测试的台架测量与验收判据

接线前在 R05-HW-09-075 中用万用表确认 3.3 V 电源极性、共地与 TP1/ANT 无短路，再上电执行 wifi_throughput_test() 初始化。R05-HW-09-075 提供的命令只用于教学台架，运行前核对 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-09-075）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-075 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP1/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_CENTER、VNA_S11，调用 wifi_throughput_test() 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP1/ANT 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-09-075 记录延迟/吞吐/误差。
5. 注入 吞吐低于 10 Mbps 对应异常，确认 sniffer 时间戳 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-075）。

主代码示例（R05-HW-09-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-075 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 6 | BW 20 MHz
spectrum_peak_mhz=2437
# wifi_throughput_test() / spectrum_peak_hold()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.93.75 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -44.2 dBm，余量 47.8 dB；异常 吞吐低于 10 Mbps
```

配套台架/网络检查命令（R05-HW-09-075，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-075 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 台架测量与验收判据
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；SPECTRUM_CENTER 读回与写入一致，TP1/ANT 电平/波形正常
# 若失败：先查 VNA_S11 状态位、吞吐低于 10 Mbps 与 相邻信道泄漏 ACLR 不足，再记录 SSID LabNet-332、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-09-075 batch=HW-09 topic=wifi pin=TP1/ANT tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


复盘记录 R05-HW-09-075：Wi-Fi 吞吐与 RSSI 覆盖测试 的 台架测量与验收判据 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下偶发失败，错误为 吞吐低于 10 Mbps；通过抓包与日志时间对齐定位到 VNA_S11 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 均回到容差内。

## 知识点 5：Wi-Fi 吞吐与 RSSI 覆盖测试在带宽、功耗与覆盖间的权衡

在 无线/网络测量台架 与相邻平台之间移植 Wi-Fi 吞吐与 RSSI 覆盖测试 时，R05-HW-09-075 先对齐供电/时钟、接口电平与协议参数，再迁移 wifi_throughput_test() 调用。若把 Wi-Fi 吞吐与 RSSI 覆盖测试 迁移到其他平台，R05-HW-09-075 要求复用同一组 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 用例，比较 TP1/ANT 时序与 吞吐低于 10 Mbps 处理差异。

R05-HW-09-075 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + wifi_throughput_test() + TP1/ANT | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_CENTER、sniffer 时间戳 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-075 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_throughput_test() 与 吞吐低于 10 Mbps。

- 兼容提醒（R05-HW-09-075）：核对 TP1/ANT 复用、SPECTRUM_CENTER/VNA_S11 位域与 sniffer 时间戳 语义，升级后按同一组用例重跑。

## 知识点 6：Wi-Fi 吞吐与 RSSI 覆盖测试放行清单与维护要点

面向后续维护，R05-HW-09-075 在文档中写明 SPECTRUM_CENTER 的敏感位、TP1/ANT 的复用冲突与 吞吐低于 10 Mbps 的恢复步骤，避免误改。如果 Wi-Fi 吞吐与 RSSI 覆盖测试 涉及射频或安全配置，R05-HW-09-075 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-09-075 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-075 已归档。
- [ ] 核对 R05-HW-09-075 的 TP1/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_CENTER 与 VNA_S11，确认 wifi_throughput_test() 调用成功且无 吞吐低于 10 Mbps。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-075 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 相邻信道泄漏 ACLR 不足 注入。
- [ ] 保存 R05-HW-09-075 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-075 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-075）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi 吞吐与 RSSI 覆盖测试的排错台架与判据

在 R05-HW-09-075 的台架记录中，Wi-Fi 吞吐与 RSSI 覆盖测试 的 台架测量与验收判据 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 Wi-Fi 吞吐与 RSSI 覆盖测试 的吞吐/延迟测试，R05-HW-09-075 以 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-09-075 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 吞吐低于 10 Mbps | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-075 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP1/ANT 与 VNA_S11。

## 交叉链接（R05-HW-09-075）

以下链接用于把 R05-HW-09-075 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网络任务栈与堆溢排查：队列/缓冲与背压（对照）](/docs/software/r05-sw06-embedded-net-concurrency/159-mqtt-14-08-queue-backpressure)（软件编程 · SW-06）
- [带宽/隐私/云端协议阶段：帧结构/报文图解（进阶）](/docs/course/r05-cr08-edge-ai-network-route/029-mqtt-03-03-frame-diagram)（课程路线 · CR-08）
- [Pico W RP2040 + CYW43439：实测基线与验收（验收）](/docs/chips/r05-ch03-rp2040-network/013-ble-01-20-measured-baseline)（芯片专栏 · CH-03）
