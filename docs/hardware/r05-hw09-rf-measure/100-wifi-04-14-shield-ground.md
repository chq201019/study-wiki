---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的屏蔽罩与接地回流：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-134）。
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
title: Wi-Fi 吞吐与 RSSI 覆盖测试：屏蔽罩与接地回流（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：屏蔽罩与接地回流（安全）

> 阅读提示：R05-HW-09-134 属于 硬件开发 · HW-09「无线网络部署与射频测量：频谱仪/网分/吞吐/覆盖」，聚焦 Wi-Fi 无线局域网，示例按 无线/网络测量台架 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：Wi-Fi 吞吐与 RSSI 覆盖测试与屏蔽罩与接地回流

在 R05-HW-09-134 中，Wi-Fi 吞吐与 RSSI 覆盖测试 的 屏蔽罩与接地回流 被量化成可测指标：20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms，并按 datasheet 口径分开记录。如果只保留一条关于 Wi-Fi 吞吐与 RSSI 覆盖测试 的结论，R05-HW-09-134 认为是先量清 TP2/RF_OUT 的电平与 5.0 V 供电，再读回 VNA_S11，不要直接在软件里反复改参数。

R05-HW-09-134 将主题 Wi-Fi 无线局域网 与 安全 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-09-134；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：安全；主参考：无线/网络测量台架。
- 核心判据：TP2/RF_OUT 电平/波形、VNA_S11 读回与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-HW-09-134）。

下表把 R05-HW-09-134 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-423、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | VNA_S11 与 SPECTRUM_SPAN；接口调用 wifi_throughput_test() / spectrum_peak_hold() |
| F4 引脚/通道 | TP2/RF_OUT；中断/事件 频谱仪外部触发 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；吞吐低于 10 Mbps |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-134 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 吞吐与 RSSI 覆盖测试在带宽、功耗与覆盖间的权衡

在 R05-HW-09-134 的 安全 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。从选型看，R05-HW-09-134 认为 Wi-Fi 吞吐与 RSSI 覆盖测试 适合 安全 场景的前提是 iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降；若条件变化，需重新核算 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 余量。

R05-HW-09-134 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + wifi_throughput_test() + TP2/RF_OUT | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | VNA_S11、频谱仪外部触发 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-134 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_throughput_test() 与 相邻信道泄漏 ACLR 不足。

- 兼容提醒（R05-HW-09-134）：核对 TP2/RF_OUT 复用、VNA_S11/SPECTRUM_SPAN 位域与 频谱仪外部触发 语义，升级后按同一组用例重跑。

## 知识点 3：Wi-Fi 吞吐与 RSSI 覆盖测试接线、配置与代码

为了复现 Wi-Fi 吞吐与 RSSI 覆盖测试 的 屏蔽罩与接地回流，R05-HW-09-134 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SPECTRUM_SPAN 状态变化。复现 Wi-Fi 吞吐与 RSSI 覆盖测试 的 屏蔽罩与接地回流 时，R05-HW-09-134 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-HW-09-134）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-134 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP2/RF_OUT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 VNA_S11、SPECTRUM_SPAN，调用 wifi_throughput_test() 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 TP2/RF_OUT 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-09-134 记录延迟/吞吐/误差。
5. 注入 相邻信道泄漏 ACLR 不足 对应异常，确认 频谱仪外部触发 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-134）。

主代码示例（R05-HW-09-134，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-134 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 11 | BW 20 MHz
spectrum_peak_mhz=2462
# wifi_throughput_test() / spectrum_peak_hold()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.140.53 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -34.2 dBm，余量 60.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（R05-HW-09-134，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-134 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 屏蔽罩与接地回流
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；VNA_S11 读回与写入一致，TP2/RF_OUT 电平/波形正常
# 若失败：先查 SPECTRUM_SPAN 状态位、相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps，再记录 SSID LabNet-423、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-09-134 batch=HW-09 topic=wifi pin=TP2/RF_OUT tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


