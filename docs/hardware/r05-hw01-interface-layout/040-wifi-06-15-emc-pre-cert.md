---
category: hardware
description: Raspberry Pi 5 40-pin 与双频 Wi-Fi的EMC 预测试与认证项：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-088）。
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
title: Raspberry Pi 5 40-pin 与双频 Wi-Fi：EMC 预测试与认证项（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 与双频 Wi-Fi：EMC 预测试与认证项（量产）

> 阅读提示：R05-HW-01-088 属于 硬件开发 · HW-01「开发板无线/网络接口与排针天线布局入门」，聚焦 Wi-Fi 无线局域网，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Raspberry Pi 5 40-pin 与双频 Wi-Fi的EMC 预测试与认证项（R05-HW-01-088）

在 R05-HW-01-088 的 量产 评审中，Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 EMC 预测试与认证项 先给出可量化结论：80 MHz/12 Mbps、RSSI -43.7 dBm、重传上限 7 次、Beacon 400 ms，再倒推接线与固件配置。R05-HW-01-088 将 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 EMC 预测试与认证项 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-01-088 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 的适用条件。

- 记录号：R05-HW-01-088；对象：Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/wlan_pwr 电平/波形、wiphy 读回与 80 MHz/12 Mbps、RSSI -43.7 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-HW-01-088）。

下表把 R05-HW-01-088 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01）：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡 |
| F2 关键条件 | SSID LabNet-379、信道 40（80 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -43.7 dBm |
| F3 寄存器/配置 | wiphy 与 WPA_SUPPLICANT_CONF；接口调用 ip link set wlan0 up / nmcli dev wifi connect |
| F4 引脚/通道 | GPIO23/wlan_pwr；中断/事件 SDIO_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 17+0−60.7=-43.7 dBm，相对灵敏度 -72 dBm 余量 28.3 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-088 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：EMC 预测试与认证项最终检查：Raspberry Pi 5 40-pin 与双频 Wi-Fi

归档 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 EMC 预测试与认证项（R05-HW-01-088）时，把 GPIO23/wlan_pwr 波形、wiphy 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。面向后续维护，R05-HW-01-088 在文档中写明 wiphy 的敏感位、GPIO23/wlan_pwr 的复用冲突与 CTRL-EVENT-DISCONNECTED reason=3 的恢复步骤，避免误改。

R05-HW-01-088 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 与双频 Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-088 已归档。
- [ ] 核对 R05-HW-01-088 的 GPIO23/wlan_pwr 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 wiphy 与 WPA_SUPPLICANT_CONF，确认 ip link set wlan0 up 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-088 的 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 与 80 MHz/12 Mbps、RSSI -43.7 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-HW-01-088 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-088 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-088）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Raspberry Pi 5 40-pin 与双频 Wi-Fi原理与EMC 预测试与认证项机制

在 Linux 开发板（树莓派/RK3568/全志） 上，Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 EMC 预测试与认证项 涉及 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm；R05-HW-01-088 用公式把参数换算成可测量，避免只凭经验值。R05-HW-01-088 指出 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 EMC 预测试与认证项 的核心折中是功耗、带宽与可靠性：80 MHz/12 Mbps、RSSI -43.7 dBm、重传上限 7 次、Beacon 400 ms 三个指标需同时标定条件。

- 平台事实（R05-HW-01-088）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-088）：Raspberry Pi 5 40-pin 与双频 Wi-Fi 必须同时核对 GPIO23/wlan_pwr、wiphy 与 WPA_SUPPLICANT_CONF 的实测/读回条件。
- 公式展开（R05-HW-01-088）：FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 17+0−60.7=-43.7 dBm，相对灵敏度 -72 dBm 余量 28.3 dB。

R05-HW-01-088 的公式口径按 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-088 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-088） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Raspberry Pi 5 40-pin 与双频 Wi-Fi的EMC 预测试与认证项：期望值、容差与实测位

R05-HW-01-088 要求 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的测试报告列出失败样本与复现步骤，特别是 CTRL-EVENT-DISCONNECTED reason=3 出现时的 GPIO23/wlan_pwr 波形与 WPA_SUPPLICANT_CONF 状态。R05-HW-01-088 对 Raspberry Pi 5 40-pin 与双频 Wi-Fi 做拉偏：供电 ±10%、距离/负载按 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-01-088 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 40 / 80 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -43.7 dBm | 余量 ≥28.3 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-088 的数值口径为 calculated，在 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO23/wlan_pwr 与 WPA_SUPPLICANT_CONF。

## 知识点 5：Raspberry Pi 5 40-pin 与双频 Wi-Fi在带宽、功耗与覆盖间的权衡

