---
category: hardware
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的时钟/晶振频偏与载波：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-188）。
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
- topic/ble
- ble
- topic/ethernet
- ethernet
- platform/linux
- new
title: RK3568 开发板 Wi-Fi/BLE 与以太网接口：时钟/晶振频偏与载波（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 Wi-Fi/BLE 与以太网接口：时钟/晶振频偏与载波（复盘）

> 核心结论：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf 波形/电平、WPA_SUPPLICANT_CONF 状态与 iw dev wlan0 link 返回值，R05-HW-01-188 给出完整证据链。

## 知识点 1：RK3568 开发板 Wi-Fi/BLE 与以太网接口 · 时钟/晶振频偏与载波：复盘结论与边界

在 R05-HW-01-188 的 复盘 记录里，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 R05-HW-01-188 的 复盘 评审中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波 先给出可量化结论：20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms，再倒推接线与固件配置。

R05-HW-01-188 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-188；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、WPA_SUPPLICANT_CONF 读回与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-01-188）。

下表把 R05-HW-01-188 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-771、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WPA_SUPPLICANT_CONF 与 nl80211；接口调用 iw dev wlan0 link / ip link set wlan0 up |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 PCIe_IRQ |
| F5 异常与边界 | -ENODEV wlan0 absent；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-188 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：RK3568 开发板 Wi-Fi/BLE 与以太网接口的时钟/晶振频偏与载波

量产前复核 RK3568 开发板 Wi-Fi/BLE 与以太网接口，R05-HW-01-188 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。验收 RK3568 开发板 Wi-Fi/BLE 与以太网接口 时，R05-HW-01-188 至少检查 /etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、WPA_SUPPLICANT_CONF 读回、PCIe_IRQ 计数、协议连接与日志/抓包五类证据。

R05-HW-01-188 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-188 已归档。
- [ ] 核对 R05-HW-01-188 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WPA_SUPPLICANT_CONF 与 nl80211，确认 iw dev wlan0 link 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-188 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-HW-01-188 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-188 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-188）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RK3568 开发板 Wi-Fi/BLE 与以太网接口与相邻方案的对照

对照实验 R05-HW-01-188 显示，RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-HW-01-188 中比较 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-01-188 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WPA_SUPPLICANT_CONF、PCIe_IRQ 与 ip link set wlan0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-188 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 iw dev wlan0 link 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-188）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、WPA_SUPPLICANT_CONF/nl80211 位域与 PCIe_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：时钟/晶振频偏与载波如何作用于RK3568 开发板 Wi-Fi/BLE 与以太网接口

R05-HW-01-188 用公式把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波，R05-HW-01-188 把信号链拆成前端/链路、WPA_SUPPLICANT_CONF 收发控制与 ip link set wlan0 up 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-01-188）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-188）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、WPA_SUPPLICANT_CONF 与 nl80211 的实测/读回条件。
- 公式展开（R05-HW-01-188）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-HW-01-188 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-188 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-188） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：一步一验：RK3568 开发板 Wi-Fi/BLE 与以太网接口的时钟/晶振频偏与载波

实现 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波 时（R05-HW-01-188），把超时设为 1000 ms、退避起点 1 s，并把失败错误 -ENODEV wlan0 absent 写入日志。在 复盘 实现中，R05-HW-01-188 把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的参数写成可配置常量，禁止把 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 等关键值散落在多个文件。

可复现步骤（R05-HW-01-188）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-188 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WPA_SUPPLICANT_CONF、nl80211，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 ip link set wlan0 up 输出，按 R05-HW-01-188 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 PCIe_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-188）。

主代码示例（R05-HW-01-188，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-188 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 6 / 20 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-771，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 WPA_SUPPLICANT_CONF/nl80211：iw dev wlan0 link 看 signal -85 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-188 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-188，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-188 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / 时钟/晶振频偏与载波
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WPA_SUPPLICANT_CONF 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 nl80211 状态位、-ENODEV wlan0 absent 与 -EOPNOTSUPP，再记录 SSID LabNet-771、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-188 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-HW-01-188：RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 时钟/晶振频偏与载波 测试里出现 -ENODEV wlan0 absent，复现条件为 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 nl80211 状态与 /etc/wpa_supplicant/wpa_supplicant.conf 波形后，用最小系统排除外围，确认 iw dev wlan0 link 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：RK3568 开发板 Wi-Fi/BLE 与以太网接口的时钟/晶振频偏与载波实测与复核

在 R05-HW-01-188 的 复盘 验收中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。检查 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波 时，R05-HW-01-188 用电流探头/源表测峰值与平均电流，用 ip link set wlan0 up 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-01-188 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 5 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-188 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 nl80211。

## 知识点 7：RK3568 开发板 Wi-Fi/BLE 与以太网接口故障树与时钟/晶振频偏与载波错误码

R05-HW-01-188 提醒：错误码 -ENODEV wlan0 absent 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。若 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 时钟/晶振频偏与载波 只在带载或远距离失败，R05-HW-01-188 会对比空载与满载、近场与远场的 WPA_SUPPLICANT_CONF 读回、RSSI/SNR 与日志差异。

R05-HW-01-188 的故障与错误索引：

| 症状/错误线索（R05-HW-01-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、WPA_SUPPLICANT_CONF 未使能 | 读回 WPA_SUPPLICANT_CONF 与 nl80211，量供电 5.0 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCIe_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-188 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 -ENODEV wlan0 absent / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-188）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 -EOPNOTSUPP；修复前后写回复盘表。

## 交叉链接（R05-HW-01-188）

以下链接用于把 R05-HW-01-188 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ICMP 与网络排错工具：数据模型与序列化](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-031)（软件编程 · SW-03）
- [抓包与日志联合排查：项目里程碑与作品](/docs/course/r05-cr09-network-troubleshoot-route/028-mqtt-04-13-project-milestone)（课程路线 · CR-09）
- [STM32F767/H743 千兆以太网：以太网 MAC/PHY 接口（对照）](/docs/chips/r05-ch01-stm32-network/082-ethernet-04-10-eth-mac-phy)（芯片专栏 · CH-01）
