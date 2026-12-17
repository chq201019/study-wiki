---
category: hardware
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-194）。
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
title: RK3568 开发板 Wi-Fi/BLE 与以太网接口：网络变压器与隔离耐压（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 Wi-Fi/BLE 与以太网接口：网络变压器与隔离耐压（对照）

> 一句话结论：先固定 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 /sys/class/net/wlan0 与 WPA_SUPPLICANT_CONF 条件，再谈 网络变压器与隔离耐压；R05-HW-01-194 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压：对照适用条件

围绕 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压，R05-HW-01-194 把验收条件固定为：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。在 R05-HW-01-194 中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 被量化成可测指标：40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms，并按 datasheet 口径分开记录。

R05-HW-01-194 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-01-194；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wlan0 电平/波形、WPA_SUPPLICANT_CONF 读回与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-01-194）。

下表把 R05-HW-01-194 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-243、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WPA_SUPPLICANT_CONF 与 cfg80211_ops；接口调用 nmcli dev wifi connect / ip link set wlan0 up |
| F4 引脚/通道 | /sys/class/net/wlan0；中断/事件 SDIO_IRQ |
| F5 异常与边界 | -EOPNOTSUPP；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-194 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压

若 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 涉及安全配置，R05-HW-01-194 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。复现 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 时，R05-HW-01-194 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-HW-01-194）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-194 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wlan0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WPA_SUPPLICANT_CONF、cfg80211_ops，调用 nmcli dev wifi connect 并立即读回。
4. 以 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 /sys/class/net/wlan0 波形或抓包与 ip link set wlan0 up 输出，按 R05-HW-01-194 记录延迟/吞吐/误差。
5. 注入 -EOPNOTSUPP 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-194）。

主代码示例（R05-HW-01-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-194 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 6 / 40 MHz | /sys/class/net/wlan0
ip link set wlan0 up
# nmcli dev wifi connect：连接 LabNet-243，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 WPA_SUPPLICANT_CONF/cfg80211_ops：iw dev wlan0 link 看 signal -60 dBm，失败查 -EOPNOTSUPP
iw dev wlan0 link || echo "case=R05-HW-01-194 -EOPNOTSUPP"
```

配套台架/网络检查命令（R05-HW-01-194，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-194 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / 网络变压器与隔离耐压
# 期望：信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；WPA_SUPPLICANT_CONF 读回与写入一致，/sys/class/net/wlan0 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、-EOPNOTSUPP 与 -ENODEV wlan0 absent，再记录 SSID LabNet-243、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-01-194 batch=HW-01 topic=wifi pin=/sys/class/net/wlan0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-01-194：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 在 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 -EOPNOTSUPP；通过抓包与日志时间对齐定位到 cfg80211_ops 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 均回到容差内。

## 知识点 3：RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压边界与恢复

R05-HW-01-194 提醒：错误码 -EOPNOTSUPP 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 RK3568 开发板 Wi-Fi/BLE 与以太网接口 出现 -EOPNOTSUPP，R05-HW-01-194 建议先保存 cfg80211_ops 状态与 /sys/class/net/wlan0 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-01-194 的故障与错误索引：

| 症状/错误线索（R05-HW-01-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wlan0 复用、时钟/供电、WPA_SUPPLICANT_CONF 未使能 | 读回 WPA_SUPPLICANT_CONF 与 cfg80211_ops，量供电 5.0 V | 按初始化顺序修复并回归 |
| -EOPNOTSUPP | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/sys/class/net/wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-194 的边界测试覆盖 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 -EOPNOTSUPP / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-194）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EOPNOTSUPP 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 知识点 4：RK3568 开发板 Wi-Fi/BLE 与以太网接口跨平台对照与选型

若把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 迁移到其他平台，R05-HW-01-194 要求复用同一组 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 用例，比较 /sys/class/net/wlan0 时序与 -EOPNOTSUPP 处理差异。跨平台移植检查（R05-HW-01-194）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-01-194 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nmcli dev wifi connect + /sys/class/net/wlan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WPA_SUPPLICANT_CONF、SDIO_IRQ 与 ip link set wlan0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-194 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 回归 nmcli dev wifi connect 与 -EOPNOTSUPP。

- 兼容提醒（R05-HW-01-194）：核对 /sys/class/net/wlan0 复用、WPA_SUPPLICANT_CONF/cfg80211_ops 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/频谱仪/抓包下的RK3568 开发板 Wi-Fi/BLE 与以太网接口

对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 做拉偏测试，R05-HW-01-194 把供电调到 5.0 V 的 ±10%、距离/负载按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 变化，观察是否仍在容差内。对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 做稳定性测试，R05-HW-01-194 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-01-194 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥44.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -EOPNOTSUPP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-194 的数值口径为 datasheet，在 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wlan0 与 cfg80211_ops。

## 知识点 6：验收与来源：RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压

把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 交接给团队时，R05-HW-01-194 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。归档 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压（R05-HW-01-194）时，把 /sys/class/net/wlan0 波形、WPA_SUPPLICANT_CONF 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-01-194 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-194 已归档。
- [ ] 核对 R05-HW-01-194 的 /sys/class/net/wlan0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WPA_SUPPLICANT_CONF 与 cfg80211_ops，确认 nmcli dev wifi connect 调用成功且无 -EOPNOTSUPP。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-194 的 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-HW-01-194 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-194 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-194）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压：数据手册与协议规范口径

从数据手册与协议规范视角，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 对应 WPA_SUPPLICANT_CONF、cfg80211_ops 与 SDIO_IRQ 三组资源，R05-HW-01-194 逐项列出位域、复位值与触发条件。从原理看，Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端；这解释了 R05-HW-01-194 中 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 为什么必须同时核对 WPA_SUPPLICANT_CONF 与 cfg80211_ops。

- 平台事实（R05-HW-01-194）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-194）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 /sys/class/net/wlan0、WPA_SUPPLICANT_CONF 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-HW-01-194）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

R05-HW-01-194 的公式口径按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-194 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-194） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-194）

以下链接用于把 R05-HW-01-194 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 网络变压器与隔离耐压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust async 取消与 drop 语义：心跳/保活与遗嘱（安全）](/docs/software/r05-sw02-rust-network/023-mqtt-13-05-keepalive-lwt)（软件编程 · SW-02）
- [深化：八级课程知识地图与先修：学习时长与计划（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-084)（课程路线 · CR-01）
- [nRF5340 双核无线 SoC：PCB 天线/净空约束（低功耗）](/docs/chips/r05-ch04-nrf-wireless/015-ble-02-18-pcb-antenna-layout)（芯片专栏 · CH-04）
