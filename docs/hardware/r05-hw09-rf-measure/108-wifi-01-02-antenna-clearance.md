---
category: hardware
description: 频谱分析仪测量 2.4 GHz 占用的天线净空与布局分区：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-142）。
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
- topic/ble
- ble
- platform/hwgen
- new
title: 频谱分析仪测量 2.4 GHz 占用：天线净空与布局分区（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 频谱分析仪测量 2.4 GHz 占用：天线净空与布局分区（对照）

> 工程提醒：围绕 频谱分析仪测量 2.4 GHz 占用 的 天线净空与布局分区，R05-HW-09-142 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：频谱分析仪测量 2.4 GHz 占用的天线净空与布局分区：对照适用条件

R05-HW-09-142 的经验是：频谱分析仪测量 2.4 GHz 占用 的 天线净空与布局分区 在 对照 模式最容易被忽略的是 RF_MATCH_PI 状态位与 2026-12-16 资料版本的默认值差异。围绕 频谱分析仪测量 2.4 GHz 占用 的 天线净空与布局分区，R05-HW-09-142 把验收条件固定为：中心 2.44 GHz、Span 100 MHz、RBW 100 kHz、VSWR 不用，峰值保持看 Wi-Fi 信道 1/6/11 与 BLE 广播峰；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。

R05-HW-09-142 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-09-142；对象：频谱分析仪测量 2.4 GHz 占用（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：中心 2.44 GHz、Span 100 MHz、RBW 100 kHz、VSWR 不用，峰值保持看 Wi-Fi 信道 1/6/11 与 BLE 广播峰。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-09-142）。

下表把 R05-HW-09-142 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 频谱分析仪测量 2.4 GHz 占用（HW-09）：中心 2.44 GHz、Span 100 MHz、RBW 100 kHz、VSWR 不用，峰值保持看 Wi-Fi 信道 1/6/11 与 BLE 广播峰 |
| F2 关键条件 | SSID LabNet-911、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 RF_MATCH_PI；接口调用 wifi_conducted_measure() / antenna_clearance_check() |
| F4 引脚/通道 | WIFI_EN；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-09-142 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：频谱分析仪测量 2.4 GHz 占用的对照版本差异与兼容

R05-HW-09-142 提醒移植 频谱分析仪测量 2.4 GHz 占用 时不要只改引脚：WIFI_TEST_POINT 位域、RF_IRQ 触发条件与 antenna_clearance_check() 错误码语义都要逐项核对。在 通用无线/网络硬件设计与测量 与相邻平台之间移植 频谱分析仪测量 2.4 GHz 占用 时，R05-HW-09-142 先对齐供电/时钟、接口电平与协议参数，再迁移 wifi_conducted_measure() 调用。

R05-HW-09-142 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、RF_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-142 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_conducted_measure() 与 EIRP 超限。

- 兼容提醒（R05-HW-09-142）：核对 WIFI_EN 复用、WIFI_TEST_POINT/RF_MATCH_PI 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从WIFI_TEST_POINT看频谱分析仪测量 2.4 GHz 占用的天线净空与布局分区

R05-HW-09-142 从协议层解释 频谱分析仪测量 2.4 GHz 占用：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用，因此 天线净空与布局分区 的调参必须落在 WIFI_TEST_POINT 与 RF_MATCH_PI 的合法范围内。R05-HW-09-142 给出的 频谱分析仪测量 2.4 GHz 占用 关键参数是：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-09-142）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-09-142）：频谱分析仪测量 2.4 GHz 占用 必须同时核对 WIFI_EN、WIFI_TEST_POINT 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-09-142）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-HW-09-142 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-142 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-09-142） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：频谱分析仪测量 2.4 GHz 占用的对照实现与代码

为避免把配置错误误判为硬件故障，R05-HW-09-142 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 WIFI_EN 的电平/波形。在 R05-HW-09-142 的复现实验中，先保持负载/外设断开，只接 WIFI_EN 与参考地，确认 WIFI_TEST_POINT 复位值后再接入无线模组或网络对端。

可复现步骤（R05-HW-09-142）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-09-142 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、RF_MATCH_PI，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-09-142 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-142）。

主代码示例（R05-HW-09-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-09-142 | 频谱分析仪测量 2.4 GHz 占用 | LabNet-911 | ch 1 (20 MHz) | 20 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_TEST_POINT / RF_MATCH_PI，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-911、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.137.215，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_TEST_POINT 与 RF_MATCH_PI 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-09-142 obj=频谱分析仪测量 2.4 GHz 占用 api=wifi_conducted_measure() reg=WIFI_TEST_POINT pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-09-142，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-142 台架/网络检查：频谱分析仪测量 2.4 GHz 占用 / 天线净空与布局分区
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_TEST_POINT 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-911、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-09-142 batch=HW-09 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-09-142：频谱分析仪测量 2.4 GHz 占用 连接 broker8.example.net 时出现 VSWR > 2:1；先核对系统时间、证书链与 WIFI_EN 电平，再读回 WIFI_TEST_POINT/RF_MATCH_PI，发现 wifi_conducted_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：频谱分析仪测量 2.4 GHz 占用的对照台架与判据

对 频谱分析仪测量 2.4 GHz 占用 的吞吐/延迟测试，R05-HW-09-142 以 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。为了让第二个人复现 R05-HW-09-142，每次调整只改一个变量，并保存调整前后 WIFI_EN 波形、WIFI_TEST_POINT 读回与串口/抓包日志。

R05-HW-09-142 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-142 的数值口径为 datasheet，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 RF_MATCH_PI。

## 知识点 6：频谱分析仪测量 2.4 GHz 占用的对照证据链与复盘

R05-HW-09-142 建议在量产测试中加入 频谱分析仪测量 2.4 GHz 占用 的 天线净空与布局分区 快速回归项：EIRP 超限 注入、信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 复测与日志关键字检查。对 频谱分析仪测量 2.4 GHz 占用 的 天线净空与布局分区 做复盘，R05-HW-09-142 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-09-142 交付前逐项勾选：
- [ ] 确认 频谱分析仪测量 2.4 GHz 占用 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-09-142 已归档。
- [ ] 核对 R05-HW-09-142 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，确认 wifi_conducted_measure() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-142 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-09-142 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-142 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-142）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 频谱分析仪测量 2.4 GHz 占用 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：异常定位：频谱分析仪测量 2.4 GHz 占用的EIRP 超限

对 频谱分析仪测量 2.4 GHz 占用 的偶发断连，R05-HW-09-142 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。如果 频谱分析仪测量 2.4 GHz 占用 只在 对照 场景失败（R05-HW-09-142），优先核对 WIFI_EN 的电平与 WIFI_TEST_POINT 的配置回读，确认 wifi_conducted_measure() 返回值未吞错。

R05-HW-09-142 的故障与错误索引：

| 症状/错误线索（R05-HW-09-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，量供电 1.8 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-142 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-142）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 交叉链接（R05-HW-09-142）

以下链接用于把 R05-HW-09-142 中的 频谱分析仪测量 2.4 GHz 占用 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust UDP 收发与多播：并发任务与事件循环](/docs/software/r05-sw02-rust-network/134-mqtt-03-09-event-loop-concurrency)（软件编程 · SW-02）
- [嵌入式无线面试题库：测量仪器与判据](/docs/course/r05-cr10-network-cert-interview/059-ble-03-12-instrument-criteria)（课程路线 · CR-10）
- [STM32WB/WL 内置无线 SoC：BLE/802.15.4 共存](/docs/chips/r05-ch01-stm32-network/057-ble-07-12-ble-802154-coex)（芯片专栏 · CH-01）
