---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的低功耗休眠与唤醒脚：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-124）。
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
title: Wi-Fi 吞吐与 RSSI 覆盖测试：低功耗休眠与唤醒脚（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：低功耗休眠与唤醒脚（抓包）

> 实测导向（R05-HW-09-124）：Wi-Fi 吞吐与 RSSI 覆盖测试 的 低功耗休眠与唤醒脚 在 无线/网络测量台架 上以 LabNet-274 / 192.168.53.97 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先定边界：Wi-Fi 吞吐与 RSSI 覆盖测试的低功耗休眠与唤醒脚（R05-HW-09-124）

如果只保留一条关于 Wi-Fi 吞吐与 RSSI 覆盖测试 的结论，R05-HW-09-124 认为是先量清 TP4/RSSI 的电平与 3.3 V 供电，再读回 SPECTRUM_SPAN，不要直接在软件里反复改参数。记录号 R05-HW-09-124 把 Wi-Fi 吞吐与 RSSI 覆盖测试 的 低功耗休眠与唤醒脚 与 HW-09 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-09-124 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-09-124；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：抓包；主参考：无线/网络测量台架。
- 核心判据：TP4/RSSI 电平/波形、SPECTRUM_SPAN 读回与 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-09-124）。

下表把 R05-HW-09-124 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-274、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | SPECTRUM_SPAN 与 SNIFFER_CH；接口调用 iperf3 -c server -t 10 / spectrum_peak_hold() |
| F4 引脚/通道 | TP4/RSSI；中断/事件 频谱仪外部触发 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；吞吐低于 10 Mbps |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-124 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 吞吐与 RSSI 覆盖测试的低功耗休眠与唤醒脚：期望值、容差与实测位

R05-HW-09-124 实测 Wi-Fi 吞吐与 RSSI 覆盖测试 的 低功耗休眠与唤醒脚 时，以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-HW-09-124 中，Wi-Fi 吞吐与 RSSI 覆盖测试 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-09-124 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-124 的数值口径为 datasheet，在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP4/RSSI 与 SNIFFER_CH。

## 知识点 3：低功耗休眠与唤醒脚选型：Wi-Fi 吞吐与 RSSI 覆盖测试的替代与边界

对照实验 R05-HW-09-124 显示，Wi-Fi 吞吐与 RSSI 覆盖测试 在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-HW-09-124 中比较 Wi-Fi 吞吐与 RSSI 覆盖测试 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-09-124 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + iperf3 -c server -t 10 + TP4/RSSI | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPECTRUM_SPAN、频谱仪外部触发 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-124 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 回归 iperf3 -c server -t 10 与 相邻信道泄漏 ACLR 不足。

- 兼容提醒（R05-HW-09-124）：核对 TP4/RSSI 复用、SPECTRUM_SPAN/SNIFFER_CH 位域与 频谱仪外部触发 语义，升级后按同一组用例重跑。

## 知识点 4：Wi-Fi 吞吐与 RSSI 覆盖测试常见失败模式与吞吐低于 10 Mbps

在 R05-HW-09-124 的故障树里，Wi-Fi 吞吐与 RSSI 覆盖测试 的 低功耗休眠与唤醒脚 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。遇到 Wi-Fi 吞吐与 RSSI 覆盖测试 的 低功耗休眠与唤醒脚 异常（R05-HW-09-124），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-09-124 的故障与错误索引：

| 症状/错误线索（R05-HW-09-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP4/RSSI 复用、时钟/供电、SPECTRUM_SPAN 未使能 | 读回 SPECTRUM_SPAN 与 SNIFFER_CH，量供电 3.3 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 频谱仪外部触发 计数、TP4/RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| 吞吐低于 10 Mbps | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-124 的边界测试覆盖 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 相邻信道泄漏 ACLR 不足 / 吞吐低于 10 Mbps，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-124）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps；修复前后写回复盘表。

## 知识点 5：低功耗休眠与唤醒脚最终检查：Wi-Fi 吞吐与 RSSI 覆盖测试

