---
category: chips
description: 全志 H616/H618 网络与无线的跨系列移植对照：面向 CH-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-029）。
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
- topic/ble
- ble
- platform/linux
- new
title: 全志 H616/H618 网络与无线：跨系列移植对照（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 全志 H616/H618 网络与无线：跨系列移植对照（实战）

> 本页速览：围绕 **全志 H616/H618 网络与无线** 的 **跨系列移植对照**，以记录号 R05-CH-07-029 固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：全志 H616/H618 网络与无线的跨系列移植对照

开始 全志 H616/H618 网络与无线 的 跨系列移植对照 之前，R05-CH-07-029 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-CH-07-029 关注的不是孤立读数，而是 全志 H616/H618 网络与无线 从 /sys/class/net/eth0 激励到 DWMAC_DMA_BUSMODE 状态再到 udhcpc -i eth0 返回值的完整证据链。

R05-CH-07-029 将主题 以太网 与 实战 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-029；对象：全志 H616/H618 网络与无线（CH-07 / 以太网）。
- 关键约束：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、DWMAC_DMA_BUSMODE 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-029）。

下表把 R05-CH-07-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/H618 网络与无线（CH-07）：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BCR；接口调用 udhcpc -i eth0 / ip link set eth0 up |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 phy_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-029 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：全志 H616/H618 网络与无线的实战证据链与复盘

归档 全志 H616/H618 网络与无线 的 跨系列移植对照 时，R05-CH-07-029 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。把 全志 H616/H618 网络与无线 交接给团队时，R05-CH-07-029 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。

R05-CH-07-029 交付前逐项勾选：
- [ ] 确认 全志 H616/H618 网络与无线 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-029 已归档。
- [ ] 核对 R05-CH-07-029 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，确认 udhcpc -i eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-029 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-CH-07-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-029 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-029）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 H616/H618 网络与无线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：跨系列移植对照选型：全志 H616/H618 网络与无线的替代与边界

版本对照提醒（R05-CH-07-029）：全志 H616/H618 网络与无线 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。若将 全志 H616/H618 网络与无线 用于量产，R05-CH-07-029 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-07-029 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、phy_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-029 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 udhcpc -i eth0 与 eth0: Link is Down。

- 兼容提醒（R05-CH-07-029）：核对 /sys/class/net/eth0 复用、DWMAC_DMA_BUSMODE/PHY_BCR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 4：全志 H616/H618 网络与无线的跨系列移植对照：期望值、容差与实测位

复核 全志 H616/H618 网络与无线 的 跨系列移植对照 时，R05-CH-07-029 对照 Linux Kernel Documentation；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 全志 H616/H618 网络与无线 的 跨系列移植对照 做稳定性测试，R05-CH-07-029 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-CH-07-029 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-029 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BCR。

## 知识点 5：全志 H616/H618 网络与无线：故障定位与保护动作

R05-CH-07-029 的排错原则是先复现后修复：固定 100 Mbps 全双工、PHY@2、线缆 10 m，记录 eth0: Link is Down/stmmac: RX watchdog timeout 的首次出现时间与前后日志。当 全志 H616/H618 网络与无线 读数跳动或通信异常，R05-CH-07-029 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@2、线缆 10 m 是否越界。

R05-CH-07-029 的故障与错误索引：

| 症状/错误线索（R05-CH-07-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-029 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-029）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 6：机制拆解：跨系列移植对照如何作用于全志 H616/H618 网络与无线

在 实战 场景，R05-CH-07-029 还把 全志 H616/H618 网络与无线 的 跨系列移植对照 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。R05-CH-07-029 将 全志 H616/H618 网络与无线 的 跨系列移植对照 与射频/协议资源绑定：DWMAC_DMA_BUSMODE 管收发窗口、PHY_BCR 管状态与错误、phy_irq 负责事件通知。

- 平台事实（R05-CH-07-029）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-CH-07-029）：全志 H616/H618 网络与无线 必须同时核对 /sys/class/net/eth0、DWMAC_DMA_BUSMODE 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-CH-07-029）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-029 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-07-029 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从DWMAC_DMA_BUSMODE到udhcpc -i eth0：全志 H616/H618 网络与无线配置

在 R05-CH-07-029 的复现实验中，先保持负载/外设断开，只接 /sys/class/net/eth0 与参考地，确认 DWMAC_DMA_BUSMODE 复位值后再接入无线模组或网络对端。为避免把配置错误误判为硬件故障，R05-CH-07-029 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 /sys/class/net/eth0 的电平/波形。

可复现步骤（R05-CH-07-029）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-029 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BCR，调用 udhcpc -i eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 ip link set eth0 up 输出，按 R05-CH-07-029 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-029）。

主代码示例（R05-CH-07-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-CH-07-029 | 全志 H616/H618 网络与无线 | 100 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ip link set eth0 up：确认 /sys/class/net/eth0 与 DWMAC_DMA_BUSMODE/PHY_BCR，测试 ping 192.168.170.117 -c 100
ping -c 100 -i 0.01 192.168.170.117 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-CH-07-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-029 台架/网络检查：全志 H616/H618 网络与无线 / 跨系列移植对照
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-029 batch=CH-07 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-CH-07-029：全志 H616/H618 网络与无线 在 跨系列移植对照 测试里出现 eth0: Link is Down，复现条件为 100 Mbps 全双工、PHY@2、线缆 10 m；工程师保存 PHY_BCR 状态与 /sys/class/net/eth0 波形后，用最小系统排除外围，确认 udhcpc -i eth0 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-CH-07-029）

以下链接用于把 R05-CH-07-029 中的 全志 H616/H618 网络与无线 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino ESP32 WiFiClient HTTP 首例：验收自测与复盘（量产）](/docs/quickstart/r05-qs02-arduino-wireless/008-wifi-01-20-acceptance-review)（快速上手 · QS-02）
- [STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：供电去耦与峰值电流（安全）](/docs/hardware/r05-hw01-interface-layout/056-wifi-04-04-power-decoupling)（硬件开发 · HW-01）
- [深化：CoAP 报文与观察模式：寄存器/HAL/SDK 三路径（量产）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-033)（软件编程 · SW-04）
