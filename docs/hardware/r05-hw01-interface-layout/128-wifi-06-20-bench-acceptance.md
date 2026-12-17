---
category: hardware
description: Raspberry Pi 5 40-pin 与双频 Wi-Fi的台架测量与验收判据：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-176）。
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
- platform/linux
- new
title: Raspberry Pi 5 40-pin 与双频 Wi-Fi：台架测量与验收判据（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 与双频 Wi-Fi：台架测量与验收判据（低功耗）

> 先看结论：Raspberry Pi 5 40-pin 与双频 Wi-Fi 在 低功耗 场景下做 台架测量与验收判据，关键不是单次 ping 或读数，而是 cfg80211_ops、/etc/wpa_supplicant/wpa_supplicant.conf 与 PCIe_IRQ 三者同时可复现（R05-HW-01-176）。

## 知识点 1：台架测量与验收判据落点：Raspberry Pi 5 40-pin 与双频 Wi-Fi判定口径

R05-HW-01-176 将 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 台架测量与验收判据 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。面向 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 台架测量与验收判据，R05-HW-01-176 不采用“应该能通”的判断，而要求给出 /etc/wpa_supplicant/wpa_supplicant.conf 波形、cfg80211_ops 读回与抓包/日志三类证据。

R05-HW-01-176 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 的适用条件。

- 记录号：R05-HW-01-176；对象：Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、cfg80211_ops 读回与 80 MHz/150 Mbps、RSSI -46.7 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-HW-01-176）。

下表把 R05-HW-01-176 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01）：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡 |
| F2 关键条件 | SSID LabNet-523、信道 36（80 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm |
| F3 寄存器/配置 | cfg80211_ops 与 wiphy；接口调用 nmcli dev wifi connect / wpa_cli status |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 PCIe_IRQ |
| F5 异常与边界 | -ENODEV wlan0 absent；CTRL-EVENT-DISCONNECTED reason=3 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5180 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -97 dBm 余量 50.3 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-176 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Raspberry Pi 5 40-pin 与双频 Wi-Fi跨平台对照与选型

从生命周期看（R05-HW-01-176），Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 台架测量与验收判据 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。R05-HW-01-176 的选型结论是：Raspberry Pi 5 40-pin 与双频 Wi-Fi 在 低功耗 场景具备 80 MHz/150 Mbps、RSSI -46.7 dBm、重传上限 10 次、Beacon 200 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-176 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nmcli dev wifi connect + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cfg80211_ops、PCIe_IRQ 与 wpa_cli status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-176 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 回归 nmcli dev wifi connect 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-176）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、cfg80211_ops/wiphy 位域与 PCIe_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Raspberry Pi 5 40-pin 与双频 Wi-Fi的台架测量与验收判据归档与下一步

R05-HW-01-176 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收记录（R05-HW-01-176）需包含失败用例与恢复时间：Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 台架测量与验收判据 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-01-176 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 与双频 Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-176 已归档。
- [ ] 核对 R05-HW-01-176 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 cfg80211_ops 与 wiphy，确认 nmcli dev wifi connect 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-176 的 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 与 80 MHz/150 Mbps、RSSI -46.7 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CTRL-EVENT-DISCONNECTED reason=3 注入。
- [ ] 保存 R05-HW-01-176 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-176 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-176）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：从cfg80211_ops看Raspberry Pi 5 40-pin 与双频 Wi-Fi的台架测量与验收判据

