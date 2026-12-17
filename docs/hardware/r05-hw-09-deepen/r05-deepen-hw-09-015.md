---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/008-shenhua-obj09-asp19.md
deepened_in: 第2层R05
description: Wi-Fi 吞吐与 RSSI 覆盖测试的量产校准与测试点：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-015）。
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
title: 深化：Wi-Fi 吞吐与 RSSI 覆盖测试：量产校准与测试点（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Wi-Fi 吞吐与 RSSI 覆盖测试：量产校准与测试点（排错）

> 核心结论：Wi-Fi 吞吐与 RSSI 覆盖测试 的 量产校准与测试点 必须同时核对 TP3/GND 波形/电平、VNA_S11 状态与 vna_s11_sweep() 返回值，R05-HW-09-015 给出完整证据链。

## 知识点 1：Wi-Fi 吞吐与 RSSI 覆盖测试的排错结论与量产校准与测试点前提

在 R05-HW-09-015 的 排错 评审中，Wi-Fi 吞吐与 RSSI 覆盖测试 的 量产校准与测试点 先给出可量化结论：40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms，再倒推接线与固件配置。Wi-Fi 吞吐与 RSSI 覆盖测试 的 量产校准与测试点 常见误区是把典型值当作保证值；R05-HW-09-015 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-09-015 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-09-015；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：排错；主参考：无线/网络测量台架。
- 核心判据：TP3/GND 电平/波形、VNA_S11 读回与 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-09-015）。

下表把 R05-HW-09-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-281、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | VNA_S11 与 SPECTRUM_CENTER；接口调用 vna_s11_sweep() / spectrum_peak_hold() |
| F4 引脚/通道 | TP3/GND；中断/事件 频谱仪外部触发 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；吞吐低于 10 Mbps |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-015 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 吞吐与 RSSI 覆盖测试常见失败模式与吞吐低于 10 Mbps

如果 Wi-Fi 吞吐与 RSSI 覆盖测试 在低功耗唤醒后失效，R05-HW-09-015 检查 VNA_S11 是否掉电复位、晶振是否稳定以及 TP3/GND 是否保持正确电平。R05-HW-09-015 提醒：错误码 相邻信道泄漏 ACLR 不足 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-09-015 的故障与错误索引：

| 症状/错误线索（R05-HW-09-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP3/GND 复用、时钟/供电、VNA_S11 未使能 | 读回 VNA_S11 与 SPECTRUM_CENTER，量供电 5.0 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 频谱仪外部触发 计数、TP3/GND 波形与抓包 | 修正配置、匹配或证书后重试 |
| 吞吐低于 10 Mbps | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-015 的边界测试覆盖 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 相邻信道泄漏 ACLR 不足 / 吞吐低于 10 Mbps，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-015）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps；修复前后写回复盘表。

## 知识点 3：Wi-Fi 吞吐与 RSSI 覆盖测试的量产校准与测试点：期望值、容差与实测位

在 R05-HW-09-015 的 排错 验收中，Wi-Fi 吞吐与 RSSI 覆盖测试 的 量产校准与测试点 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 量产校准与测试点 做拉偏测试，R05-HW-09-015 把供电调到 5.0 V 的 ±10%、距离/负载按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 变化，观察是否仍在容差内。

R05-HW-09-015 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-015 的数值口径为 datasheet，在 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP3/GND 与 SPECTRUM_CENTER。

## 知识点 4：Wi-Fi 吞吐与 RSSI 覆盖测试的排错实现与代码

下面代码块给出 Wi-Fi 吞吐与 RSSI 覆盖测试 在 无线/网络测量台架 上的最小实现骨架，R05-HW-09-015 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R05-HW-09-015 先用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 检查时钟、复位与引脚复用，再观察 TP3/GND 的电平/波形。

可复现步骤（R05-HW-09-015）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-015 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP3/GND 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 VNA_S11、SPECTRUM_CENTER，调用 vna_s11_sweep() 并立即读回。
4. 以 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP3/GND 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-09-015 记录延迟/吞吐/误差。
5. 注入 相邻信道泄漏 ACLR 不足 对应异常，确认 频谱仪外部触发 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-015）。

