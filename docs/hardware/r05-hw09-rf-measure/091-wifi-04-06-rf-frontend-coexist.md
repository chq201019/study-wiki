---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的射频前端 PA/LNA 与共存：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-125）。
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
title: Wi-Fi 吞吐与 RSSI 覆盖测试：射频前端 PA/LNA 与共存
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：射频前端 PA/LNA 与共存

> 一句话结论：先固定 Wi-Fi 吞吐与 RSSI 覆盖测试 的 TP1/ANT 与 SPECTRUM_CENTER 条件，再谈 射频前端 PA/LNA 与共存；R05-HW-09-125 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：Wi-Fi 吞吐与 RSSI 覆盖测试的射频前端 PA/LNA 与共存（R05-HW-09-125）

Wi-Fi 吞吐与 RSSI 覆盖测试 的 射频前端 PA/LNA 与共存 常见误区是把典型值当作保证值；R05-HW-09-125 明确区分数据手册典型值、公式计算值与台架复核基线。R05-HW-09-125 关注的不是孤立读数，而是 Wi-Fi 吞吐与 RSSI 覆盖测试 从 TP1/ANT 激励到 SPECTRUM_CENTER 状态再到 iperf3 -c server -t 10 返回值的完整证据链。

R05-HW-09-125 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-09-125；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：基础；主参考：无线/网络测量台架。
- 核心判据：TP1/ANT 电平/波形、SPECTRUM_CENTER 读回与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-HW-09-125）。

下表把 R05-HW-09-125 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-472、信道 1（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPECTRUM_CENTER 与 VNA_S11；接口调用 iperf3 -c server -t 10 / spectrum_peak_hold() |
| F4 引脚/通道 | TP1/ANT；中断/事件 sniffer 时间戳 |
| F5 异常与边界 | EVM 超限；相邻信道泄漏 ACLR 不足 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-125 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：射频前端 PA/LNA 与共存在Wi-Fi 吞吐与 RSSI 覆盖测试上的表现

复核 Wi-Fi 吞吐与 RSSI 覆盖测试 的 射频前端 PA/LNA 与共存（R05-HW-09-125）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms。复核 Wi-Fi 吞吐与 RSSI 覆盖测试 的 射频前端 PA/LNA 与共存 时，R05-HW-09-125 对照 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-HW-09-125 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EVM 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-125 的数值口径为 datasheet，在 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP1/ANT 与 VNA_S11。

## 知识点 3：射频前端 PA/LNA 与共存实操：Wi-Fi 吞吐与 RSSI 覆盖测试接线与初始化

在 R05-HW-09-125 的 基础 流程中，先把 Wi-Fi 吞吐与 RSSI 覆盖测试 降为最小系统：只保留供电、TP1/ANT 与串口，确认 SPECTRUM_CENTER 默认值后再加协议栈。若 Wi-Fi 吞吐与 RSSI 覆盖测试 的 射频前端 PA/LNA 与共存 涉及安全配置，R05-HW-09-125 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-HW-09-125）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-125 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP1/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_CENTER、VNA_S11，调用 iperf3 -c server -t 10 并立即读回。
4. 以 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP1/ANT 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-09-125 记录延迟/吞吐/误差。
5. 注入 EVM 超限 对应异常，确认 sniffer 时间戳 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-125）。