若替代 Raspberry Pi 5 40-pin 与双频 Wi-Fi，R05-HW-01-088 要求用相同 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 用例回归，并比较 CTRL-EVENT-DISCONNECTED reason=3 的处理差异与日志可观测性。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Raspberry Pi 5 40-pin 与双频 Wi-Fi 时，R05-HW-01-088 先对齐供电/时钟、接口电平与协议参数，再迁移 ip link set wlan0 up 调用。

R05-HW-01-088 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wlan0 up + GPIO23/wlan_pwr | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wiphy、SDIO_IRQ 与 nmcli dev wifi connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-088 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 回归 ip link set wlan0 up 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-HW-01-088）：核对 GPIO23/wlan_pwr 复用、wiphy/WPA_SUPPLICANT_CONF 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Raspberry Pi 5 40-pin 与双频 Wi-Fi故障树与EMC 预测试与认证项错误码

如果 Raspberry Pi 5 40-pin 与双频 Wi-Fi 出现 CTRL-EVENT-DISCONNECTED reason=3，R05-HW-01-088 建议先保存 WPA_SUPPLICANT_CONF 状态与 GPIO23/wlan_pwr 波形/抓包，再用最小配置复现以隔离外围电路。当 Raspberry Pi 5 40-pin 与双频 Wi-Fi 读数跳动或通信异常，R05-HW-01-088 优先检查供电去耦与地回流，再核对天线/匹配与 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 是否越界。

R05-HW-01-088 的故障与错误索引：

| 症状/错误线索（R05-HW-01-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO23/wlan_pwr 复用、时钟/供电、wiphy 未使能 | 读回 wiphy 与 WPA_SUPPLICANT_CONF，量供电 5.0 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、GPIO23/wlan_pwr 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 80 MHz/12 Mbps、RSSI -43.7 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-088 的边界测试覆盖 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-088）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 7：一步一验：Raspberry Pi 5 40-pin 与双频 Wi-Fi的EMC 预测试与认证项

下面代码块给出 Raspberry Pi 5 40-pin 与双频 Wi-Fi 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-HW-01-088 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-HW-01-088 的 量产 流程中，先把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 降为最小系统：只保留供电、GPIO23/wlan_pwr 与串口，确认 wiphy 默认值后再加协议栈。

可复现步骤（R05-HW-01-088）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-088 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO23/wlan_pwr 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wiphy、WPA_SUPPLICANT_CONF，调用 ip link set wlan0 up 并立即读回。
4. 以 信道 40/80 MHz、17 dBm、RSSI -43.7 dBm 条件触发测试，保存 GPIO23/wlan_pwr 波形或抓包与 nmcli dev wifi connect 输出，按 R05-HW-01-088 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-088）。

主代码示例（R05-HW-01-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-01-088 | Raspberry Pi 5 40-pin 与双频 Wi-Fi | ch 40 / 80 MHz | GPIO23/wlan_pwr
ip link set wlan0 up
# ip link set wlan0 up：连接 LabNet-379，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 wiphy/WPA_SUPPLICANT_CONF：iw dev wlan0 link 看 signal -85 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-HW-01-088 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-HW-01-088，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-088 台架/网络检查：Raspberry Pi 5 40-pin 与双频 Wi-Fi / EMC 预测试与认证项
# 期望：信道 40/80 MHz、17 dBm、RSSI -43.7 dBm；wiphy 读回与写入一致，GPIO23/wlan_pwr 电平/波形正常
# 若失败：先查 WPA_SUPPLICANT_CONF 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -EOPNOTSUPP，再记录 SSID LabNet-379、信道 40（80 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -43.7 dBm
echo "case=R05-HW-01-088 batch=HW-01 topic=wifi pin=GPIO23/wlan_pwr tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-HW-01-088：Raspberry Pi 5 40-pin 与双频 Wi-Fi 连接 broker9.example.net 时出现 -EOPNOTSUPP；先核对系统时间、证书链与 GPIO23/wlan_pwr 电平，再读回 wiphy/WPA_SUPPLICANT_CONF，发现 ip link set wlan0 up 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-HW-01-088）：为 Raspberry Pi 5 40-pin 与双频 Wi-Fi 建立最小复现台架，只保留 GPIO23/wlan_pwr、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-HW-01-088）

以下链接用于把 R05-HW-01-088 中的 Raspberry Pi 5 40-pin 与双频 Wi-Fi 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [低功耗联网周期与 DTIM：多节点并发与队列调度（弱网）](/docs/software/r05-sw06-embedded-net-concurrency/131-wifi-10-17-multi-node-schedule)（软件编程 · SW-06）
- [l0–l2 无线/网络导学：分步实验与接线](/docs/course/r05-cr03-level-network-guides/023-mqtt-01-05-lab-wiring)（课程路线 · CR-03）
- [GD32F303/GD32H7 以太网与模组：跨系列移植对照（安全）](/docs/chips/r05-ch06-riscv-domestic-wireless/009-ethernet-01-15-cross-series-porting)（芯片专栏 · CH-06）
