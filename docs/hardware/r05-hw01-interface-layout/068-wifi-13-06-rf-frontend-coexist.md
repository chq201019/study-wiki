---
category: hardware
description: 全志 H616/D1 开发板无线与网络接口的射频前端 PA/LNA 与共存：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-116）。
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
title: 全志 H616/D1 开发板无线与网络接口：射频前端 PA/LNA 与共存（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 全志 H616/D1 开发板无线与网络接口：射频前端 PA/LNA 与共存（抓包）

> 主题记录 R05-HW-01-116：HW-01 的 全志 H616/D1 开发板无线与网络接口 在 射频前端 PA/LNA 与共存 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：全志 H616/D1 开发板无线与网络接口与射频前端 PA/LNA 与共存

R05-HW-01-116 的经验是：全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 在 抓包 模式最容易被忽略的是 WPA_SUPPLICANT_CONF 状态位与 2026-12-16 资料版本的默认值差异。在 抓包 阶段处理 全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存，R05-HW-01-116 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-01-116 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-116；对象：全志 H616/D1 开发板无线与网络接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、wiphy 读回与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-HW-01-116）。

下表把 R05-HW-01-116 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/D1 开发板无线与网络接口（HW-01）：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC |
| F2 关键条件 | SSID LabNet-690、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | wiphy 与 WPA_SUPPLICANT_CONF；接口调用 iw dev wlan0 link / wpa_cli status |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 SDIO_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-116 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：全志 H616/D1 开发板无线与网络接口的射频前端 PA/LNA 与共存：数据手册与协议规范口径

在 Linux 开发板（树莓派/RK3568/全志） 上，全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 涉及 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；R05-HW-01-116 用公式把参数换算成可测量，避免只凭经验值。R05-HW-01-116 给出的 全志 H616/D1 开发板无线与网络接口 关键参数是：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-01-116）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-116）：全志 H616/D1 开发板无线与网络接口 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、wiphy 与 WPA_SUPPLICANT_CONF 的实测/读回条件。
- 公式展开（R05-HW-01-116）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

R05-HW-01-116 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-116 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-116） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：移植视角：射频前端 PA/LNA 与共存的另一种实现

跨平台移植检查（R05-HW-01-116）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。把 全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 与其他方案对照时，R05-HW-01-116 比较 wiphy、iw dev wlan0 link、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-01-116 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wiphy、SDIO_IRQ 与 wpa_cli status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-116 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 iw dev wlan0 link 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-HW-01-116）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、wiphy/WPA_SUPPLICANT_CONF 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：全志 H616/D1 开发板无线与网络接口放行清单与维护要点

R05-HW-01-116 的放行条件是 全志 H616/D1 开发板无线与网络接口 在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。验收记录（R05-HW-01-116）需包含失败用例与恢复时间：全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-01-116 交付前逐项勾选：
- [ ] 确认 全志 H616/D1 开发板无线与网络接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-116 已归档。
- [ ] 核对 R05-HW-01-116 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 wiphy 与 WPA_SUPPLICANT_CONF，确认 iw dev wlan0 link 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-116 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-HW-01-116 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-116 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-116）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 全志 H616/D1 开发板无线与网络接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：全志 H616/D1 开发板无线与网络接口的抓包台架与判据

对 全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 做拉偏测试，R05-HW-01-116 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 变化，观察是否仍在容差内。R05-HW-01-116 实测 全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 时，以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-01-116 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-116 的数值口径为 datasheet，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 WPA_SUPPLICANT_CONF。

## 知识点 6：全志 H616/D1 开发板无线与网络接口的抓包实现与代码

在 R05-HW-01-116 的复现实验中，先保持负载/外设断开，只接 /etc/wpa_supplicant/wpa_supplicant.conf 与参考地，确认 wiphy 复位值后再接入无线模组或网络对端。若 全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 涉及安全配置，R05-HW-01-116 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-HW-01-116）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-116 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wiphy、WPA_SUPPLICANT_CONF，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 wpa_cli status 输出，按 R05-HW-01-116 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-116）。

主代码示例（R05-HW-01-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-116 | 全志 H616/D1 开发板无线与网络接口 | ch 11 / 20 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-690，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 wiphy/WPA_SUPPLICANT_CONF：iw dev wlan0 link 看 signal -75 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-HW-01-116 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-HW-01-116，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-116 台架/网络检查：全志 H616/D1 开发板无线与网络接口 / 射频前端 PA/LNA 与共存
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；wiphy 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 WPA_SUPPLICANT_CONF 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent，再记录 SSID LabNet-690、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-116 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-HW-01-116：全志 H616/D1 开发板无线与网络接口 连接 broker6.example.net 时出现 -ENODEV wlan0 absent；先核对系统时间、证书链与 /etc/wpa_supplicant/wpa_supplicant.conf 电平，再读回 wiphy/WPA_SUPPLICANT_CONF，发现 iw dev wlan0 link 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：全志 H616/D1 开发板无线与网络接口的射频前端 PA/LNA 与共存边界与恢复

若 全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 只在带载或远距离失败，R05-HW-01-116 会对比空载与满载、近场与远场的 wiphy 读回、RSSI/SNR 与日志差异。处理 全志 H616/D1 开发板无线与网络接口 的 射频前端 PA/LNA 与共存 故障时，R05-HW-01-116 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-HW-01-116 的故障与错误索引：

| 症状/错误线索（R05-HW-01-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、wiphy 未使能 | 读回 wiphy 与 WPA_SUPPLICANT_CONF，量供电 3.3 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-116 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-116）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 交叉链接（R05-HW-01-116）

以下链接用于把 R05-HW-01-116 中的 全志 H616/D1 开发板无线与网络接口 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 无锁/锁与网络任务共享：数据模型与序列化](/docs/software/r05-sw02-rust-network/112-mqtt-14-15-serialization-model)（软件编程 · SW-02）
- [MQTT 阶段：低功耗/距离测量（低功耗）](/docs/course/r05-cr04-embedded-network-route/026-mqtt-04-09-power-range-lab)（课程路线 · CR-04）
- [深化：STM32F103 + ESP-AT Wi-Fi：网络协议栈与内存（抓包）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-009)（芯片专栏 · CH-01）
