---
category: hardware
description: Wi-Fi 吞吐与 RSSI 覆盖测试的接线故障与防呆：面向 HW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-082）。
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
title: Wi-Fi 吞吐与 RSSI 覆盖测试：接线故障与防呆（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 吞吐与 RSSI 覆盖测试：接线故障与防呆（复盘）

> 先看结论：Wi-Fi 吞吐与 RSSI 覆盖测试 在 复盘 场景下做 接线故障与防呆，关键不是单次 ping 或读数，而是 SNIFFER_CH、TP3/GND 与 示波器触发输入 三者同时可复现（R05-HW-09-082）。

## 知识点 1：Wi-Fi 吞吐与 RSSI 覆盖测试：复盘场景下的接线故障与防呆结论

开始 Wi-Fi 吞吐与 RSSI 覆盖测试 的 接线故障与防呆 之前，R05-HW-09-082 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。记录号 R05-HW-09-082 把 Wi-Fi 吞吐与 RSSI 覆盖测试 的 接线故障与防呆 与 HW-09 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-09-082 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-09-082；对象：Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降。
- 目标模式：复盘；主参考：无线/网络测量台架。
- 核心判据：TP3/GND 电平/波形、SNIFFER_CH 读回与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-09-082）。

下表把 R05-HW-09-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 吞吐与 RSSI 覆盖测试（HW-09）：iperf3 TCP/UDP 测吞吐，每 5 m 记录 RSSI、SNR、重传率与 MCS，-65 dBm 以上可跑高阶 MCS，-80 dBm 边缘速率下降 |
| F2 关键条件 | SSID LabNet-392、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | SNIFFER_CH 与 SPECTRUM_CENTER；接口调用 wifi_throughput_test() / iperf3 -c server -t 10 |
| F4 引脚/通道 | TP3/GND；中断/事件 示波器触发输入 |
| F5 异常与边界 | EVM 超限；相邻信道泄漏 ACLR 不足 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB |
| F7 工具链/平台 | 无线/网络测量台架；频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark；记录号 R05-HW-09-082 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 吞吐与 RSSI 覆盖测试的复盘台架与判据

在 R05-HW-09-082 中，Wi-Fi 吞吐与 RSSI 覆盖测试 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 Wi-Fi 吞吐与 RSSI 覆盖测试 的 接线故障与防呆 做稳定性测试，R05-HW-09-082 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-09-082 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EVM 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-082 的数值口径为 calculated，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 复核；超差时按故障树核对 TP3/GND 与 SPECTRUM_CENTER。

## 知识点 3：代码路径：Wi-Fi 吞吐与 RSSI 覆盖测试的接线故障与防呆

为了复现 Wi-Fi 吞吐与 RSSI 覆盖测试 的 接线故障与防呆，R05-HW-09-082 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SPECTRUM_CENTER 状态变化。R05-HW-09-082 的复现环境固定为 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark，按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 配置后执行 wifi_throughput_test()，并保存 TP3/GND 与日志。

可复现步骤（R05-HW-09-082）：
1. 确认 无线/网络测量台架 工具链（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）版本与目标型号，记录 R05-HW-09-082 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TP3/GND 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SNIFFER_CH、SPECTRUM_CENTER，调用 wifi_throughput_test() 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP3/GND 波形或抓包与 iperf3 -c server -t 10 输出，按 R05-HW-09-082 记录延迟/吞吐/误差。
5. 注入 EVM 超限 对应异常，确认 示波器触发输入 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-082）。

主代码示例（R05-HW-09-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-09-082 | Wi-Fi 吞吐与 RSSI 覆盖测试 | 频谱/吞吐台架 | ch 1 | BW 20 MHz
spectrum_peak_mhz=2412
# wifi_throughput_test() / iperf3 -c server -t 10：EVM 目标 -25 dB，VSWR 1.2（S11 20.8 dB）
iperf3 -c 192.168.208.157 -t 10 -P 2
# 链路预算：FSPL 54.2 dB，接收 -40.2 dBm，余量 54.8 dB；异常 EVM 超限
```

配套台架/网络检查命令（R05-HW-09-082，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-082 台架/网络检查：Wi-Fi 吞吐与 RSSI 覆盖测试 / 接线故障与防呆
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；SNIFFER_CH 读回与写入一致，TP3/GND 电平/波形正常
# 若失败：先查 SPECTRUM_CENTER 状态位、EVM 超限 与 相邻信道泄漏 ACLR 不足，再记录 SSID LabNet-392、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-09-082 batch=HW-09 topic=wifi pin=TP3/GND tool=频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark"
```


调试记录 R05-HW-09-082：Wi-Fi 吞吐与 RSSI 覆盖测试 连接 broker3.example.net 时出现 相邻信道泄漏 ACLR 不足；先核对系统时间、证书链与 TP3/GND 电平，再读回 SNIFFER_CH/SPECTRUM_CENTER，发现 wifi_throughput_test() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：Wi-Fi 吞吐与 RSSI 覆盖测试故障树与接线故障与防呆错误码

