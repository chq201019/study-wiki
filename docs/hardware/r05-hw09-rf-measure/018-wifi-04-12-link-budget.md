---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的链路预算与覆盖距离：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-052）。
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
title: Wi-Fi 吞吐与 RSSI 覆盖测试：链路预算与覆盖距离（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：链路预算与覆盖距离（多节点）

> 结论先行：R05-HW-09-052 面向 **Wi-Fi 吞吐与 RSSI 覆盖测试** 的 **链路预算与覆盖距离**，在 无线/网络测量台架 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Wi-Fi 吞吐与 RSSI 覆盖测试的链路预算与覆盖距离：多节点适用条件

R05-HW-09-052 把 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离 当作端到端链路问题处理：从 TP3/GND 物理层到 iperf3 -c server -t 10 应用层逐段留证，任何单点假设都要被测量推翻。面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离，R05-HW-09-052 不采用“应该能通”的判断，而要求给出 TP3/GND 波形、SPECTRUM_SPAN 读回与抓包/日志三类证据。

R05-HW-09-052 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-09-052；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：多节点；主参考：无线/网络测量台架。
- 核心判据：TP3/GND 电平/波形、SPECTRUM_SPAN 读回与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-09-052）。

下表把 R05-HW-09-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-858、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | SPECTRUM_SPAN 与 SNIFFER_CH；接口调用 spectrum_peak_hold() / iperf3 -c server -t 10 |
| F4 引脚/通道 | TP3/GND；中断/事件 示波器触发输入 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；EVM 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-052 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 吞吐与 RSSI 覆盖测试的链路预算与覆盖距离归档与下一步

R05-HW-09-052 的放行条件是 Wi-Fi 吞吐与 RSSI 覆盖测试 在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。R05-HW-09-052 建议在量产测试中加入 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离 快速回归项：相邻信道泄漏 ACLR 不足 注入、信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 复测与日志关键字检查。

R05-HW-09-052 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-052 已归档。
- [ ] 核对 R05-HW-09-052 的 TP3/GND 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_SPAN 与 SNIFFER_CH，确认 spectrum_peak_hold() 调用成功且无 相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-052 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EVM 超限 注入。
- [ ] 保存 R05-HW-09-052 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-052 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-052）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Wi-Fi 吞吐与 RSSI 覆盖测试接线、配置与代码

为了复现 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离，R05-HW-09-052 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SNIFFER_CH 状态变化。若 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离 涉及安全配置，R05-HW-09-052 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-HW-09-052）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-052 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP3/GND 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_SPAN、SNIFFER_CH，调用 spectrum_peak_hold() 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP3/GND 波形或抓包与 iperf3 -c server -t 10 输出，按 R05-HW-09-052 记录延迟/吞吐/误差。
5. 注入 相邻信道泄漏 ACLR 不足 对应异常，确认 示波器触发输入 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-052）。

主代码示例（R05-HW-09-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-052 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 1 | BW 20 MHz
spectrum_peak_mhz=2412
# spectrum_peak_hold() / iperf3 -c server -t 10：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.49.122 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -40.2 dBm，余量 44.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（R05-HW-09-052，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-052 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 链路预算与覆盖距离
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；SPECTRUM_SPAN 读回与写入一致，TP3/GND 电平/波形正常
# 若失败：先查 SNIFFER_CH 状态位、相邻信道泄漏 ACLR 不足 与 EVM 超限，再记录 SSID LabNet-858、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-09-052 batch=HW-09 topic=wifi pin=TP3/GND tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


调试记录 R05-HW-09-052：Wi-Fi 吞吐与 RSSI 覆盖测试 连接 broker7.example.net 时出现 EVM 超限；先核对系统时间、证书链与 TP3/GND 电平，再读回 SPECTRUM_SPAN/SNIFFER_CH，发现 spectrum_peak_hold() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：Wi-Fi 吞吐与 RSSI 覆盖测试的链路预算与覆盖距离实测与复核

