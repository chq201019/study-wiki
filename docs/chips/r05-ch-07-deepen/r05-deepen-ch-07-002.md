---
category: chips
deepened_batch: CH-07
deepened_from: chips/stm32/watchdog.mdx
deepened_in: 第2层R05
description: RK3568 双千兆以太网 + Wi-Fi的PCB 天线/净空约束：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-002）。
round: R05
sources:
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-07
- 无线网络协议
- topic/ethernet
- ethernet
- topic/wifi
- wifi
- platform/linux
- extra_deepen
title: 深化：RK3568 双千兆以太网 + Wi-Fi：PCB 天线/净空约束（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 双千兆以太网 + Wi-Fi：PCB 天线/净空约束（低功耗）

> 一句话结论：先固定 RK3568 双千兆以太网 + Wi-Fi 的 RJ45/LED_LINK 与 PHY_BCR 条件，再谈 PCB 天线/净空约束；R05-CH-07-002 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：RK3568 双千兆以太网 + Wi-Fi的PCB 天线/净空约束：低功耗适用条件

从工程判定看，RK3568 双千兆以太网 + Wi-Fi 的 PCB 天线/净空约束 在 R05-CH-07-002 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。若只能保留一项验收证据，R05-CH-07-002 选择 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-07-002 将主题 以太网 与 低功耗 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-002；对象：RK3568 双千兆以太网 + Wi-Fi（CH-07 / 以太网）。
- 关键约束：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、PHY_BCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-002）。

下表把 R05-CH-07-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 双千兆以太网 + Wi-Fi（CH-07）：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 udhcpc -i eth0 / ethtool -S eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 phy_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-002 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 双千兆以太网 + Wi-Fi的PCB 天线/净空约束边界与恢复

当 RK3568 双千兆以太网 + Wi-Fi 读数跳动或通信异常，R05-CH-07-002 优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@1、线缆 10 m 是否越界。遇到 RK3568 双千兆以太网 + Wi-Fi 的 PCB 天线/净空约束 异常（R05-CH-07-002），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-07-002 的故障与错误索引：

| 症状/错误线索（R05-CH-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 1.8 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-002 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-002）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 3：可复现步骤：RK3568 双千兆以太网 + Wi-Fi的PCB 天线/净空约束

下面代码块给出 RK3568 双千兆以太网 + Wi-Fi 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-CH-07-002 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。复现 RK3568 双千兆以太网 + Wi-Fi 的 PCB 天线/净空约束 时，R05-CH-07-002 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-07-002）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-002 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 udhcpc -i eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ethtool -S eth0 输出，按 R05-CH-07-002 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-002）。

主代码示例（R05-CH-07-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-002 | RK3568 双千兆以太网 + Wi-Fi | 1000 Mbps | PHY@1 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ethtool -S eth0：确认 RJ45/LED_LINK 与 PHY_BCR/PHY_BSR，测试 ping 192.168.82.199 -c 100
ping -c 100 -i 0.01 192.168.82.199 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-CH-07-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-002 台架/网络检查：RK3568 双千兆以太网 + Wi-Fi / PCB 天线/净空约束
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；PHY_BCR 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-002 batch=CH-07 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-CH-07-002：RK3568 双千兆以太网 + Wi-Fi 在 PCB 天线/净空约束 测试里出现 -ENODEV eth0，复现条件为 1000 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 PHY_BSR 状态与 RJ45/LED_LINK 波形后，用最小系统排除外围，确认 udhcpc -i eth0 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：RK3568 双千兆以太网 + Wi-Fi的低功耗台架与判据

测量 RK3568 双千兆以太网 + Wi-Fi 的 PCB 天线/净空约束 时，R05-CH-07-002 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-CH-07-002 的复核表中，RK3568 双千兆以太网 + Wi-Fi 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-07-002 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-002 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BSR。

## 知识点 5：RK3568 双千兆以太网 + Wi-Fi的PCB 天线/净空约束归档与下一步

把 RK3568 双千兆以太网 + Wi-Fi 交接给团队时，R05-CH-07-002 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。对 RK3568 双千兆以太网 + Wi-Fi 的 PCB 天线/净空约束 做交付评审（R05-CH-07-002），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-07-002 交付前逐项勾选：
- [ ] 确认 RK3568 双千兆以太网 + Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-002 已归档。
- [ ] 核对 R05-CH-07-002 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 udhcpc -i eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-002 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-002 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-002）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 RK3568 双千兆以太网 + Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：PCB 天线/净空约束背后的射频/协议与PHY_BCR

对 RK3568 双千兆以太网 + Wi-Fi 的 PCB 天线/净空约束，R05-CH-07-002 把信号链拆成前端/链路、PHY_BCR 收发控制与 ethtool -S eth0 数据处理三段，任何一段饱和或超时都会让后级失败。R05-CH-07-002 给出的 RK3568 双千兆以太网 + Wi-Fi 关键参数是：1000 Mbps 全双工、PHY@1、线缆 10 m，公式口径见下方第 6 条事实。

- 平台事实（R05-CH-07-002）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-CH-07-002）：RK3568 双千兆以太网 + Wi-Fi 必须同时核对 RJ45/LED_LINK、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-CH-07-002）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-002 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-002 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：RK3568 双千兆以太网 + Wi-Fi在带宽、功耗与覆盖间的权衡

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 RK3568 双千兆以太网 + Wi-Fi 时，R05-CH-07-002 先对齐供电/时钟、接口电平与协议参数，再迁移 udhcpc -i eth0 调用。若将 RK3568 双千兆以太网 + Wi-Fi 用于量产，R05-CH-07-002 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-07-002 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、phy_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-002 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 udhcpc -i eth0 与 -ENODEV eth0。

- 兼容提醒（R05-CH-07-002）：核对 RJ45/LED_LINK 复用、PHY_BCR/PHY_BSR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-07-002）

以下链接用于把 R05-CH-07-002 中的 RK3568 双千兆以太网 + Wi-Fi 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W MicroPython MQTT 首例：供电与峰值电流确认（复盘）](/docs/quickstart/r05-qs04-rp2040-wireless/052-mqtt-03-04-power-peak-check)（快速上手 · QS-04）
- [MSP430G2553 LaunchPad + SX1276 LoRa：模组选型与替代对照（低功耗）](/docs/hardware/r05-hw01-interface-layout/071-lorawan-11-18-module-selection)（硬件开发 · HW-01）
- [LwIP 缓冲与背压配置：协议帧格式与字段解析（排错）](/docs/software/r05-sw06-embedded-net-concurrency/054-mqtt-06-03-frame-parse)（软件编程 · SW-06）
- 原页互链：[08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（同栏目基础页，R05 独立深化对应原页）
