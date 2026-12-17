---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的时钟/晶振频偏与载波：面向 HW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-146）。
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
title: Wi-Fi 吞吐与 RSSI 覆盖测试：时钟/晶振频偏与载波（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：时钟/晶振频偏与载波（抓包）

> 阅读提示：R05-HW-09-146 属于 硬件开发 · HW-09「无线网络部署与射频测量：频谱仪/网分/吞吐/覆盖」，聚焦 Wi-Fi 无线局域网，示例按 无线/网络测量台架 与 2026-12-16 资料口径编写。

## 知识点 1：Wi-Fi 吞吐与 RSSI 覆盖测试 · 时钟/晶振频偏与载波：抓包结论与边界

围绕 Wi-Fi 吞吐与 RSSI 覆盖测试 的 时钟/晶振频偏与载波，R05-HW-09-146 把验收条件固定为：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降；所有数值都绑定 无线/网络测量台架 与 2026-12-16 资料版本。把 Wi-Fi 吞吐与 RSSI 覆盖测试 用于 抓包 场景前，R05-HW-09-146 先界定安全边界：供电不得超过 无线/网络测量台架 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-09-146 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-09-146；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：抓包；主参考：无线/网络测量台架。
- 核心判据：TP4/RSSI 电平/波形、SNIFFER_CH 读回与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-HW-09-146）。

下表把 R05-HW-09-146 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-694、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | SNIFFER_CH 与 SPECTRUM_SPAN；接口调用 spectrum_peak_hold() / iperf3 -c server -t 10 |
| F4 引脚/通道 | TP4/RSSI；中断/事件 示波器触发输入 |
| F5 异常与边界 | 吞吐低于 10 Mbps；EVM 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-146 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 吞吐与 RSSI 覆盖测试在带宽、功耗与覆盖间的权衡

从生命周期看（R05-HW-09-146），Wi-Fi 吞吐与 RSSI 覆盖测试 的 时钟/晶振频偏与载波 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 R05-HW-09-146 的 抓包 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-09-146 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + spectrum_peak_hold() + TP4/RSSI | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SNIFFER_CH、示波器触发输入 与 iperf3 -c server -t 10 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-146 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 spectrum_peak_hold() 与 吞吐低于 10 Mbps。

- 兼容提醒（R05-HW-09-146）：核对 TP4/RSSI 复用、SNIFFER_CH/SPECTRUM_SPAN 位域与 示波器触发输入 语义，升级后按同一组用例重跑。

## 知识点 3：Wi-Fi 吞吐与 RSSI 覆盖测试原理与时钟/晶振频偏与载波机制

R05-HW-09-146 用公式把 Wi-Fi 吞吐与 RSSI 覆盖测试 的 时钟/晶振频偏与载波 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。R05-HW-09-146 给出的 Wi-Fi 吞吐与 RSSI 覆盖测试 关键参数是：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-09-146）：802.11 频谱测量常用中心频率、Span 100 MHz、RBW 100 kHz、VBW 300 kHz、检波 RMS，EVM 以 dB 表示。
- 对象与接口（R05-HW-09-146）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP4/RSSI、SNIFFER_CH 与 SPECTRUM_SPAN 的实测/读回条件。
- 公式展开（R05-HW-09-146）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-HW-09-146 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-09-146 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-146） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：验收与来源：Wi-Fi 吞吐与 RSSI 覆盖测试的时钟/晶振频偏与载波

R05-HW-09-146 的放行条件是 Wi-Fi 吞吐与 RSSI 覆盖测试 在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。完成 Wi-Fi 吞吐与 RSSI 覆盖测试 的 时钟/晶振频偏与载波 后，R05-HW-09-146 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-09-146 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-146 已归档。
- [ ] 核对 R05-HW-09-146 的 TP4/RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SNIFFER_CH 与 SPECTRUM_SPAN，确认 spectrum_peak_hold() 调用成功且无 吞吐低于 10 Mbps。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-146 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EVM 超限 注入。
- [ ] 保存 R05-HW-09-146 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-146 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-146）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从SNIFFER_CH到spectrum_peak_hold()：Wi-Fi 吞吐与 RSSI 覆盖测试配置

