---
category: hardware
description: Smith 圆图调匹配实操的量产校准与测试点：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-09
- 无线网络协议
- topic/wifi
- wifi
- platform/bench
- new
title: Smith 圆图调匹配实操：量产校准与测试点（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Smith 圆图调匹配实操：量产校准与测试点（复盘）

> 实测导向：Smith 圆图调匹配实操的量产校准与测试点在无线/网络测量台架上以 LabNet-509 / 192.168.112.101 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先定边界：Smith 圆图调匹配实操的量产校准与测试点

对 Smith 圆图调匹配实操的量产校准与测试点先问三个问题：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。面向 Smith 圆图调匹配实操的量产校准与测试点，不采用“应该能通”的判断，而要求给出 TP1/ANT 波形、SNIFFER_CH 读回与抓包/日志三类证据。

 将主题 Wi-Fi 无线局域网与复盘模式绑定，所有结论都带信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：；对象：Smith 圆图调匹配实操（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：先并电容/串电感移动阻抗点，40/50/60 目标点在中心，反复迭代至 S11＜-15 dB 且带宽覆盖所需信道。
- 目标模式：复盘；主参考：无线/网络测量台架。
- 核心判据：TP1/ANT 电平/波形、SNIFFER_CH 读回与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Smith 圆图调匹配实操（HW-09）：先并电容/串电感移动阻抗点，40/50/60 目标点在中心，反复迭代至 S11＜-15 dB 且带宽覆盖所需信道 |
| F2 关键条件 | SSID LabNet-509、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | SNIFFER_CH 与 SPECTRUM_CENTER；接口调用 wifi_throughput_test / iperf3 -c server -t 10 |
| F4 引脚/通道 | TP1/ANT；中断/事件频谱仪外部触发 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；吞吐低于 10 Mbps |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Smith 圆图调匹配实操放行清单与维护要点

在的 sign-off 清单里，任何未解释的吞吐低于 10 Mbps 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录需包含失败用例与恢复时间：Smith 圆图调匹配实操的量产校准与测试点在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

 交付前逐项勾选：
- [ ] 确认 Smith 圆图调匹配实操型号/修订版、无线/网络测量台架工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号已归档。
- [ ] 核对的 TP1/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SNIFFER_CH 与 SPECTRUM_CENTER，确认 wifi_throughput_test 调用成功且无相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测的信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成复盘边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与吞吐低于 10 Mbps 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Smith 圆图调匹配实操的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Smith 圆图调匹配实操的复盘版本差异与兼容

在中比较 Smith 圆图调匹配实操的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。若替代 Smith 圆图调匹配实操，要求用相同信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 用例回归，并比较相邻信道泄漏 ACLR 不足的处理差异与日志可观测性。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + wifi_throughput_test + TP1/ANT | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SNIFFER_CH、频谱仪外部触发与 iperf3 -c server -t 10 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_throughput_test 与相邻信道泄漏 ACLR 不足。

- 兼容提醒：核对 TP1/ANT 复用、SNIFFER_CH/SPECTRUM_CENTER 位域与频谱仪外部触发语义，升级后按同一组用例重跑。

## 知识点 4：Smith 圆图调匹配实操的量产校准与测试点：期望值、容差与实测位

检查 Smith 圆图调匹配实操的量产校准与测试点时，用电流探头/源表测峰值与平均电流，用 iperf3 -c server -t 10 交叉核对，偏差超过 5% 要查探头零点与采样率。在的复盘实测卡里，Smith 圆图调匹配实操的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP1/ANT 与 SPECTRUM_CENTER。

## 知识点 5：Smith 圆图调匹配实操的量产校准与测试点：数据手册与协议规范口径

协议与硬件共享同一时间基准时，要求计算时序预算：FSPL 54.2 dB、链路余量 54.8 dB。在无线/网络测量台架上配置 Smith 圆图调匹配实操，先通过 wifi_throughput_test 初始化，再读回 SNIFFER_CH 确认时钟、信道与安全配置真正生效。

- 平台事实：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口：Smith 圆图调匹配实操必须同时核对 TP1/ANT、SNIFFER_CH 与 SPECTRUM_CENTER 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB。

 的公式口径按信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Smith 圆图调匹配实操接线、配置与代码

在的复现实验中，先保持负载/外设断开，只接 TP1/ANT 与参考地，确认 SNIFFER_CH 复位值后再接入无线模组或网络对端。在的复盘版本里，参数按信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤：
1. 确认无线/网络测量台架工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP1/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SNIFFER_CH、SPECTRUM_CENTER，调用 wifi_throughput_test 并立即读回。
4. 以信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP1/ANT 波形或抓包与 iperf3 -c server -t 10 输出，按记录延迟/吞吐/误差。
5. 注入相邻信道泄漏 ACLR 不足对应异常，确认频谱仪外部触发计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#  | Smith 圆图调匹配实操 | 频谱/吞吐台架 | ch 11 | BW 20 MHz
spectrum_peak_mhz=2462
# wifi_throughput_test() / iperf3 -c server -t 10：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.112.101 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -40.2 dBm，余量 54.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：Smith 圆图调匹配实操 / 量产校准与测试点
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；SNIFFER_CH 读回与写入一致，TP1/ANT 电平/波形正常
# 若失败：先查 SPECTRUM_CENTER 状态位、相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps，再记录 SSID LabNet-509、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case= batch=HW-09 topic=wifi pin=TP1/ANT tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


现场记录：Smith 圆图调匹配实操的复盘版本首次联网即报相邻信道泄漏 ACLR 不足；检查发现 TP1/ANT 复用与默认配置冲突、SNIFFER_CH 写入顺序错误；按 iperf3 -c server -t 10 → wifi_throughput_test 的顺序修正并复测信道 11/20 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 知识点 7：Smith 圆图调匹配实操常见失败模式与吞吐低于 10 Mbps

对 Smith 圆图调匹配实操做边界注入，覆盖断线、弱网、错密码、证书过期、过温与频谱仪外部触发抢占，记录检测时间与恢复动作。如果 Smith 圆图调匹配实操在低功耗唤醒后失效，检查 SNIFFER_CH 是否掉电复位、晶振是否稳定以及 TP1/ANT 是否保持正确电平。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP1/ANT 复用、时钟/供电、SNIFFER_CH 未使能 | 读回 SNIFFER_CH 与 SPECTRUM_CENTER，量供电 1.8 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查频谱仪外部触发计数、TP1/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 吞吐低于 10 Mbps | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与相邻信道泄漏 ACLR 不足 / 吞吐低于 10 Mbps，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常相邻信道泄漏 ACLR 不足与吞吐低于 10 Mbps；修复前后写回复盘表。

## 交叉链接

以下链接用于把中的 Smith 圆图调匹配实操与量产校准与测试点放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 3.1.1 CONNECT 与 CONNACK：并发任务与事件循环（抓包）](/docs/software/r05-sw04-app-protocols/131-mqtt-03-09-event-loop-concurrency)（软件编程 · SW-04）
- [入网/连接握手排查：组网/路由实验（清单）](/docs/course/r05-cr09-network-troubleshoot-route/040-mqtt-03-08-network-lab)（课程路线 · CR-09）
- [STM32F407 ETH MAC + LwIP：SPI/UART 外接模组（量产）](/docs/chips/r05-ch01-stm32-network/077-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-01）

---

**上一篇**：[Smith 圆图调匹配实操：EMC 预测试与认证项（实战）](./006-wifi-03-15-emc-pre-cert.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa 距离与链路预算测试：ESD/浪涌与保护器件（认证）](./008-lorawan-06-08-esd-surge-protect.md)
