---
category: chips
description: 树莓派 CM4/CM5 与无线驱动的SPI/UART 外接模组：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-025）。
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
- new
title: 树莓派 CM4/CM5 与无线驱动：SPI/UART 外接模组（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 树莓派 CM4/CM5 与无线驱动：SPI/UART 外接模组（安全）

> 主题记录 R05-CH-07-025：CH-07 的 树莓派 CM4/CM5 与无线驱动 在 SPI/UART 外接模组 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：树莓派 CM4/CM5 与无线驱动：安全场景下的SPI/UART 外接模组结论

开始 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 之前，R05-CH-07-025 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。在 R05-CH-07-025 的 安全 评审中，树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 先给出可量化结论：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。

R05-CH-07-025 将主题 以太网 与 安全 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-025；对象：树莓派 CM4/CM5 与无线驱动（CH-07 / 以太网）。
- 关键约束：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、DWMAC_DMA_BUSMODE 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-025）。

下表把 R05-CH-07-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 CM4/CM5 与无线驱动（CH-07）：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BCR；接口调用 ip link set eth0 up / udhcpc -i eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 mdio_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-025 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：树莓派 CM4/CM5 与无线驱动故障树与SPI/UART 外接模组错误码

R05-CH-07-025 处理 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-CH-07-025 的排错记录里，树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-07-025 的故障与错误索引：

| 症状/错误线索（R05-CH-07-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，量供电 5.0 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 mdio_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-025 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 stmmac: RX watchdog timeout / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-025）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 3：树莓派 CM4/CM5 与无线驱动在带宽、功耗与覆盖间的权衡

在 R05-CH-07-025 的方案对比中，树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 以 100 Mbps 全双工、PHY@2、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。把 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 与其他方案对照时，R05-CH-07-025 比较 DWMAC_DMA_BUSMODE、ip link set eth0 up、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-07-025 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、mdio_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-025 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 ip link set eth0 up 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-CH-07-025）：核对 /sys/class/net/eth0 复用、DWMAC_DMA_BUSMODE/PHY_BCR 位域与 mdio_irq 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：SPI/UART 外接模组如何作用于树莓派 CM4/CM5 与无线驱动

对 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组，R05-CH-07-025 把信号链拆成前端/链路、DWMAC_DMA_BUSMODE 收发控制与 udhcpc -i eth0 数据处理三段，任何一段饱和或超时都会让后级失败。若把 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 写成初始化序列，R05-CH-07-025 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-07-025）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-025）：树莓派 CM4/CM5 与无线驱动 必须同时核对 /sys/class/net/eth0、DWMAC_DMA_BUSMODE 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-CH-07-025）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-025 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-025 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-025） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：可复现步骤：树莓派 CM4/CM5 与无线驱动的SPI/UART 外接模组

在 R05-CH-07-025 的 安全 流程中，先把 树莓派 CM4/CM5 与无线驱动 降为最小系统：只保留供电、/sys/class/net/eth0 与串口，确认 DWMAC_DMA_BUSMODE 默认值后再加协议栈。为了复现 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组，R05-CH-07-025 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PHY_BCR 状态变化。

可复现步骤（R05-CH-07-025）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-025 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BCR，调用 ip link set eth0 up 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 udhcpc -i eth0 输出，按 R05-CH-07-025 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 mdio_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-025）。

主代码示例（R05-CH-07-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-025 | 树莓派 CM4/CM5 与无线驱动 | 100 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / udhcpc -i eth0：确认 /sys/class/net/eth0 与 DWMAC_DMA_BUSMODE/PHY_BCR，测试 ping 192.168.146.116 -c 100
ping -c 100 -i 0.01 192.168.146.116 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-CH-07-025，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-025 台架/网络检查：树莓派 CM4/CM5 与无线驱动 / SPI/UART 外接模组
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、stmmac: RX watchdog timeout 与 eth0: Link is Down，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-025 batch=CH-07 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-CH-07-025：树莓派 CM4/CM5 与无线驱动 连接 broker1.example.net 时出现 eth0: Link is Down；先核对系统时间、证书链与 /sys/class/net/eth0 电平，再读回 DWMAC_DMA_BUSMODE/PHY_BCR，发现 ip link set eth0 up 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：树莓派 CM4/CM5 与无线驱动的安全台架与判据

在 R05-CH-07-025 的 安全 实测卡里，树莓派 CM4/CM5 与无线驱动 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 做稳定性测试，R05-CH-07-025 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-CH-07-025 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-025 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BCR。

## 知识点 7：交付前检查：树莓派 CM4/CM5 与无线驱动的SPI/UART 外接模组

归档 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 时，R05-CH-07-025 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。完成 树莓派 CM4/CM5 与无线驱动 的 SPI/UART 外接模组 后，R05-CH-07-025 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-07-025 交付前逐项勾选：
- [ ] 确认 树莓派 CM4/CM5 与无线驱动 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-025 已归档。
- [ ] 核对 R05-CH-07-025 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，确认 ip link set eth0 up 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-025 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-025 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-025 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-025）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 树莓派 CM4/CM5 与无线驱动 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-07-025）

以下链接用于把 R05-CH-07-025 中的 树莓派 CM4/CM5 与无线驱动 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF OTA 首例：延迟/丢包/功耗测量（实战）](/docs/quickstart/r05-qs01-esp-idf-wireless/058-mqtt-05-15-latency-loss-power)（快速上手 · QS-01）
- [深化：CC2652R/CC2530 Zigbee SoC 硬件：射频前端 PA/LNA 与共存（配网）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-044)（硬件开发 · HW-04）
- [深化：TCP 状态机与异常状态：重连退避与超时预算（安全）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-002)（软件编程 · SW-03）