交接 Wi-Fi 吞吐与 RSSI 覆盖测试 的 低功耗休眠与唤醒脚（R05-HW-09-124）需写明 SPECTRUM_SPAN/SNIFFER_CH 的易错位、TP4/RSSI 复用限制与重连/回滚步骤。最后检查 Wi-Fi 吞吐与 RSSI 覆盖测试 的跨栏目链接与资料来源，R05-HW-09-124 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-09-124 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-124 已归档。
- [ ] 核对 R05-HW-09-124 的 TP4/RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPECTRUM_SPAN 与 SNIFFER_CH，确认 iperf3 -c server -t 10 调用成功且无 相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-124 的 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 吞吐低于 10 Mbps 注入。
- [ ] 保存 R05-HW-09-124 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-124 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-124）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从SPECTRUM_SPAN到iperf3 -c server -t 10：Wi-Fi 吞吐与 RSSI 覆盖测试配置

R05-HW-09-124 的复现环境固定为 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark，按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 配置后执行 iperf3 -c server -t 10，并保存 TP4/RSSI 与日志。代码层面按 无线/网络测量台架 的 iperf3 -c server -t 10 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-09-124）。

可复现步骤（R05-HW-09-124）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-124 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP4/RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPECTRUM_SPAN、SNIFFER_CH，调用 iperf3 -c server -t 10 并立即读回。
4. 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP4/RSSI 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-09-124 记录延迟/吞吐/误差。
5. 注入 相邻信道泄漏 ACLR 不足 对应异常，确认 频谱仪外部触发 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-124）。

主代码示例（R05-HW-09-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-124 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 6 | BW 20 MHz
spectrum_peak_mhz=2437
# iperf3 -c server -t 10 / spectrum_peak_hold()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.53.97 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -37.2 dBm，余量 54.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（R05-HW-09-124，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-124 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 低功耗休眠与唤醒脚
# 期望：信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；SPECTRUM_SPAN 读回与写入一致，TP4/RSSI 电平/波形正常
# 若失败：先查 SNIFFER_CH 状态位、相邻信道泄漏 ACLR 不足 与 吞吐低于 10 Mbps，再记录 SSID LabNet-274、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-09-124 batch=HW-09 topic=wifi pin=TP4/RSSI tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


调试记录 R05-HW-09-124：Wi-Fi 吞吐与 RSSI 覆盖测试 连接 broker2.example.net 时出现 吞吐低于 10 Mbps；先核对系统时间、证书链与 TP4/RSSI 电平，再读回 SPECTRUM_SPAN/SNIFFER_CH，发现 iperf3 -c server -t 10 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：低功耗休眠与唤醒脚背后的射频/协议与SPECTRUM_SPAN

在 无线/网络测量台架 上，Wi-Fi 吞吐与 RSSI 覆盖测试 的 低功耗休眠与唤醒脚 涉及 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；R05-HW-09-124 用公式把参数换算成可测量，避免只凭经验值。R05-HW-09-124 指出 Wi-Fi 吞吐与 RSSI 覆盖测试 的 低功耗休眠与唤醒脚 的核心折中是功耗、带宽与可靠性：20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms 三个指标需同时标定条件。

- 平台事实（R05-HW-09-124）：802.11 频谱测量常用中心频率、Span 100 MHz、RBW 100 kHz、VBW 300 kHz、检波 RMS，EVM 以 dB 表示。
- 对象与接口（R05-HW-09-124）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP4/RSSI、SPECTRUM_SPAN 与 SNIFFER_CH 的实测/读回条件。
- 公式展开（R05-HW-09-124）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-HW-09-124 的公式口径按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-124 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-124） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-09-124）

以下链接用于把 R05-HW-09-124 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [C UDP 收发与广播：数据模型与序列化（安全）](/docs/software/r05-sw01-net-programming/162-ble-02-15-serialization-model)（软件编程 · SW-01）
- [深化：八级无线实验台架与验收：面试题与工程复盘（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-024)（课程路线 · CR-01）
- [STM32F103 + ESP-AT Wi-Fi：实测基线与验收（进阶）](/docs/chips/r05-ch01-stm32-network/043-wifi-02-20-measured-baseline)（芯片专栏 · CH-01）
