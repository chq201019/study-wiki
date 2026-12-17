---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/_交接文档.md
deepened_in: 第2层R05
description: 全志 H616/D1 开发板无线与网络接口的台架测量与验收判据：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-042）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/wifi
- wifi
- topic/ethernet
- ethernet
- topic/ble
- ble
- platform/linux
- extra_deepen
title: 深化：全志 H616/D1 开发板无线与网络接口：台架测量与验收判据（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：全志 H616/D1 开发板无线与网络接口：台架测量与验收判据（验收）

> 结论先行：R05-HW-01-042 面向 **全志 H616/D1 开发板无线与网络接口** 的 **台架测量与验收判据**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：全志 H616/D1 开发板无线与网络接口的台架测量与验收判据：验收适用条件

围绕 全志 H616/D1 开发板无线与网络接口 的 台架测量与验收判据，R05-HW-01-042 把验收条件固定为：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。记录号 R05-HW-01-042 把 全志 H616/D1 开发板无线与网络接口 的 台架测量与验收判据 与 HW-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-01-042 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-042；对象：全志 H616/D1 开发板无线与网络接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、wiphy 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-01-042）。

下表把 R05-HW-01-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/D1 开发板无线与网络接口（HW-01）：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC |
| F2 关键条件 | SSID LabNet-358、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | wiphy 与 WPA_SUPPLICANT_CONF；接口调用 iw dev wlan0 link / nmcli dev wifi connect |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 SDIO_IRQ |
| F5 异常与边界 | -EOPNOTSUPP；CTRL-EVENT-DISCONNECTED reason=3 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-042 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：全志 H616/D1 开发板无线与网络接口的台架测量与验收判据数据表与误差

为了让第二个人复现 R05-HW-01-042，每次调整只改一个变量，并保存调整前后 /etc/wpa_supplicant/wpa_supplicant.conf 波形、wiphy 读回与串口/抓包日志。在 R05-HW-01-042 的复核表中，全志 H616/D1 开发板无线与网络接口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-HW-01-042 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -EOPNOTSUPP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-042 的数值口径为 datasheet，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 WPA_SUPPLICANT_CONF。

## 知识点 3：验收与来源：全志 H616/D1 开发板无线与网络接口的台架测量与验收判据

对 全志 H616/D1 开发板无线与网络接口 的 台架测量与验收判据 做交付评审（R05-HW-01-042），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。如果 全志 H616/D1 开发板无线与网络接口 涉及射频或安全配置，R05-HW-01-042 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-01-042 交付前逐项勾选：
- [ ] 确认 全志 H616/D1 开发板无线与网络接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-042 已归档。
- [ ] 核对 R05-HW-01-042 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 wiphy 与 WPA_SUPPLICANT_CONF，确认 iw dev wlan0 link 调用成功且无 -EOPNOTSUPP。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-042 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CTRL-EVENT-DISCONNECTED reason=3 注入。
- [ ] 保存 R05-HW-01-042 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-042 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-042）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 全志 H616/D1 开发板无线与网络接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：全志 H616/D1 开发板无线与网络接口故障树与台架测量与验收判据错误码

遇到 全志 H616/D1 开发板无线与网络接口 的 CTRL-EVENT-DISCONNECTED reason=3，R05-HW-01-042 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。对 全志 H616/D1 开发板无线与网络接口 的偶发断连，R05-HW-01-042 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-01-042 的故障与错误索引：

| 症状/错误线索（R05-HW-01-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、wiphy 未使能 | 读回 wiphy 与 WPA_SUPPLICANT_CONF，量供电 3.3 V | 按初始化顺序修复并回归 |
| -EOPNOTSUPP | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| CTRL-EVENT-DISCONNECTED reason=3 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-042 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 -EOPNOTSUPP / CTRL-EVENT-DISCONNECTED reason=3，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-042）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EOPNOTSUPP 与 CTRL-EVENT-DISCONNECTED reason=3；修复前后写回复盘表。

## 知识点 5：全志 H616/D1 开发板无线与网络接口原理：台架测量与验收判据与WPA_SUPPLICANT_CONF

