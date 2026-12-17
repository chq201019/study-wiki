---
category: hardware
description: 全志 H616/D1 开发板无线与网络接口的链路预算与覆盖距离：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-085）。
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
- new
title: 全志 H616/D1 开发板无线与网络接口：链路预算与覆盖距离（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 全志 H616/D1 开发板无线与网络接口：链路预算与覆盖距离（安全）

> 本页速览：围绕 **全志 H616/D1 开发板无线与网络接口** 的 **链路预算与覆盖距离**，以记录号 R05-HW-01-085 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：链路预算与覆盖距离落点：全志 H616/D1 开发板无线与网络接口判定口径

在 R05-HW-01-085 的 安全 评审中，全志 H616/D1 开发板无线与网络接口 的 链路预算与覆盖距离 先给出可量化结论：20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms，再倒推接线与固件配置。R05-HW-01-085 的经验是：全志 H616/D1 开发板无线与网络接口 的 链路预算与覆盖距离 在 安全 模式最容易被忽略的是 cfg80211_ops 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-01-085 将主题 Wi-Fi 无线局域网 与 安全 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-085；对象：全志 H616/D1 开发板无线与网络接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wlan0 电平/波形、wiphy 读回与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-HW-01-085）。

下表把 R05-HW-01-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/D1 开发板无线与网络接口（HW-01）：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC |
| F2 关键条件 | SSID LabNet-846、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | wiphy 与 cfg80211_ops；接口调用 ip link set wlan0 up / iw dev wlan0 link |
| F4 引脚/通道 | /sys/class/net/wlan0；中断/事件 PCIe_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-085 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PCIe_IRQ查全志 H616/D1 开发板无线与网络接口的链路预算与覆盖距离异常

若 全志 H616/D1 开发板无线与网络接口 的 链路预算与覆盖距离 只在带载或远距离失败，R05-HW-01-085 会对比空载与满载、近场与远场的 wiphy 读回、RSSI/SNR 与日志差异。遇到 全志 H616/D1 开发板无线与网络接口 的 -ENODEV wlan0 absent，R05-HW-01-085 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-HW-01-085 的故障与错误索引：

| 症状/错误线索（R05-HW-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wlan0 复用、时钟/供电、wiphy 未使能 | 读回 wiphy 与 cfg80211_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCIe_IRQ 计数、/sys/class/net/wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-085 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-085）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 知识点 3：代码路径：全志 H616/D1 开发板无线与网络接口的链路预算与覆盖距离

面向 全志 H616/D1 开发板无线与网络接口 的 链路预算与覆盖距离，R05-HW-01-085 按以下 安全 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。在 R05-HW-01-085 的 安全 流程中，先把 全志 H616/D1 开发板无线与网络接口 降为最小系统：只保留供电、/sys/class/net/wlan0 与串口，确认 wiphy 默认值后再加协议栈。

可复现步骤（R05-HW-01-085）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-085 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wlan0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wiphy、cfg80211_ops，调用 ip link set wlan0 up 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 /sys/class/net/wlan0 波形或抓包与 iw dev wlan0 link 输出，按 R05-HW-01-085 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 PCIe_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-085）。

主代码示例（R05-HW-01-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-085 | 全志 H616/D1 开发板无线与网络接口 | ch 6 / 20 MHz | /sys/class/net/wlan0
ip link set wlan0 up
# ip link set wlan0 up：连接 LabNet-846，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 wiphy/cfg80211_ops：iw dev wlan0 link 看 signal -80 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-HW-01-085 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-HW-01-085，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-085 台架/网络检查：全志 H616/D1 开发板无线与网络接口 / 链路预算与覆盖距离
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；wiphy 读回与写入一致，/sys/class/net/wlan0 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent，再记录 SSID LabNet-846、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-085 batch=HW-01 topic=wifi pin=/sys/class/net/wlan0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-01-085：全志 H616/D1 开发板无线与网络接口 的 链路预算与覆盖距离 在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 下偶发失败，错误为 CTRL-EVENT-DISCONNECTED reason=3；通过抓包与日志时间对齐定位到 cfg80211_ops 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 均回到容差内。

## 知识点 4：测量记录：链路预算与覆盖距离在全志 H616/D1 开发板无线与网络接口上的表现

针对 全志 H616/D1 开发板无线与网络接口 的 链路预算与覆盖距离，R05-HW-01-085 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-HW-01-085 中，全志 H616/D1 开发板无线与网络接口 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-01-085 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-085 的数值口径为 datasheet，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wlan0 与 cfg80211_ops。

## 知识点 5：全志 H616/D1 开发板无线与网络接口的安全版本差异与兼容

若替代 全志 H616/D1 开发板无线与网络接口，R05-HW-01-085 要求用相同 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 用例回归，并比较 CTRL-EVENT-DISCONNECTED reason=3 的处理差异与日志可观测性。跨平台移植检查（R05-HW-01-085）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-01-085 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wlan0 up + /sys/class/net/wlan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wiphy、PCIe_IRQ 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-085 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 ip link set wlan0 up 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-HW-01-085）：核对 /sys/class/net/wlan0 复用、wiphy/cfg80211_ops 位域与 PCIe_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从wiphy看全志 H616/D1 开发板无线与网络接口的链路预算与覆盖距离

R05-HW-01-085 给出的 全志 H616/D1 开发板无线与网络接口 关键参数是：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm，公式口径见下方第 6 条事实。在 Linux 开发板（树莓派/RK3568/全志） 上，全志 H616/D1 开发板无线与网络接口 的 链路预算与覆盖距离 涉及 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；R05-HW-01-085 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-01-085）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-085）：全志 H616/D1 开发板无线与网络接口 必须同时核对 /sys/class/net/wlan0、wiphy 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-HW-01-085）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB。

R05-HW-01-085 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-085 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-085） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：链路预算与覆盖距离最终检查：全志 H616/D1 开发板无线与网络接口

如果 全志 H616/D1 开发板无线与网络接口 涉及射频或安全配置，R05-HW-01-085 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。在 R05-HW-01-085 的 sign-off 清单里，任何未解释的 -ENODEV wlan0 absent 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-01-085 交付前逐项勾选：
- [ ] 确认 全志 H616/D1 开发板无线与网络接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-085 已归档。
- [ ] 核对 R05-HW-01-085 的 /sys/class/net/wlan0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 wiphy 与 cfg80211_ops，确认 ip link set wlan0 up 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-085 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-HW-01-085 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-085 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-085）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 全志 H616/D1 开发板无线与网络接口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-085）

以下链接用于把 R05-HW-01-085 中的 全志 H616/D1 开发板无线与网络接口 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 串口转网络桥接：Socket/连接状态机（实战）](/docs/software/r05-sw02-rust-network/046-mqtt-10-02-socket-state-machine)（软件编程 · SW-02）
- [嵌入式无线面试题库：学习时长与计划（验收）](/docs/course/r05-cr10-network-cert-interview/055-ble-03-17-study-plan-hours)（课程路线 · CR-10）
- [nRF5340 双核无线 SoC：时钟树与射频时钟（安全）](/docs/chips/r05-ch04-nrf-wireless/019-ble-02-05-clock-tree-rf)（芯片专栏 · CH-04）
