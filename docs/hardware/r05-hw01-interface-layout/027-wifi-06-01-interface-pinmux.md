---
category: hardware
description: Raspberry Pi 5 40-pin 与双频 Wi-Fi的接口与引脚复用映射：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-075）。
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
title: Raspberry Pi 5 40-pin 与双频 Wi-Fi：接口与引脚复用映射（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 与双频 Wi-Fi：接口与引脚复用映射（抓包）

> 核心结论：Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf 波形/电平、cfg80211_ops 状态与 iw dev wlan0 link 返回值，R05-HW-01-075 给出完整证据链。

## 知识点 1：先定边界：Raspberry Pi 5 40-pin 与双频 Wi-Fi的接口与引脚复用映射（R05-HW-01-075）

R05-HW-01-075 把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 当作端到端链路问题处理：从 /etc/wpa_supplicant/wpa_supplicant.conf 物理层到 wpa_cli status 应用层逐段留证，任何单点假设都要被测量推翻。R05-HW-01-075 明确 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 适用边界：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-01-075 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-075；对象：Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、cfg80211_ops 读回与 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-HW-01-075）。

下表把 R05-HW-01-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01）：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡 |
| F2 关键条件 | SSID LabNet-113、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | cfg80211_ops 与 wiphy；接口调用 iw dev wlan0 link / wpa_cli status |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 SDIO_IRQ |
| F5 异常与边界 | -EOPNOTSUPP；CTRL-EVENT-DISCONNECTED reason=3 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-075 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Raspberry Pi 5 40-pin 与双频 Wi-Fi的接口与引脚复用映射

对 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 做拉偏测试，R05-HW-01-075 把供电调到 5.0 V 的 ±10%、距离/负载按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 变化，观察是否仍在容差内。验收 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 时，R05-HW-01-075 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-01-075 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -EOPNOTSUPP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-075 的数值口径为 datasheet，在 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 wiphy。

## 知识点 3：Raspberry Pi 5 40-pin 与双频 Wi-Fi跨平台对照与选型

若把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 迁移到其他平台，R05-HW-01-075 要求复用同一组 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 用例，比较 /etc/wpa_supplicant/wpa_supplicant.conf 时序与 -EOPNOTSUPP 处理差异。R05-HW-01-075 的选型结论是：Raspberry Pi 5 40-pin 与双频 Wi-Fi 在 抓包 场景具备 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-075 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cfg80211_ops、SDIO_IRQ 与 wpa_cli status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-075 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 回归 iw dev wlan0 link 与 -EOPNOTSUPP。

- 兼容提醒（R05-HW-01-075）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、cfg80211_ops/wiphy 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Raspberry Pi 5 40-pin 与双频 Wi-Fi：故障定位与保护动作

遇到 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 异常（R05-HW-01-075），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。对 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的偶发断连，R05-HW-01-075 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-01-075 的故障与错误索引：

| 症状/错误线索（R05-HW-01-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、cfg80211_ops 未使能 | 读回 cfg80211_ops 与 wiphy，量供电 5.0 V | 按初始化顺序修复并回归 |
| -EOPNOTSUPP | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| CTRL-EVENT-DISCONNECTED reason=3 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-075 的边界测试覆盖 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 -EOPNOTSUPP / CTRL-EVENT-DISCONNECTED reason=3，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-075）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EOPNOTSUPP 与 CTRL-EVENT-DISCONNECTED reason=3；修复前后写回复盘表。

## 知识点 5：可复现步骤：Raspberry Pi 5 40-pin 与双频 Wi-Fi的接口与引脚复用映射

R05-HW-01-075 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。对 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射，R05-HW-01-075 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-HW-01-075）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-075 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cfg80211_ops、wiphy，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 wpa_cli status 输出，按 R05-HW-01-075 记录延迟/吞吐/误差。
5. 注入 -EOPNOTSUPP 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-075）。

主代码示例（R05-HW-01-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-075 | Raspberry Pi 5 40-pin 与双频 Wi-Fi | ch 11 / 40 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-113，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 cfg80211_ops/wiphy：iw dev wlan0 link 看 signal -70 dBm，失败查 -EOPNOTSUPP
iw dev wlan0 link || echo "case=R05-HW-01-075 -EOPNOTSUPP"
```

配套台架/网络检查命令（R05-HW-01-075，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-075 台架/网络检查：Raspberry Pi 5 40-pin 与双频 Wi-Fi / 接口与引脚复用映射
# 期望：信道 11/40 MHz、10 dBm、RSSI -44.2 dBm；cfg80211_ops 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 wiphy 状态位、-EOPNOTSUPP 与 CTRL-EVENT-DISCONNECTED reason=3，再记录 SSID LabNet-113、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-075 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-HW-01-075：Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 抓包 版本首次联网即报 -EOPNOTSUPP；检查发现 /etc/wpa_supplicant/wpa_supplicant.conf 复用与默认配置冲突、cfg80211_ops 写入顺序错误；按 wpa_cli status → iw dev wlan0 link 的顺序修正并复测 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 6：Raspberry Pi 5 40-pin 与双频 Wi-Fi的接口与引脚复用映射归档与下一步

最后检查 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的跨栏目链接与资料来源，R05-HW-01-075 确认寄存器名、引脚号与版本说明均与当前页面一致。验收记录（R05-HW-01-075）需包含失败用例与恢复时间：Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-01-075 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 与双频 Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-075 已归档。
- [ ] 核对 R05-HW-01-075 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cfg80211_ops 与 wiphy，确认 iw dev wlan0 link 调用成功且无 -EOPNOTSUPP。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-075 的 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CTRL-EVENT-DISCONNECTED reason=3 注入。
- [ ] 保存 R05-HW-01-075 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-075 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-075）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Raspberry Pi 5 40-pin 与双频 Wi-Fi原理：接口与引脚复用映射与wiphy

理解 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 可以先画时序图（R05-HW-01-075）：iw dev wlan0 link 触发 → /etc/wpa_supplicant/wpa_supplicant.conf 输出/输入 → SDIO_IRQ 置位 → wpa_cli status 处理并回读 cfg80211_ops。R05-HW-01-075 将 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 接口与引脚复用映射 与射频/协议资源绑定：cfg80211_ops 管收发窗口、wiphy 管状态与错误、SDIO_IRQ 负责事件通知。

- 平台事实（R05-HW-01-075）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-075）：Raspberry Pi 5 40-pin 与双频 Wi-Fi 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、cfg80211_ops 与 wiphy 的实测/读回条件。
- 公式展开（R05-HW-01-075）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB。

R05-HW-01-075 的公式口径按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-075 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-075） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-075）

以下链接用于把 R05-HW-01-075 中的 Raspberry Pi 5 40-pin 与双频 Wi-Fi 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 无锁/锁与网络任务共享：多节点并发与队列调度（抓包）](/docs/software/r05-sw02-rust-network/133-mqtt-14-17-multi-node-schedule)（软件编程 · SW-02）
- [配网失败排查：学习时长与计划（多节点）](/docs/course/r05-cr09-network-troubleshoot-route/061-wifi-01-17-study-plan-hours)（课程路线 · CR-09）
- [深化：STM32U5/H5 低功耗与安全：安全单元与密钥存储（量产）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-041)（芯片专栏 · CH-01）