执行 Wi-Fi 吞吐与 RSSI 覆盖测试 的 时钟/晶振频偏与载波 时，R05-HW-09-146 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。在 R05-HW-09-146 的 抓包 流程中，先把 Wi-Fi 吞吐与 RSSI 覆盖测试 降为最小系统：只保留供电、TP4/RSSI 与串口，确认 SNIFFER_CH 默认值后再加协议栈。

可复现步骤（R05-HW-09-146）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-146 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP4/RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SNIFFER_CH、SPECTRUM_SPAN，调用 spectrum_peak_hold() 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 TP4/RSSI 波形或抓包与 iperf3 -c server -t 10 输出，按 R05-HW-09-146 记录延迟/吞吐/误差。
5. 注入 吞吐低于 10 Mbps 对应异常，确认 示波器触发输入 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-146）。

主代码示例（R05-HW-09-146，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-09-146 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 6 | BW 40 MHz
spectrum_peak_mhz=2437
# spectrum_peak_hold() / iperf3 -c server -t 10：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.208.32 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -34.2 dBm，余量 43.8 dB；异常 吞吐低于 10 Mbps
```

配套台架/网络检查命令（R05-HW-09-146，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-146 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 时钟/晶振频偏与载波
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；SNIFFER_CH 读回与写入一致，TP4/RSSI 电平/波形正常
# 若失败：先查 SPECTRUM_SPAN 状态位、吞吐低于 10 Mbps 与 EVM 超限，再记录 SSID LabNet-694、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-09-146 batch=HW-09 topic=wifi pin=TP4/RSSI tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


调试记录 R05-HW-09-146：Wi-Fi 吞吐与 RSSI 覆盖测试 连接 broker6.example.net 时出现 EVM 超限；先核对系统时间、证书链与 TP4/RSSI 电平，再读回 SNIFFER_CH/SPECTRUM_SPAN，发现 spectrum_peak_hold() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：Wi-Fi 吞吐与 RSSI 覆盖测试常见失败模式与EVM 超限

如果 Wi-Fi 吞吐与 RSSI 覆盖测试 只在 抓包 场景失败（R05-HW-09-146），优先核对 TP4/RSSI 的电平与 SNIFFER_CH 的配置回读，确认 spectrum_peak_hold() 返回值未吞错。R05-HW-09-146 的排错原则是先复现后修复：固定 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm，记录 吞吐低于 10 Mbps/EVM 超限 的首次出现时间与前后日志。

R05-HW-09-146 的故障与错误索引：

| 症状/错误线索（R05-HW-09-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP4/RSSI 复用、时钟/供电、SNIFFER_CH 未使能 | 读回 SNIFFER_CH 与 SPECTRUM_SPAN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 吞吐低于 10 Mbps | 配置错误/天线匹配/远端不可达/证书问题 | 查 示波器触发输入 计数、TP4/RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| EVM 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-146 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 吞吐低于 10 Mbps / EVM 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-146）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 吞吐低于 10 Mbps 与 EVM 超限；修复前后写回复盘表。

## 知识点 7：测量记录：时钟/晶振频偏与载波在Wi-Fi 吞吐与 RSSI 覆盖测试上的表现

对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 时钟/晶振频偏与载波 做拉偏测试，R05-HW-09-146 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 变化，观察是否仍在容差内。R05-HW-09-146 对 Wi-Fi 吞吐与 RSSI 覆盖测试 做拉偏：供电 ±10%、距离/负载按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-09-146 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 吞吐低于 10 Mbps | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-146 的数值口径为 calculated，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP4/RSSI 与 SPECTRUM_SPAN。

## 交叉链接（R05-HW-09-146）

以下链接用于把 R05-HW-09-146 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网络故障注入与恢复验证：错误码映射与重试策略（实战）](/docs/software/r05-sw07-network-test-debug/030-ethernet-14-16-error-retry)（软件编程 · SW-07）
- [深化：八级无线实验台架与验收：常见卡点与突破（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-131)（课程路线 · CR-01）
- [深化：STM32U5/H5 低功耗与安全：中断/DMA 与收发描述符（清单）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-030)（芯片专栏 · CH-01）
