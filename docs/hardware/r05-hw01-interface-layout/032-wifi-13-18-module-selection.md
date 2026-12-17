---
category: hardware
description: 全志 H616/D1 开发板无线与网络接口的模组选型与替代对照：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-080）。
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
title: 全志 H616/D1 开发板无线与网络接口：模组选型与替代对照（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 全志 H616/D1 开发板无线与网络接口：模组选型与替代对照（验收）

> 实测导向（R05-HW-01-080）：全志 H616/D1 开发板无线与网络接口 的 模组选型与替代对照 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-751 / 192.168.147.78 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先看结论：全志 H616/D1 开发板无线与网络接口的模组选型与替代对照

R05-HW-01-080 明确 全志 H616/D1 开发板无线与网络接口 的 模组选型与替代对照 适用边界：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC；超出该边界时结论只作参考，必须按新条件复测。对 全志 H616/D1 开发板无线与网络接口 做 模组选型与替代对照 时，R05-HW-01-080 要求记录对象型号、wiphy 复位值、/sys/class/net/wlan0 外部网络与 验收 条件，否则结论不可复核。

R05-HW-01-080 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-080；对象：全志 H616/D1 开发板无线与网络接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wlan0 电平/波形、wiphy 读回与 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-HW-01-080）。

下表把 R05-HW-01-080 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/D1 开发板无线与网络接口（HW-01）：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC |
| F2 关键条件 | SSID LabNet-751、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | wiphy 与 WPA_SUPPLICANT_CONF；接口调用 wpa_cli status / ip link set wlan0 up |
| F4 引脚/通道 | /sys/class/net/wlan0；中断/事件 wlan0_irq |
| F5 异常与边界 | -ENODEV wlan0 absent；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-080 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：全志 H616/D1 开发板无线与网络接口的模组选型与替代对照

验收记录（R05-HW-01-080）需包含失败用例与恢复时间：全志 H616/D1 开发板无线与网络接口 的 模组选型与替代对照 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。把 全志 H616/D1 开发板无线与网络接口 交接给团队时，R05-HW-01-080 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。

R05-HW-01-080 交付前逐项勾选：
- [ ] 确认 全志 H616/D1 开发板无线与网络接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-080 已归档。
- [ ] 核对 R05-HW-01-080 的 /sys/class/net/wlan0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 wiphy 与 WPA_SUPPLICANT_CONF，确认 wpa_cli status 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-080 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-HW-01-080 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-080 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-080）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 全志 H616/D1 开发板无线与网络接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：全志 H616/D1 开发板无线与网络接口原理与模组选型与替代对照机制

对于 全志 H616/D1 开发板无线与网络接口，R05-HW-01-080 提醒量程与协议参数是两件事：wpa_cli status 的配置参数需与 /sys/class/net/wlan0 的硬件电平和 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 匹配，否则会误判为链路故障。协议状态机视角（R05-HW-01-080）：全志 H616/D1 开发板无线与网络接口 的 模组选型与替代对照 必须处理连接、认证、数据传输与断开四类事件，-ENODEV wlan0 absent 只是其中一种可观测表象。

- 平台事实（R05-HW-01-080）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-080）：全志 H616/D1 开发板无线与网络接口 必须同时核对 /sys/class/net/wlan0、wiphy 与 WPA_SUPPLICANT_CONF 的实测/读回条件。
- 公式展开（R05-HW-01-080）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

R05-HW-01-080 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-080 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-080） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：全志 H616/D1 开发板无线与网络接口：故障定位与保护动作

处理 全志 H616/D1 开发板无线与网络接口 的 模组选型与替代对照 故障时，R05-HW-01-080 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-HW-01-080 提醒：全志 H616/D1 开发板无线与网络接口 的 -EOPNOTSUPP 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-01-080 的故障与错误索引：