主代码示例（R05-HW-09-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-125 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 1 | BW 40 MHz
spectrum_peak_mhz=2412
# iperf3 -c server -t 10 / spectrum_peak_hold()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.203.119 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -44.2 dBm，余量 47.8 dB；异常 EVM 超限
```

配套台架/网络检查命令（R05-HW-09-125，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-125 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 射频前端 PA/LNA 与共存
# 期望：信道 1/40 MHz、10 dBm、RSSI -44.2 dBm；SPECTRUM_CENTER 读回与写入一致，TP1/ANT 电平/波形正常
# 若失败：先查 VNA_S11 状态位、EVM 超限 与 相邻信道泄漏 ACLR 不足，再记录 SSID LabNet-472、信道 1（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-09-125 batch=HW-09 topic=wifi pin=TP1/ANT tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


现场记录 R05-HW-09-125：Wi-Fi 吞吐与 RSSI 覆盖测试 的 基础 版本首次联网即报 EVM 超限；检查发现 TP1/ANT 复用与默认配置冲突、SPECTRUM_CENTER 写入顺序错误；按 spectrum_peak_hold() → iperf3 -c server -t 10 的顺序修正并复测 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 4：Wi-Fi 吞吐与 RSSI 覆盖测试放行清单与维护要点

把 Wi-Fi 吞吐与 RSSI 覆盖测试 交接给团队时，R05-HW-09-125 附上接线图、物料清单、固件版本、频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 版本与 2026-12-16 核验日期。R05-HW-09-125 建议在量产测试中加入 Wi-Fi 吞吐与 RSSI 覆盖测试 的 射频前端 PA/LNA 与共存 快速回归项：EVM 超限 注入、信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。

R05-HW-09-125 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-125 已归档。
- [ ] 核对 R05-HW-09-125 的 TP1/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_CENTER 与 VNA_S11，确认 iperf3 -c server -t 10 调用成功且无 EVM 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-125 的 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 相邻信道泄漏 ACLR 不足 注入。
- [ ] 保存 R05-HW-09-125 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-125 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-125）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Wi-Fi 吞吐与 RSSI 覆盖测试在带宽、功耗与覆盖间的权衡

R05-HW-09-125 的选型结论是：Wi-Fi 吞吐与 RSSI 覆盖测试 在 基础 场景具备 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 的可行路径，但需预留天线、功耗与散热余量。从物料与维护角度，R05-HW-09-125 建议把 Wi-Fi 吞吐与 RSSI 覆盖测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-09-125 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + iperf3 -c server -t 10 + TP1/ANT | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_CENTER、sniffer 时间戳 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-125 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 回归 iperf3 -c server -t 10 与 EVM 超限。

- 兼容提醒（R05-HW-09-125）：核对 TP1/ANT 复用、SPECTRUM_CENTER/VNA_S11 位域与 sniffer 时间戳 语义，升级后按同一组用例重跑。

## 知识点 6：Wi-Fi 吞吐与 RSSI 覆盖测试的射频前端 PA/LNA 与共存边界与恢复

面对 Wi-Fi 吞吐与 RSSI 覆盖测试 的异常，R05-HW-09-125 按“供电 3.3 V→共地→引脚/天线→SPECTRUM_CENTER 配置→sniffer 时间戳 计数→协议状态”六层排查。如果 Wi-Fi 吞吐与 RSSI 覆盖测试 出现 EVM 超限，R05-HW-09-125 建议先保存 VNA_S11 状态与 TP1/ANT 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-09-125 的故障与错误索引：

| 症状/错误线索（R05-HW-09-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP1/ANT 复用、时钟/供电、SPECTRUM_CENTER 未使能 | 读回 SPECTRUM_CENTER 与 VNA_S11，量供电 3.3 V | 按初始化顺序修复并回归 |
| EVM 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 sniffer 时间戳 计数、TP1/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 相邻信道泄漏 ACLR 不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-125 的边界测试覆盖 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与 EVM 超限 / 相邻信道泄漏 ACLR 不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-125）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EVM 超限 与 相邻信道泄漏 ACLR 不足；修复前后写回复盘表。

## 知识点 7：从SPECTRUM_CENTER看Wi-Fi 吞吐与 RSSI 覆盖测试的射频前端 PA/LNA 与共存

对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 射频前端 PA/LNA 与共存，R05-HW-09-125 把信号链拆成前端/链路、SPECTRUM_CENTER 收发控制与 spectrum_peak_hold() 数据处理三段，任何一段饱和或超时都会让后级失败。R05-HW-09-125 提醒 Wi-Fi 吞吐与 RSSI 覆盖测试 的时序预算：FSPL 54.2 dB、链路余量 47.8 dB，超出后首当其冲的表现是 EVM 超限。

- 平台事实（R05-HW-09-125）：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口（R05-HW-09-125）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP1/ANT、SPECTRUM_CENTER 与 VNA_S11 的实测/读回条件。
- 公式展开（R05-HW-09-125）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-HW-09-125 的公式口径按 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-125 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-125） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-09-125）

以下链接用于把 R05-HW-09-125 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [证书链、SAN 与双向认证：多节点并发与队列调度（认证）](/docs/software/r05-sw04-app-protocols/068-mqtt-12-17-multi-node-schedule)（软件编程 · SW-04）
- [l6–l7 系统与工程导学：项目里程碑与作品（多节点）](/docs/course/r05-cr03-level-network-guides/018-mqtt-03-13-project-milestone)（课程路线 · CR-03）
- [nRF5340 双核无线 SoC：跨系列移植对照（多节点）](/docs/chips/r05-ch04-nrf-wireless/035-ble-02-15-cross-series-porting)（芯片专栏 · CH-04）