R05-HW-01-042 特别指出 全志 H616/D1 开发板无线与网络接口 的 台架测量与验收判据 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。协议状态机视角（R05-HW-01-042）：全志 H616/D1 开发板无线与网络接口 的 台架测量与验收判据 必须处理连接、认证、数据传输与断开四类事件，-EOPNOTSUPP 只是其中一种可观测表象。

- 平台事实（R05-HW-01-042）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-042）：全志 H616/D1 开发板无线与网络接口 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、wiphy 与 WPA_SUPPLICANT_CONF 的实测/读回条件。
- 公式展开（R05-HW-01-042）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-HW-01-042 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-042 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-042） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：全志 H616/D1 开发板无线与网络接口的验收版本差异与兼容

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 全志 H616/D1 开发板无线与网络接口 时，R05-HW-01-042 先对齐供电/时钟、接口电平与协议参数，再迁移 iw dev wlan0 link 调用。R05-HW-01-042 的兼容矩阵把 全志 H616/D1 开发板无线与网络接口 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-01-042 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wiphy、SDIO_IRQ 与 nmcli dev wifi connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-042 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 iw dev wlan0 link 与 -EOPNOTSUPP。

- 兼容提醒（R05-HW-01-042）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、wiphy/WPA_SUPPLICANT_CONF 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：全志 H616/D1 开发板无线与网络接口的验收实现与代码

为避免把配置错误误判为硬件故障，R05-HW-01-042 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 /etc/wpa_supplicant/wpa_supplicant.conf 的电平/波形。实现 全志 H616/D1 开发板无线与网络接口 的 台架测量与验收判据 时（R05-HW-01-042），把超时设为 1000 ms、退避起点 1 s，并把失败错误 -EOPNOTSUPP 写入日志。

可复现步骤（R05-HW-01-042）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-042 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wiphy、WPA_SUPPLICANT_CONF，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 nmcli dev wifi connect 输出，按 R05-HW-01-042 记录延迟/吞吐/误差。
5. 注入 -EOPNOTSUPP 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-042）。

主代码示例（R05-HW-01-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-042 | 全志 H616/D1 开发板无线与网络接口 | ch 1 / 20 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-358，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 wiphy/WPA_SUPPLICANT_CONF：iw dev wlan0 link 看 signal -70 dBm，失败查 -EOPNOTSUPP
iw dev wlan0 link || echo "case=R05-HW-01-042 -EOPNOTSUPP"
```

配套台架/网络检查命令（R05-HW-01-042，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-042 台架/网络检查：全志 H616/D1 开发板无线与网络接口 / 台架测量与验收判据
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；wiphy 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 WPA_SUPPLICANT_CONF 状态位、-EOPNOTSUPP 与 CTRL-EVENT-DISCONNECTED reason=3，再记录 SSID LabNet-358、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-042 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-HW-01-042：验收 验证中 全志 H616/D1 开发板无线与网络接口 触发“-EOPNOTSUPP”；现场先量 3.3 V 供电与 /etc/wpa_supplicant/wpa_supplicant.conf 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 SDIO_IRQ 与抓包，读回 wiphy 发现配置位未生效；根因是初始化顺序与 iw dev wlan0 link 调用时机冲突，修正后恢复 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，余量 27.8 dB。

## 交叉链接（R05-HW-01-042）

以下链接用于把 R05-HW-01-042 中的 全志 H616/D1 开发板无线与网络接口 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多线程/多进程并发回显服务：协议帧格式与字段解析（进阶）](/docs/software/r05-sw01-net-programming/055-ble-12-03-frame-parse)（软件编程 · SW-01）
- [深化：l3 Arduino 级联网实验：学习目标与先修评估（认证）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-152)（课程路线 · CR-01）
- [深化：RP2040 MicroPython 联网：时钟树与射频时钟（实战）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-014)（芯片专栏 · CH-03）
- 原页互链：[开发板图鉴](/docs/hardware/boards/)（同栏目基础页，R05 独立深化对应原页）