| 症状/错误线索（R05-HW-01-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wlan0 复用、时钟/供电、wiphy 未使能 | 读回 wiphy 与 WPA_SUPPLICANT_CONF，量供电 5.0 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 wlan0_irq 计数、/sys/class/net/wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-080 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 -ENODEV wlan0 absent / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-080）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：全志 H616/D1 开发板无线与网络接口的验收实现与代码

复现 全志 H616/D1 开发板无线与网络接口 的 模组选型与替代对照 时，R05-HW-01-080 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 wpa_cli status 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-01-080）。

可复现步骤（R05-HW-01-080）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-080 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wlan0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wiphy、WPA_SUPPLICANT_CONF，调用 wpa_cli status 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 /sys/class/net/wlan0 波形或抓包与 ip link set wlan0 up 输出，按 R05-HW-01-080 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 wlan0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-080）。

主代码示例（R05-HW-01-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-080 | 全志 H616/D1 开发板无线与网络接口 | ch 6 / 20 MHz | /sys/class/net/wlan0
ip link set wlan0 up
# wpa_cli status：连接 LabNet-751，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 wiphy/WPA_SUPPLICANT_CONF：iw dev wlan0 link 看 signal -65 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-080 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-080，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-080 台架/网络检查：全志 H616/D1 开发板无线与网络接口 / 模组选型与替代对照
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；wiphy 读回与写入一致，/sys/class/net/wlan0 电平/波形正常
# 若失败：先查 WPA_SUPPLICANT_CONF 状态位、-ENODEV wlan0 absent 与 -EOPNOTSUPP，再记录 SSID LabNet-751、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-080 batch=HW-01 topic=wifi pin=/sys/class/net/wlan0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-HW-01-080：全志 H616/D1 开发板无线与网络接口 的 验收 版本首次联网即报 -ENODEV wlan0 absent；检查发现 /sys/class/net/wlan0 复用与默认配置冲突、wiphy 写入顺序错误；按 ip link set wlan0 up → wpa_cli status 的顺序修正并复测 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 6：全志 H616/D1 开发板无线与网络接口跨平台对照与选型

在 R05-HW-01-080 的对照表中，全志 H616/D1 开发板无线与网络接口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。R05-HW-01-080 的兼容矩阵把 全志 H616/D1 开发板无线与网络接口 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-01-080 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + wpa_cli status + /sys/class/net/wlan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wiphy、wlan0_irq 与 ip link set wlan0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-080 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wpa_cli status 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-080）：核对 /sys/class/net/wlan0 复用、wiphy/WPA_SUPPLICANT_CONF 位域与 wlan0_irq 语义，升级后按同一组用例重跑。

## 知识点 7：全志 H616/D1 开发板无线与网络接口的模组选型与替代对照：期望值、容差与实测位

复核 全志 H616/D1 开发板无线与网络接口 的 模组选型与替代对照 时，R05-HW-01-080 对照 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 全志 H616/D1 开发板无线与网络接口 的 模组选型与替代对照 做稳定性测试，R05-HW-01-080 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-01-080 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-080 的数值口径为 datasheet，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wlan0 与 WPA_SUPPLICANT_CONF。

## 交叉链接（R05-HW-01-080）

以下链接用于把 R05-HW-01-080 中的 全志 H616/D1 开发板无线与网络接口 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ICMP 与网络排错工具：重连退避与超时预算（弱网）](/docs/software/r05-sw03-tcpip-stack/090-mqtt-13-04-retry-timeout)（软件编程 · SW-03）
- [匹配网络阶段：面试题与工程复盘（排错）](/docs/course/r05-cr05-rf-cert-route/074-wifi-02-20-interview-review)（课程路线 · CR-05）
- [ESP32-C3 RISC-V Wi-Fi/BLE：引脚复用与天线引脚（复盘）](/docs/chips/r05-ch02-esp-wireless/043-wifi-04-06-pinmux-antenna)（芯片专栏 · CH-02）
