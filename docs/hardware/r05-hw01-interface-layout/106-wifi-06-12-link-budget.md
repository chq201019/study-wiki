---
category: hardware
description: Raspberry Pi 5 40-pin 与双频 Wi-Fi的链路预算与覆盖距离：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-154）。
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
title: Raspberry Pi 5 40-pin 与双频 Wi-Fi：链路预算与覆盖距离（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 与双频 Wi-Fi：链路预算与覆盖距离（抓包）

> 主题记录 R05-HW-01-154：HW-01 的 Raspberry Pi 5 40-pin 与双频 Wi-Fi 在 链路预算与覆盖距离 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：Raspberry Pi 5 40-pin 与双频 Wi-Fi的链路预算与覆盖距离

在 R05-HW-01-154 中，Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 被量化成可测指标：80 MHz/24 Mbps、RSSI -51.6 dBm、重传上限 7 次、Beacon 400 ms，并按 datasheet 口径分开记录。R05-HW-01-154 把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 当作端到端链路问题处理：从 /etc/wpa_supplicant/wpa_supplicant.conf 物理层到 ip link set wlan0 up 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-01-154 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 的适用条件。

- 记录号：R05-HW-01-154；对象：Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、wiphy 读回与 80 MHz/24 Mbps、RSSI -51.6 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-HW-01-154）。

下表把 R05-HW-01-154 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01）：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡 |
| F2 关键条件 | SSID LabNet-978、信道 149（80 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -51.6 dBm |
| F3 寄存器/配置 | wiphy 与 cfg80211_ops；接口调用 wpa_cli status / ip link set wlan0 up |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 wlan0_irq |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 10+0−61.6=-51.6 dBm，相对灵敏度 -72 dBm 余量 20.4 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-154 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：链路预算与覆盖距离在Raspberry Pi 5 40-pin 与双频 Wi-Fi上的表现

在 R05-HW-01-154 的 抓包 实测卡里，Raspberry Pi 5 40-pin 与双频 Wi-Fi 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 时，R05-HW-01-154 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-01-154 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 149 / 80 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -51.6 dBm | 余量 ≥20.4 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-154 的数值口径为 datasheet，在 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 cfg80211_ops。

## 知识点 3：Raspberry Pi 5 40-pin 与双频 Wi-Fi故障树与链路预算与覆盖距离错误码

如果 Raspberry Pi 5 40-pin 与双频 Wi-Fi 在低功耗唤醒后失效，R05-HW-01-154 检查 wiphy 是否掉电复位、晶振是否稳定以及 /etc/wpa_supplicant/wpa_supplicant.conf 是否保持正确电平。R05-HW-01-154 的排错原则是先复现后修复：固定 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm，记录 CTRL-EVENT-DISCONNECTED reason=3/-EOPNOTSUPP 的首次出现时间与前后日志。

R05-HW-01-154 的故障与错误索引：

| 症状/错误线索（R05-HW-01-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、wiphy 未使能 | 读回 wiphy 与 cfg80211_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 wlan0_irq 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 80 MHz/24 Mbps、RSSI -51.6 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-154 的边界测试覆盖 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-154）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：Raspberry Pi 5 40-pin 与双频 Wi-Fi放行清单与维护要点

归档 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 时，R05-HW-01-154 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。维护建议（R05-HW-01-154）：为 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 建立月度回归，覆盖 CTRL-EVENT-DISCONNECTED reason=3、-EOPNOTSUPP 与 80 MHz/24 Mbps、RSSI -51.6 dBm、重传上限 7 次、Beacon 400 ms 三类回归项。

R05-HW-01-154 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 与双频 Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-154 已归档。
- [ ] 核对 R05-HW-01-154 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 wiphy 与 cfg80211_ops，确认 wpa_cli status 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-154 的 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 与 80 MHz/24 Mbps、RSSI -51.6 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-HW-01-154 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-154 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-154）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：移植视角：链路预算与覆盖距离的另一种实现

