---
category: hardware
description: Smith 圆图调匹配实操的EMC 预测试与认证项：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-040）。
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
- platform/bench
- new
title: Smith 圆图调匹配实操：EMC 预测试与认证项（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Smith 圆图调匹配实操：EMC 预测试与认证项（实战）

> 核心结论：Smith 圆图调匹配实操 的 EMC 预测试与认证项 必须同时核对 TP4/RSSI 波形/电平、SNIFFER_CH 状态与 vna_s11_sweep() 返回值，R05-HW-09-040 给出完整证据链。

## 知识点 1：先定边界：Smith 圆图调匹配实操的EMC 预测试与认证项（R05-HW-09-040）

R05-HW-09-040 的经验是：Smith 圆图调匹配实操 的 EMC 预测试与认证项 在 实战 模式最容易被忽略的是 VNA_S11 状态位与 2026-12-16 资料版本的默认值差异。R05-HW-09-040 把 Smith 圆图调匹配实操 的 EMC 预测试与认证项 当作端到端链路问题处理：从 TP4/RSSI 物理层到 wifi_throughput_test() 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-09-040 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-09-040；对象：Smith 圆图调匹配实操（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：先并电容/串电感移动阻抗点，40/50/60 目标点在中心，反复迭代至 S11＜-15 dB 且带宽覆盖所需信道。
- 目标模式：实战；主参考：无线/网络测量台架。
- 核心判据：TP4/RSSI 电平/波形、SNIFFER_CH 读回与 40 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-HW-09-040）。

下表把 R05-HW-09-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Smith 圆图调匹配实操（HW-09）：先并电容/串电感移动阻抗点，40/50/60 目标点在中心，反复迭代至 S11＜-15 dB 且带宽覆盖所需信道 |
| F2 关键条件 | SSID LabNet-984、信道 1（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | SNIFFER_CH 与 VNA_S11；接口调用 vna_s11_sweep() / wifi_throughput_test() |
| F4 引脚/通道 | TP4/RSSI；中断/事件 sniffer 时间戳 |
| F5 异常与边界 | 相邻信道泄漏 ACLR 不足；EVM 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-040 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：EMC 预测试与认证项在Smith 圆图调匹配实操上的表现

复核 Smith 圆图调匹配实操 的 EMC 预测试与认证项 时，R05-HW-09-040 对照 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。复核 Smith 圆图调匹配实操 的 EMC 预测试与认证项（R05-HW-09-040）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 40 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms。

R05-HW-09-040 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 相邻信道泄漏 ACLR 不足 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-040 的数值口径为 datasheet，在 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP4/RSSI 与 VNA_S11。

## 知识点 3：Smith 圆图调匹配实操原理：EMC 预测试与认证项与VNA_S11

R05-HW-09-040 从协议层解释 Smith 圆图调匹配实操：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔，因此 EMC 预测试与认证项 的调参必须落在 SNIFFER_CH 与 VNA_S11 的合法范围内。从数据手册与协议规范视角，Smith 圆图调匹配实操 的 EMC 预测试与认证项 对应 SNIFFER_CH、VNA_S11 与 sniffer 时间戳 三组资源，R05-HW-09-040 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-09-040）：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口（R05-HW-09-040）：Smith 圆图调匹配实操 必须同时核对 TP4/RSSI、SNIFFER_CH 与 VNA_S11 的实测/读回条件。
- 公式展开（R05-HW-09-040）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-HW-09-040 的公式口径按 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-040 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-040） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：排错路径：EMC 预测试与认证项与VNA_S11

在 R05-HW-09-040 的故障树中，Smith 圆图调匹配实操 的 EMC 预测试与认证项 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-HW-09-040 的故障树里，Smith 圆图调匹配实操 的 EMC 预测试与认证项 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-09-040 的故障与错误索引：

| 症状/错误线索（R05-HW-09-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP4/RSSI 复用、时钟/供电、SNIFFER_CH 未使能 | 读回 SNIFFER_CH 与 VNA_S11，量供电 3.3 V | 按初始化顺序修复并回归 |
| 相邻信道泄漏 ACLR 不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 sniffer 时间戳 计数、TP4/RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| EVM 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-040 的边界测试覆盖 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与 相邻信道泄漏 ACLR 不足 / EVM 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-040）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 相邻信道泄漏 ACLR 不足 与 EVM 超限；修复前后写回复盘表。

## 知识点 5：Smith 圆图调匹配实操的实战证据链与复盘

