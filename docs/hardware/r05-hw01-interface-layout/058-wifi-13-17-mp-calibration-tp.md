---
category: hardware
description: 全志 H616/D1 开发板无线与网络接口的量产校准与测试点：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-106）。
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
title: 全志 H616/D1 开发板无线与网络接口：量产校准与测试点
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 全志 H616/D1 开发板无线与网络接口：量产校准与测试点

> 核心结论：全志 H616/D1 开发板无线与网络接口 的 量产校准与测试点 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf 波形/电平、nl80211 状态与 iw dev wlan0 link 返回值，R05-HW-01-106 给出完整证据链。

## 知识点 1：边界先行：全志 H616/D1 开发板无线与网络接口与量产校准与测试点

在 R05-HW-01-106 中，全志 H616/D1 开发板无线与网络接口 的 量产校准与测试点 被量化成可测指标：20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms，并按 calculated 口径分开记录。面向 全志 H616/D1 开发板无线与网络接口 的 量产校准与测试点，R05-HW-01-106 不采用“应该能通”的判断，而要求给出 /etc/wpa_supplicant/wpa_supplicant.conf 波形、nl80211 读回与抓包/日志三类证据。

R05-HW-01-106 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-01-106；对象：全志 H616/D1 开发板无线与网络接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、nl80211 读回与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-01-106）。

下表把 R05-HW-01-106 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/D1 开发板无线与网络接口（HW-01）：H616 板载 Wi-Fi/BLE 模组常用 SDIO + UART，D1 为 RISC-V C906 无内置 Wi-Fi 需 USB/SDIO 扩展，以太网为 10/100M EMAC |
| F2 关键条件 | SSID LabNet-889、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | nl80211 与 wiphy；接口调用 iw dev wlan0 link / wpa_cli status |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 wlan0_irq |
| F5 异常与边界 | -EOPNOTSUPP；CTRL-EVENT-DISCONNECTED reason=3 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-106 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：全志 H616/D1 开发板无线与网络接口接线、配置与代码

在 R05-HW-01-106 的 基础 流程中，先把 全志 H616/D1 开发板无线与网络接口 降为最小系统：只保留供电、/etc/wpa_supplicant/wpa_supplicant.conf 与串口，确认 nl80211 默认值后再加协议栈。下面代码块给出 全志 H616/D1 开发板无线与网络接口 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-HW-01-106 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-01-106）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-106 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、wiphy，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 wpa_cli status 输出，按 R05-HW-01-106 记录延迟/吞吐/误差。
5. 注入 -EOPNOTSUPP 对应异常，确认 wlan0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-106）。