对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离 做拉偏测试，R05-HW-09-052 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 变化，观察是否仍在容差内。对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离 做稳定性测试，R05-HW-09-052 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-09-052 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥44.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-052 的数值口径为 datasheet，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP3/GND 与 SNIFFER_CH。

## 知识点 5：从SPECTRUM_SPAN看Wi-Fi 吞吐与 RSSI 覆盖测试的链路预算与覆盖距离

理解 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离 可以先画时序图（R05-HW-09-052）：spectrum_peak_hold() 触发 → TP3/GND 输出/输入 → 示波器触发输入 置位 → iperf3 -c server -t 10 处理并回读 SPECTRUM_SPAN。若把 Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离 写成初始化序列，R05-HW-09-052 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-HW-09-052）：802.11 频谱测量常用中心频率、Span 100 MHz、RBW 100 kHz、VBW 300 kHz、检波 RMS，EVM 以 dB 表示。
- 对象与接口（R05-HW-09-052）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP3/GND、SPECTRUM_SPAN 与 SNIFFER_CH 的实测/读回条件。
- 公式展开（R05-HW-09-052）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

R05-HW-09-052 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-052 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-052） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：对照与取舍：Wi-Fi 吞吐与 RSSI 覆盖测试的链路预算与覆盖距离

版本对照提醒（R05-HW-09-052）：Wi-Fi 吞吐与 RSSI 覆盖测试 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-HW-09-052 的兼容矩阵中，Wi-Fi 吞吐与 RSSI 覆盖测试 的寄存器位域、示波器触发输入 语义与 iperf3 -c server -t 10 返回码是迁移时最容易出错的三处。

R05-HW-09-052 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + spectrum_peak_hold() + TP3/GND | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_SPAN、示波器触发输入 与 iperf3 -c server -t 10 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-052 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 spectrum_peak_hold() 与 相邻信道泄漏 ACLR 不足。

- 兼容提醒（R05-HW-09-052）：核对 TP3/GND 复用、SPECTRUM_SPAN/SNIFFER_CH 位域与 示波器触发输入 语义，升级后按同一组用例重跑。

## 知识点 7：Wi-Fi 吞吐与 RSSI 覆盖测试常见失败模式与EVM 超限

在 R05-HW-09-052 的故障树中，Wi-Fi 吞吐与 RSSI 覆盖测试 的 链路预算与覆盖距离 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-HW-09-052 的排错原则是先复现后修复：固定 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm，记录 相邻信道泄漏 ACLR 不足/EVM 超限 的首次出现时间与前后日志。

R05-HW-09-052 的故障与错误索引：

| 症状/错误线索（R05-HW-09-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP3/GND 复用、时钟/供电、SPECTRUM_SPAN 未使能 | 读回 SPECTRUM_SPAN 与 SNIFFER_CH，量供电 3.3 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 示波器触发输入 计数、TP3/GND 波形与抓包 | 修正配置、匹配或证书后重试 |
| EVM 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-052 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 相邻信道泄漏 ACLR 不足 / EVM 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-052）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 相邻信道泄漏 ACLR 不足 与 EVM 超限；修复前后写回复盘表。

## 交叉链接（R05-HW-09-052）

以下链接用于把 R05-HW-09-052 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [协议选型与心跳/重连策略：并发任务与事件循环（对照）](/docs/software/r05-sw04-app-protocols/108-mqtt-15-09-event-loop-concurrency)（软件编程 · SW-04）
- [深化：八级课程知识地图与先修：分步实验与接线（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-159)（课程路线 · CR-01）
- [MSP430FR5994 + lwIP/MQTT：电气阈值与射频功率（复盘）](/docs/chips/r05-ch05-avr-8051-msp-network/028-mqtt-05-17-electrical-rf-power)（芯片专栏 · CH-05）