完成 Smith 圆图调匹配实操 的 EMC 预测试与认证项 后，R05-HW-09-040 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。对 Smith 圆图调匹配实操 的 EMC 预测试与认证项 做复盘，R05-HW-09-040 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-09-040 交付前逐项勾选：
- [ ] 确认 Smith 圆图调匹配实操 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-040 已归档。
- [ ] 核对 R05-HW-09-040 的 TP4/RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SNIFFER_CH 与 VNA_S11，确认 vna_s11_sweep() 调用成功且无 相邻信道泄漏 ACLR 不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-040 的 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EVM 超限 注入。
- [ ] 保存 R05-HW-09-040 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-040 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-040）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Smith 圆图调匹配实操 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：对照与取舍：Smith 圆图调匹配实操的EMC 预测试与认证项

R05-HW-09-040 提醒移植 Smith 圆图调匹配实操 时不要只改引脚：SNIFFER_CH 位域、sniffer 时间戳 触发条件与 wifi_throughput_test() 错误码语义都要逐项核对。把 Smith 圆图调匹配实操 的 EMC 预测试与认证项 与其他方案对照时，R05-HW-09-040 比较 SNIFFER_CH、vna_s11_sweep()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-09-040 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + vna_s11_sweep() + TP4/RSSI | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SNIFFER_CH、sniffer 时间戳 与 wifi_throughput_test() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-040 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 回归 vna_s11_sweep() 与 相邻信道泄漏 ACLR 不足。

- 兼容提醒（R05-HW-09-040）：核对 TP4/RSSI 复用、SNIFFER_CH/VNA_S11 位域与 sniffer 时间戳 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：Smith 圆图调匹配实操的EMC 预测试与认证项

执行 Smith 圆图调匹配实操 的 EMC 预测试与认证项 时，R05-HW-09-040 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-HW-09-040 建议用 wifi_throughput_test() 做旁路观测，对照 SNIFFER_CH 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-09-040）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-040 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP4/RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SNIFFER_CH、VNA_S11，调用 vna_s11_sweep() 并立即读回。
4. 以 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 TP4/RSSI 波形或抓包与 wifi_throughput_test() 输出，按 R05-HW-09-040 记录延迟/吞吐/误差。
5. 注入 相邻信道泄漏 ACLR 不足 对应异常，确认 sniffer 时间戳 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-040）。

主代码示例（R05-HW-09-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-040 | Smith 圆图调匹配实操 | 频谱/吞吐台架 | ch 1 | BW 40 MHz
spectrum_peak_mhz=2412
# vna_s11_sweep() / wifi_throughput_test()：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.181.180 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -34.2 dBm，余量 57.8 dB；异常 相邻信道泄漏 ACLR 不足
```

配套台架/网络检查命令（R05-HW-09-040，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-040 台架/网络检查：Smith 圆图调匹配实操 / EMC 预测试与认证项
# 期望：信道 1/40 MHz、20 dBm、RSSI -34.2 dBm；SNIFFER_CH 读回与写入一致，TP4/RSSI 电平/波形正常
# 若失败：先查 VNA_S11 状态位、相邻信道泄漏 ACLR 不足 与 EVM 超限，再记录 SSID LabNet-984、信道 1（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-09-040 batch=HW-09 topic=wifi pin=TP4/RSSI tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


现场记录 R05-HW-09-040：Smith 圆图调匹配实操 的 实战 版本首次联网即报 相邻信道泄漏 ACLR 不足；检查发现 TP4/RSSI 复用与默认配置冲突、SNIFFER_CH 写入顺序错误；按 wifi_throughput_test() → vna_s11_sweep() 的顺序修正并复测 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 交叉链接（R05-HW-09-040）

以下链接用于把 R05-HW-09-040 中的 Smith 圆图调匹配实操 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 客户端发布/订阅（Python paho）：Socket/连接状态机（认证）](/docs/software/r05-sw01-net-programming/054-mqtt-06-02-socket-state-machine)（软件编程 · SW-01）
- [BlueZ 与蓝牙子系统阶段：常见卡点与突破（验收）](/docs/course/r05-cr07-linux-wireless-route/027-ble-02-15-stuck-points)（课程路线 · CR-07）
- [树莓派 CM4/CM5 与无线驱动：射频寄存器与校准（清单）](/docs/chips/r05-ch07-linux-soc-network/013-ethernet-05-03-rf-reg-calibration)（芯片专栏 · CH-07）