如果 Wi-Fi 吞吐与 RSSI 覆盖测试 在低功耗唤醒后失效，R05-HW-09-082 检查 SNIFFER_CH 是否掉电复位、晶振是否稳定以及 TP3/GND 是否保持正确电平。面对 Wi-Fi 吞吐与 RSSI 覆盖测试 的异常，R05-HW-09-082 按“供电 3.3 V→共地→引脚/天线→SNIFFER_CH 配置→示波器触发输入 计数→协议状态”六层排查。

R05-HW-09-082 的故障与错误索引：

| 症状/错误线索（R05-HW-09-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP3/GND 复用、时钟/供电、SNIFFER_CH 未使能 | 读回 SNIFFER_CH 与 SPECTRUM_CENTER，量供电 3.3 V | 按初始化顺序修复并回归 |
| EVM 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 示波器触发输入 计数、TP3/GND 波形与抓包 | 修正配置、匹配或证书后重试 |
| 相邻信道泄漏 ACLR 不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-082 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 EVM 超限 / 相邻信道泄漏 ACLR 不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-082）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EVM 超限 与 相邻信道泄漏 ACLR 不足；修复前后写回复盘表。

## 知识点 5：公式与事实：Wi-Fi 吞吐与 RSSI 覆盖测试的接线故障与防呆

从原理看，2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔；这解释了 R05-HW-09-082 中 Wi-Fi 吞吐与 RSSI 覆盖测试 的 接线故障与防呆 为什么必须同时核对 SNIFFER_CH 与 SPECTRUM_CENTER。在 无线/网络测量台架 上配置 Wi-Fi 吞吐与 RSSI 覆盖测试，R05-HW-09-082 先通过 wifi_throughput_test() 初始化，再读回 SNIFFER_CH 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-09-082）：2.4 GHz 信道 1 中心 2412 MHz、信道 6 为 2437 MHz、信道 11 为 2462 MHz，每信道宽 20 MHz 仅 5 MHz 间隔。
- 对象与接口（R05-HW-09-082）：Wi-Fi 吞吐与 RSSI 覆盖测试 必须同时核对 TP3/GND、SNIFFER_CH 与 SPECTRUM_CENTER 的实测/读回条件。
- 公式展开（R05-HW-09-082）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB。

R05-HW-09-082 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-09-082 的核对基线（无线/网络测量台架，2026-12-16 资料口径）：

| 基线项（R05-HW-09-082） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Wi-Fi 吞吐与 RSSI 覆盖测试放行清单与维护要点

归档 Wi-Fi 吞吐与 RSSI 覆盖测试 的 接线故障与防呆（R05-HW-09-082）时，把 TP3/GND 波形、SNIFFER_CH 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。在 R05-HW-09-082 的最终归档中，Wi-Fi 吞吐与 RSSI 覆盖测试 的 接线故障与防呆 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-09-082 交付前逐项勾选：
- [ ] 确认 Wi-Fi 吞吐与 RSSI 覆盖测试 型号/修订版、无线/网络测量台架 工具链版本（频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark）与记录号 R05-HW-09-082 已归档。
- [ ] 核对 R05-HW-09-082 的 TP3/GND 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SNIFFER_CH 与 SPECTRUM_CENTER，确认 wifi_throughput_test() 调用成功且无 EVM 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-082 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 相邻信道泄漏 ACLR 不足 注入。
- [ ] 保存 R05-HW-09-082 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-082 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-082）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 吞吐与 RSSI 覆盖测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi 吞吐与 RSSI 覆盖测试在带宽、功耗与覆盖间的权衡

R05-HW-09-082 提醒移植 Wi-Fi 吞吐与 RSSI 覆盖测试 时不要只改引脚：SNIFFER_CH 位域、示波器触发输入 触发条件与 iperf3 -c server -t 10 错误码语义都要逐项核对。在 R05-HW-09-082 的对照表中，Wi-Fi 吞吐与 RSSI 覆盖测试 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-09-082 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 无线/网络测量台架 + wifi_throughput_test() + TP3/GND | 频谱仪 + 矢量网络分析仪 + 协议分析仪 + iperf3/Wireshark 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SNIFFER_CH、示波器触发输入 与 iperf3 -c server -t 10 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-082 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_throughput_test() 与 EVM 超限。

- 兼容提醒（R05-HW-09-082）：核对 TP3/GND 复用、SNIFFER_CH/SPECTRUM_CENTER 位域与 示波器触发输入 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-09-082）

以下链接用于把 R05-HW-09-082 中的 Wi-Fi 吞吐与 RSSI 覆盖测试 与 接线故障与防呆 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 5.0 新特性与属性：队列/缓冲与背压（复盘）](/docs/software/r05-sw04-app-protocols/124-mqtt-04-08-queue-backpressure)（软件编程 · SW-04）
- [BlueZ 与蓝牙子系统阶段：低功耗/距离测量](/docs/course/r05-cr07-linux-wireless-route/061-ble-02-09-power-range-lab)（课程路线 · CR-07）
- [ESP32 classic Wi-Fi/蓝牙：电气阈值与射频功率](/docs/chips/r05-ch02-esp-wireless/021-wifi-01-17-electrical-rf-power)（芯片专栏 · CH-02）