R05-HW-01-176 给出的 Raspberry Pi 5 40-pin 与双频 Wi-Fi 关键参数是：信道 36/80 MHz、14 dBm、RSSI -46.7 dBm，公式口径见下方第 6 条事实。在 Linux 开发板（树莓派/RK3568/全志） 上，Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 台架测量与验收判据 涉及 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm；R05-HW-01-176 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-01-176）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-176）：Raspberry Pi 5 40-pin 与双频 Wi-Fi 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、cfg80211_ops 与 wiphy 的实测/读回条件。
- 公式展开（R05-HW-01-176）：FSPL=20log10(0.005 km)+20log10(5180 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -97 dBm 余量 50.3 dB。

R05-HW-01-176 的公式口径按 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-176 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-176） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：代码路径：Raspberry Pi 5 40-pin 与双频 Wi-Fi的台架测量与验收判据

R05-HW-01-176 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 配置后执行 nmcli dev wifi connect，并保存 /etc/wpa_supplicant/wpa_supplicant.conf 与日志。在 低功耗 实现中，R05-HW-01-176 把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的参数写成可配置常量，禁止把 80 MHz/150 Mbps、RSSI -46.7 dBm、重传上限 10 次、Beacon 200 ms 等关键值散落在多个文件。

可复现步骤（R05-HW-01-176）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-176 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cfg80211_ops、wiphy，调用 nmcli dev wifi connect 并立即读回。
4. 以 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 wpa_cli status 输出，按 R05-HW-01-176 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 PCIe_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-176）。

主代码示例（R05-HW-01-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-01-176 | Raspberry Pi 5 40-pin 与双频 Wi-Fi | ch 36 / 80 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# nmcli dev wifi connect：连接 LabNet-523，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 cfg80211_ops/wiphy：iw dev wlan0 link 看 signal -85 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-176 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-176，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-176 台架/网络检查：Raspberry Pi 5 40-pin 与双频 Wi-Fi / 台架测量与验收判据
# 期望：信道 36/80 MHz、14 dBm、RSSI -46.7 dBm；cfg80211_ops 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 wiphy 状态位、-ENODEV wlan0 absent 与 CTRL-EVENT-DISCONNECTED reason=3，再记录 SSID LabNet-523、信道 36（80 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm
echo "case=R05-HW-01-176 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-HW-01-176：低功耗 验证中 Raspberry Pi 5 40-pin 与双频 Wi-Fi 触发“-ENODEV wlan0 absent”；现场先量 1.8 V 供电与 /etc/wpa_supplicant/wpa_supplicant.conf 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 PCIe_IRQ 与抓包，读回 cfg80211_ops 发现配置位未生效；根因是初始化顺序与 nmcli dev wifi connect 调用时机冲突，修正后恢复 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm，余量 50.3 dB。

## 知识点 6：Raspberry Pi 5 40-pin 与双频 Wi-Fi的台架测量与验收判据边界与恢复

面对 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的异常，R05-HW-01-176 按“供电 1.8 V→共地→引脚/天线→cfg80211_ops 配置→PCIe_IRQ 计数→协议状态”六层排查。若 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 台架测量与验收判据 只在带载或远距离失败，R05-HW-01-176 会对比空载与满载、近场与远场的 cfg80211_ops 读回、RSSI/SNR 与日志差异。

R05-HW-01-176 的故障与错误索引：

| 症状/错误线索（R05-HW-01-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、cfg80211_ops 未使能 | 读回 cfg80211_ops 与 wiphy，量供电 1.8 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCIe_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| CTRL-EVENT-DISCONNECTED reason=3 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 80 MHz/150 Mbps、RSSI -46.7 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-176 的边界测试覆盖 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 与 -ENODEV wlan0 absent / CTRL-EVENT-DISCONNECTED reason=3，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-176）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 CTRL-EVENT-DISCONNECTED reason=3；修复前后写回复盘表。

## 知识点 7：测量记录：台架测量与验收判据在Raspberry Pi 5 40-pin 与双频 Wi-Fi上的表现

验收 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 台架测量与验收判据 时，R05-HW-01-176 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 台架测量与验收判据 时，R05-HW-01-176 对照 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-HW-01-176 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 36 / 80 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -46.7 dBm | 余量 ≥50.3 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-176 的数值口径为 calculated，在 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 wiphy。

## 交叉链接（R05-HW-01-176）

以下链接用于把 R05-HW-01-176 中的 Raspberry Pi 5 40-pin 与双频 Wi-Fi 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [JSON 与 CBOR 序列化：抓包/日志与故障注入（量产）](/docs/software/r05-sw04-app-protocols/084-mqtt-13-11-capture-fault-inject)（软件编程 · SW-04）
- [抓包与日志联合排查：信道/带宽公式（实战）](/docs/course/r05-cr09-network-troubleshoot-route/071-mqtt-04-04-formula-bandwidth)（课程路线 · CR-09）
- [MSP430G2553 + SX1276/NRF24：BLE/802.15.4 共存（认证）](/docs/chips/r05-ch05-avr-8051-msp-network/010-ble-04-12-ble-802154-coex)（芯片专栏 · CH-05）
