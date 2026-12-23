---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照：面向 HW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/network
- network
- platform/bench
- new
title: Wi-Fi 吞吐与 RSSI 覆盖测试：模组选型与替代对照（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：模组选型与替代对照（弱网）

> 实测导向：Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照在无线/网络测量台架上以 LabNet-948 / 192.168.47.184 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：Wi-Fi 吞吐与 RSSI 覆盖测试：弱网场景下的模组选型与替代对照结论

在弱网阶段处理 Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照，建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。在的弱网评审中，Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照先给出可量化结论：40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms，再倒推接线与固件配置。

 将主题 Wi-Fi 无线局域网与弱网模式绑定，所有结论都带信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：弱网；主参考：无线/网络测量台架。
- 核心判据：TP4/RSSI 电平/波形、SPECTRUM_CENTER 读回与 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-948、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | SPECTRUM_CENTER 与 VNA_S11；接口调用 vna_s11_sweep / iperf3 -c server -t 10 |
| F4 引脚/通道 | TP4/RSSI；中断/事件示波器触发输入 |
| F5 异常与边界 | 吞吐低于 10 Mbps；相邻信道泄漏 ACLR 不足 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照归档与下一步

在的最终归档中，Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。交付 Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试型号/修订版、无线/网络测量台架工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号已归档。
- [ ] 核对的 TP4/RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_CENTER 与 VNA_S11，确认 vna_s11_sweep 调用成功且无吞吐低于 10 Mbps。
- [ ] 用频谱仪/示波器/抓包实测的信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成弱网边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与相邻信道泄漏 ACLR 不足注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：台架复核：Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照

 实测 Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照时，以信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 吞吐低于 10 Mbps | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 calculated，在信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP4/RSSI 与 VNA_S11。

## 知识点 4：Wi-Fi 吞吐与 RSSI 覆盖测试原理与模组选型与替代对照机制

2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔；因此在中检查 Wi-Fi 吞吐与 RSSI 覆盖测试时，TP4/RSSI 的外部条件与信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 必须一起核对。对于 Wi-Fi 吞吐与 RSSI 覆盖测试，提醒量程与协议参数是两件事：vna_s11_sweep 的配置参数需与 TP4/RSSI 的硬件电平和信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 匹配，否则会误判为链路故障。

- 平台事实：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口：Wi-Fi 吞吐与 RSSI 覆盖测试必须同时核对 TP4/RSSI、SPECTRUM_CENTER 与 VNA_S11 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

 的公式口径按信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Wi-Fi 吞吐与 RSSI 覆盖测试跨平台对照与选型

版本对照提醒：Wi-Fi 吞吐与 RSSI 覆盖测试涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在中比较 Wi-Fi 吞吐与 RSSI 覆盖测试的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + vna_s11_sweep + TP4/RSSI | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_CENTER、示波器触发输入与 iperf3 -c server -t 10 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 vna_s11_sweep 与吞吐低于 10 Mbps。

- 兼容提醒：核对 TP4/RSSI 复用、SPECTRUM_CENTER/VNA_S11 位域与示波器触发输入语义，升级后按同一组用例重跑。

## 知识点 6：从SPECTRUM_CENTER到vna_s11_sweep：Wi-Fi 吞吐与 RSSI 覆盖测试配置

复现 Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照时，先断网/断开对端验证本地状态机，再接入 broker2.example.net 或网关复测重连。执行 Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认无线/网络测量台架工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP4/RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_CENTER、VNA_S11，调用 vna_s11_sweep 并立即读回。
4. 以信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP4/RSSI 波形或抓包与 iperf3 -c server -t 10 输出，按记录延迟/吞吐/误差。
5. 注入吞吐低于 10 Mbps 对应异常，确认示波器触发输入计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 6 | BW 40 MHz
spectrum_peak_mhz=2437
# vna_s11_sweep() / iperf3 -c server -t 10：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.47.184 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -37.2 dBm，余量 54.8 dB；异常 吞吐低于 10 Mbps
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 模组选型与替代对照
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；SPECTRUM_CENTER 读回与写入一致，TP4/RSSI 电平/波形正常
# 若失败：先查 VNA_S11 状态位、吞吐低于 10 Mbps 与 相邻信道泄漏 ACLR 不足，再记录 SSID LabNet-948、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case= batch=HW-09 topic=wifi pin=TP4/RSSI tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


排障记录：Wi-Fi 吞吐与 RSSI 覆盖测试在模组选型与替代对照测试里出现吞吐低于 10 Mbps，复现条件为信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；工程师保存 VNA_S11 状态与 TP4/RSSI 波形后，用最小系统排除外围，确认 vna_s11_sweep 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：排错路径：模组选型与替代对照与VNA_S11

 提醒：错误码吞吐低于 10 Mbps 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在的故障树中，Wi-Fi 吞吐与 RSSI 覆盖测试的模组选型与替代对照失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP4/RSSI 复用、时钟/供电、SPECTRUM_CENTER 未使能 | 读回 SPECTRUM_CENTER 与 VNA_S11，量供电 3.3 V | 按初始化顺序修复并回归 |
| 吞吐低于 10 Mbps | 配置错误/天线匹配/远端不可达/证书问题 | 查示波器触发输入计数、TP4/RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| 相邻信道泄漏 ACLR 不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与吞吐低于 10 Mbps / 相邻信道泄漏 ACLR 不足，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常吞吐低于 10 Mbps 与相邻信道泄漏 ACLR 不足；修复前后写回复盘表。

## 交叉链接

以下链接用于把中的 Wi-Fi 吞吐与 RSSI 覆盖测试与模组选型与替代对照放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 3.1.1 CONNECT 与 CONNACK：协议帧格式与字段解析（清单）](/docs/software/r05-sw04-app-protocols/114-mqtt-03-03-frame-parse)（软件编程 · SW-04）
- [l4 外设级通信协议：面试题与工程复盘（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-102)（课程路线 · CR-01）
- [STM32U5/H5 低功耗与安全：网络协议栈与内存（弱网）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-015)（芯片专栏 · CH-01）

---

**上一篇**：[LoRa 距离与链路预算测试：供电去耦与峰值电流（验收）](./117-lorawan-06-04-power-decoupling.md) ｜ **返回目录**：[目录](./index.md)