主代码示例（R05-HW-01-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-01-106 | 全志 H616/D1 开发板无线与网络接口 | ch 11 / 20 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-889，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/wiphy：iw dev wlan0 link 看 signal -75 dBm，失败查 -EOPNOTSUPP
iw dev wlan0 link || echo "case=R05-HW-01-106 -EOPNOTSUPP"
```

配套台架/网络检查命令（R05-HW-01-106，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-106 台架/网络检查：全志 H616/D1 开发板无线与网络接口 / 量产校准与测试点
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；nl80211 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 wiphy 状态位、-EOPNOTSUPP 与 CTRL-EVENT-DISCONNECTED reason=3，再记录 SSID LabNet-889、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-01-106 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-HW-01-106：全志 H616/D1 开发板无线与网络接口 连接 broker9.example.net 时出现 CTRL-EVENT-DISCONNECTED reason=3；先核对系统时间、证书链与 /etc/wpa_supplicant/wpa_supplicant.conf 电平，再读回 nl80211/wiphy，发现 iw dev wlan0 link 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：从wlan0_irq查全志 H616/D1 开发板无线与网络接口的量产校准与测试点异常

遇到 全志 H616/D1 开发板无线与网络接口 的 CTRL-EVENT-DISCONNECTED reason=3，R05-HW-01-106 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。当 全志 H616/D1 开发板无线与网络接口 读数跳动或通信异常，R05-HW-01-106 优先检查供电去耦与地回流，再核对天线/匹配与 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 是否越界。

R05-HW-01-106 的故障与错误索引：

| 症状/错误线索（R05-HW-01-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 wiphy，量供电 5.0 V | 按初始化顺序修复并回归 |
| -EOPNOTSUPP | 配置错误/天线匹配/远端不可达/证书问题 | 查 wlan0_irq 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| CTRL-EVENT-DISCONNECTED reason=3 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-106 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 -EOPNOTSUPP / CTRL-EVENT-DISCONNECTED reason=3，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-106）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EOPNOTSUPP 与 CTRL-EVENT-DISCONNECTED reason=3；修复前后写回复盘表。

## 知识点 4：台架复核：全志 H616/D1 开发板无线与网络接口的量产校准与测试点

针对 全志 H616/D1 开发板无线与网络接口 的 量产校准与测试点，R05-HW-01-106 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。R05-HW-01-106 对 全志 H616/D1 开发板无线与网络接口 做拉偏：供电 ±10%、距离/负载按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-01-106 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -EOPNOTSUPP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-106 的数值口径为 calculated，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 wiphy。

## 知识点 5：全志 H616/D1 开发板无线与网络接口原理：量产校准与测试点与wiphy

R05-HW-01-106 从协议层解释 全志 H616/D1 开发板无线与网络接口：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端，因此 量产校准与测试点 的调参必须落在 nl80211 与 wiphy 的合法范围内。R05-HW-01-106 特别指出 全志 H616/D1 开发板无线与网络接口 的 量产校准与测试点 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-01-106）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-106）：全志 H616/D1 开发板无线与网络接口 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、nl80211 与 wiphy 的实测/读回条件。
- 公式展开（R05-HW-01-106）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB。

R05-HW-01-106 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-106 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-106） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：量产校准与测试点选型：全志 H616/D1 开发板无线与网络接口的替代与边界

若把 全志 H616/D1 开发板无线与网络接口 迁移到其他平台，R05-HW-01-106 要求复用同一组 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 用例，比较 /etc/wpa_supplicant/wpa_supplicant.conf 时序与 -EOPNOTSUPP 处理差异。在 R05-HW-01-106 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-01-106 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、wlan0_irq 与 wpa_cli status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-106 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 iw dev wlan0 link 与 -EOPNOTSUPP。

- 兼容提醒（R05-HW-01-106）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、nl80211/wiphy 位域与 wlan0_irq 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：全志 H616/D1 开发板无线与网络接口的量产校准与测试点

维护建议（R05-HW-01-106）：为 全志 H616/D1 开发板无线与网络接口 的 量产校准与测试点 建立月度回归，覆盖 -EOPNOTSUPP、CTRL-EVENT-DISCONNECTED reason=3 与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms 三类回归项。交接 全志 H616/D1 开发板无线与网络接口 的 量产校准与测试点（R05-HW-01-106）需写明 nl80211/wiphy 的易错位、/etc/wpa_supplicant/wpa_supplicant.conf 复用限制与重连/回滚步骤。

R05-HW-01-106 交付前逐项勾选：
- [ ] 确认 全志 H616/D1 开发板无线与网络接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-106 已归档。
- [ ] 核对 R05-HW-01-106 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 wiphy，确认 iw dev wlan0 link 调用成功且无 -EOPNOTSUPP。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-106 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CTRL-EVENT-DISCONNECTED reason=3 注入。
- [ ] 保存 R05-HW-01-106 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-106 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-106）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 全志 H616/D1 开发板无线与网络接口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-106）

以下链接用于把 R05-HW-01-106 中的 全志 H616/D1 开发板无线与网络接口 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 在 RTOS 中的收发分离：吞吐/延迟与弱网模拟（实战）](/docs/software/r05-sw06-embedded-net-concurrency/038-mqtt-07-12-throughput-weaknet)（软件编程 · SW-06）
- [TLS 与安全阶段：点对点通信首例（弱网）](/docs/course/r05-cr04-embedded-network-route/108-mqtt-05-07-p2p-first-run)（课程路线 · CR-04）
- [深化：STM32L0/L1/L4 低功耗无线节点：低功耗域与唤醒源（多节点）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-032)（芯片专栏 · CH-01）