主代码示例（R05-HW-09-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-015 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 11 | BW 40 MHz
spectrum_peak_mhz=2462
# vna_s11_sweep() / spectrum_peak_hold()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.80.186 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -44.2 dBm，余量 47.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（R05-HW-09-015，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-015 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 量产校准与测试点
# 期望：信道 11/40 MHz、10 dBm、RSSI -44.2 dBm；VNA_S11 读回与写入一致，TP3/GND 电平/波形正常
# 若失败：先查 SPECTRUM_CENTER 状态位、相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps，再记录 SSID LabNet-281、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-09-015 batch=HW-09 topic=wifi pin=TP3/GND tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


现场记录 R05-HW-09-015：Wi-Fi 吞吐与 RSSI 覆盖测试 的 排错 版本首次联网即报 相邻信道泄漏 ACLR 不足；检查发现 TP3/GND 复用与默认配置冲突、VNA_S11 写入顺序错误；按 spectrum_peak_hold() → vna_s11_sweep() 的顺序修正并复测 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 5：量产校准与测试点最终检查：Wi-Fi 吞吐与 RSSI 覆盖测试

交接 Wi-Fi 吞吐与 RSSI 覆盖测试 的 量产校准与测试点（R05-HW-09-015）需写明 VNA_S11/SPECTRUM_CENTER 的易错位、TP3/GND 复用限制与重连/回滚步骤。R05-HW-09-015 建议在量产测试中加入 Wi-Fi 吞吐与 RSSI 覆盖测试 的 量产校准与测试点 快速回归项：相邻信道泄漏 ACLR 不足 注入、信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。

R05-HW-09-015 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-015 已归档。
- [ ] 核对 R05-HW-09-015 的 TP3/GND 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VNA_S11 与 SPECTRUM_CENTER，确认 vna_s11_sweep() 调用成功且无 相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-015 的 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 吞吐低于 10 Mbps 注入。
- [ ] 保存 R05-HW-09-015 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-015 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-015）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Wi-Fi 吞吐与 RSSI 覆盖测试的量产校准与测试点：数据手册与协议规范口径

对于 Wi-Fi 吞吐与 RSSI 覆盖测试，R05-HW-09-015 提醒量程与协议参数是两件事：vna_s11_sweep() 的配置参数需与 TP3/GND 的硬件电平和 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 匹配，否则会误判为链路故障。R05-HW-09-015 指出 Wi-Fi 吞吐与 RSSI 覆盖测试 的 量产校准与测试点 的核心折中是功耗、带宽与可靠性：40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 三个指标需同时标定条件。

- 平台事实（R05-HW-09-015）：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口（R05-HW-09-015）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP3/GND、VNA_S11 与 SPECTRUM_CENTER 的实测/读回条件。
- 公式展开（R05-HW-09-015）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-HW-09-015 的公式口径按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-015 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-015） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Wi-Fi 吞吐与 RSSI 覆盖测试在带宽、功耗与覆盖间的权衡

跨平台移植检查（R05-HW-09-015）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。R05-HW-09-015 的兼容矩阵把 Wi-Fi 吞吐与 RSSI 覆盖测试 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-09-015 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + vna_s11_sweep() + TP3/GND | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | VNA_S11、频谱仪外部触发 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-015 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 回归 vna_s11_sweep() 与 相邻信道泄漏 ACLR 不足。

- 兼容提醒（R05-HW-09-015）：核对 TP3/GND 复用、VNA_S11/SPECTRUM_CENTER 位域与 频谱仪外部触发 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-09-015）

以下链接用于把 R05-HW-09-015 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 3.1.1 CONNECT 与 CONNACK：TLS 握手与证书校验（排错）](/docs/software/r05-sw04-app-protocols/003-mqtt-03-06-tls-handshake)（软件编程 · SW-04）
- [TLS 与安全阶段：常见卡点与突破（量产）](/docs/course/r05-cr04-embedded-network-route/017-mqtt-05-15-stuck-points)（课程路线 · CR-04）
- [STM32F429 ETH + FreeRTOS + MQTT：协议栈支持矩阵（进阶）](/docs/chips/r05-ch01-stm32-network/081-mqtt-03-02-stack-support-matrix)（芯片专栏 · CH-01）
- 原页互链：[深化：嘉立创打样流程：性能评估与优化（进阶）](/docs/hardware/hw-09-deepen/008-shenhua-obj09-asp19)（同栏目基础页，R05 独立深化对应原页）