排障记录 R05-HW-09-134：Wi-Fi 吞吐与 RSSI 覆盖测试 在 屏蔽罩与接地回流 测试里出现 相邻信道泄漏 ACLR 不足，复现条件为 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 SPECTRUM_SPAN 状态与 TP2/RF_OUT 波形后，用最小系统排除外围，确认 wifi_throughput_test() 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：公式与事实：Wi-Fi 吞吐与 RSSI 覆盖测试的屏蔽罩与接地回流

对于 Wi-Fi 吞吐与 RSSI 覆盖测试，R05-HW-09-134 提醒量程与协议参数是两件事：wifi_throughput_test() 的配置参数需与 TP2/RF_OUT 的硬件电平和 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 匹配，否则会误判为链路故障。R05-HW-09-134 指出 Wi-Fi 吞吐与 RSSI 覆盖测试 的 屏蔽罩与接地回流 的核心折中是功耗、带宽与可靠性：20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 三个指标需同时标定条件。

- 平台事实（R05-HW-09-134）：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口（R05-HW-09-134）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP2/RF_OUT、VNA_S11 与 SPECTRUM_SPAN 的实测/读回条件。
- 公式展开（R05-HW-09-134）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB。

R05-HW-09-134 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-134 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-134） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：台架复核：Wi-Fi 吞吐与 RSSI 覆盖测试的屏蔽罩与接地回流

对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 屏蔽罩与接地回流 做拉偏测试，R05-HW-09-134 把供电调到 5.0 V 的 ±10%、距离/负载按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 变化，观察是否仍在容差内。验收 Wi-Fi 吞吐与 RSSI 覆盖测试 的 屏蔽罩与接地回流 时，R05-HW-09-134 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-09-134 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥60.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-134 的数值口径为 datasheet，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP2/RF_OUT 与 SPECTRUM_SPAN。

## 知识点 6：Wi-Fi 吞吐与 RSSI 覆盖测试验收清单与归档

R05-HW-09-134 的放行条件是 Wi-Fi 吞吐与 RSSI 覆盖测试 在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。如果 Wi-Fi 吞吐与 RSSI 覆盖测试 涉及射频或安全配置，R05-HW-09-134 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-09-134 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-134 已归档。
- [ ] 核对 R05-HW-09-134 的 TP2/RF_OUT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VNA_S11 与 SPECTRUM_SPAN，确认 wifi_throughput_test() 调用成功且无 相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-134 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 吞吐低于 10 Mbps 注入。
- [ ] 保存 R05-HW-09-134 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-134 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-134）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi 吞吐与 RSSI 覆盖测试：故障定位与保护动作

对 Wi-Fi 吞吐与 RSSI 覆盖测试 的偶发断连，R05-HW-09-134 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。R05-HW-09-134 的排错原则是先复现后修复：固定 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm，记录 相邻信道泄漏 ACLR 不足/吞吐低于 10 Mbps 的首次出现时间与前后日志。

R05-HW-09-134 的故障与错误索引：

| 症状/错误线索（R05-HW-09-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP2/RF_OUT 复用、时钟/供电、VNA_S11 未使能 | 读回 VNA_S11 与 SPECTRUM_SPAN，量供电 5.0 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 频谱仪外部触发 计数、TP2/RF_OUT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 吞吐低于 10 Mbps | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-134 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 相邻信道泄漏 ACLR 不足 / 吞吐低于 10 Mbps，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-134）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps；修复前后写回复盘表。

## 交叉链接（R05-HW-09-134）

以下链接用于把 R05-HW-09-134 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi STA 连接状态机：配网状态机与凭证存储（对照）](/docs/software/r05-sw05-wireless-provisioning/010-wifi-01-07-provision-credential)（软件编程 · SW-05）
- [l3–l5 协议与无线导学：组网/路由实验（清单）](/docs/course/r05-cr03-level-network-guides/013-mqtt-02-08-network-lab)（课程路线 · CR-03）
- [STM32F429 ETH + FreeRTOS + MQTT：引脚复用与天线引脚（排错）](/docs/chips/r05-ch01-stm32-network/053-mqtt-03-06-pinmux-antenna)（芯片专栏 · CH-01）