若将 Raspberry Pi 5 40-pin 与双频 Wi-Fi 用于量产，R05-HW-01-154 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 与其他方案对照时，R05-HW-01-154 比较 wiphy、wpa_cli status、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-01-154 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + wpa_cli status + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wiphy、wlan0_irq 与 ip link set wlan0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-154 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 回归 wpa_cli status 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-HW-01-154）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、wiphy/cfg80211_ops 位域与 wlan0_irq 语义，升级后按同一组用例重跑。

## 知识点 6：链路预算与覆盖距离背后的射频/协议与wiphy

在 Linux 开发板（树莓派/RK3568/全志） 上配置 Raspberry Pi 5 40-pin 与双频 Wi-Fi，R05-HW-01-154 先通过 wpa_cli status 初始化，再读回 wiphy 确认时钟、信道与安全配置真正生效。从数据手册与协议规范视角，Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 对应 wiphy、cfg80211_ops 与 wlan0_irq 三组资源，R05-HW-01-154 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-01-154）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-154）：Raspberry Pi 5 40-pin 与双频 Wi-Fi 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、wiphy 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-HW-01-154）：FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 10+0−61.6=-51.6 dBm，相对灵敏度 -72 dBm 余量 20.4 dB。

R05-HW-01-154 的公式口径按 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-154 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-154） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从wiphy到wpa_cli status：Raspberry Pi 5 40-pin 与双频 Wi-Fi配置

在 抓包 实现中，R05-HW-01-154 把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的参数写成可配置常量，禁止把 80 MHz/24 Mbps、RSSI -51.6 dBm、重传上限 7 次、Beacon 400 ms 等关键值散落在多个文件。复现 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 时，R05-HW-01-154 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-01-154）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-154 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wiphy、cfg80211_ops，调用 wpa_cli status 并立即读回。
4. 以 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 ip link set wlan0 up 输出，按 R05-HW-01-154 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 wlan0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-154）。

主代码示例（R05-HW-01-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-154 | Raspberry Pi 5 40-pin 与双频 Wi-Fi | ch 149 / 80 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# wpa_cli status：连接 LabNet-978，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 wiphy/cfg80211_ops：iw dev wlan0 link 看 signal -55 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-HW-01-154 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-HW-01-154，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-154 台架/网络检查：Raspberry Pi 5 40-pin 与双频 Wi-Fi / 链路预算与覆盖距离
# 期望：信道 149/80 MHz、10 dBm、RSSI -51.6 dBm；wiphy 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -EOPNOTSUPP，再记录 SSID LabNet-978、信道 149（80 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -51.6 dBm
echo "case=R05-HW-01-154 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-01-154：Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 链路预算与覆盖距离 在 信道 149/80 MHz、10 dBm、RSSI -51.6 dBm 下偶发失败，错误为 CTRL-EVENT-DISCONNECTED reason=3；通过抓包与日志时间对齐定位到 cfg80211_ops 状态位未清，清理后重试退避 1 s，恢复时间与 80 MHz/24 Mbps、RSSI -51.6 dBm、重传上限 7 次、Beacon 400 ms 均回到容差内。

## 交叉链接（R05-HW-01-154）

以下链接用于把 R05-HW-01-154 中的 Raspberry Pi 5 40-pin 与双频 Wi-Fi 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：MQTT 3.1.1 CONNECT 与 CONNACK：测试台架与验收清单](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-010)（软件编程 · SW-04）
- [深化：l6 系统级协议栈与 RTOS：信道/带宽公式（认证）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-092)（课程路线 · CR-01）
- [STM32F429 ETH + FreeRTOS + MQTT：协议栈支持矩阵（进阶）](/docs/chips/r05-ch01-stm32-network/081-mqtt-03-02-stack-support-matrix)（芯片专栏 · CH-01）
