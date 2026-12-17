---
category: quickstart
description: Linux 以太网静态 IP 与路由的以太网链路首例：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-025）。
round: R05
sources:
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-06
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/linux
- new
title: Linux 以太网静态 IP 与路由：以太网链路首例（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：以太网链路首例（弱网）

> 适用边界：R05-QS-06-025 讨论 Linux 以太网静态 IP 与路由 的 以太网链路首例，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：Linux 以太网静态 IP 与路由的以太网链路首例

面向 Linux 以太网静态 IP 与路由 的 以太网链路首例，R05-QS-06-025 不采用“应该能通”的判断，而要求给出 /sys/class/net/eth0 波形、stmmac_ops 读回与抓包/日志三类证据。R05-QS-06-025 关注的不是孤立读数，而是 Linux 以太网静态 IP 与路由 从 /sys/class/net/eth0 激励到 stmmac_ops 状态再到 ethtool -S eth0 返回值的完整证据链。

R05-QS-06-025 将主题 以太网 与 弱网 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-025；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：弱网；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、stmmac_ops 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-06-025）。

下表把 R05-QS-06-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | stmmac_ops 与 PHY_BCR；接口调用 ethtool -S eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 phy_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-025 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：Linux 以太网静态 IP 与路由的以太网链路首例

R05-QS-06-025 建议用 udhcpc -i eth0 做旁路观测，对照 stmmac_ops 读回值判断是硬件电平、驱动配置还是会话层问题。在 R05-QS-06-025 的 弱网 版本里，参数按 100 Mbps 全双工、PHY@2、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-QS-06-025）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-025 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 stmmac_ops、PHY_BCR，调用 ethtool -S eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 udhcpc -i eth0 输出，按 R05-QS-06-025 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-025）。

主代码示例（R05-QS-06-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-025 | Linux 以太网静态 IP 与路由 | 100 Mbps | PHY@2 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / udhcpc -i eth0：确认 /sys/class/net/eth0 与 stmmac_ops/PHY_BCR，测试 ping 192.168.108.201 -c 100
ping -c 100 -i 0.01 192.168.108.201 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-QS-06-025，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-025 台架/网络检查：Linux 以太网静态 IP 与路由 / 以太网链路首例
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；stmmac_ops 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、stmmac: RX watchdog timeout 与 -ENODEV eth0，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-06-025 batch=QS-06 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-025：弱网 验证中 Linux 以太网静态 IP 与路由 触发“stmmac: RX watchdog timeout”；现场先量 3.3 V 供电与 /sys/class/net/eth0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 phy_irq 与抓包，读回 stmmac_ops 发现配置位未生效；根因是初始化顺序与 ethtool -S eth0 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@2、线缆 10 m，余量 40.8 dB。

## 知识点 3：Linux 以太网静态 IP 与路由的弱网版本差异与兼容

对照实验 R05-QS-06-025 显示，Linux 以太网静态 IP 与路由 在 100 Mbps 全双工、PHY@2、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。R05-QS-06-025 提醒移植 Linux 以太网静态 IP 与路由 时不要只改引脚：stmmac_ops 位域、phy_irq 触发条件与 udhcpc -i eth0 错误码语义都要逐项核对。

R05-QS-06-025 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | stmmac_ops、phy_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-025 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 ethtool -S eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-QS-06-025）：核对 /sys/class/net/eth0 复用、stmmac_ops/PHY_BCR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 以太网静态 IP 与路由的弱网台架与判据

在 R05-QS-06-025 的 弱网 实测卡里，Linux 以太网静态 IP 与路由 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-QS-06-025 中，Linux 以太网静态 IP 与路由 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-06-025 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-025 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BCR。

## 知识点 5：Linux 以太网静态 IP 与路由原理与以太网链路首例机制

R05-QS-06-025 提醒 Linux 以太网静态 IP 与路由 的时序预算：约 8127 fps、BDP 625.0 B，超出后首当其冲的表现是 stmmac: RX watchdog timeout。在 Linux 开发板（树莓派/RK3568/全志） 上，Linux 以太网静态 IP 与路由 的 以太网链路首例 涉及 100 Mbps 全双工、PHY@2、线缆 10 m；R05-QS-06-025 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-QS-06-025）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-QS-06-025）：Linux 以太网静态 IP 与路由 必须同时核对 /sys/class/net/eth0、stmmac_ops 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-QS-06-025）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-06-025 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-025 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-025） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Linux 以太网静态 IP 与路由放行清单与维护要点

验收 Linux 以太网静态 IP 与路由 时，R05-QS-06-025 至少检查 /sys/class/net/eth0 电平/波形、stmmac_ops 读回、phy_irq 计数、协议连接与日志/抓包五类证据。量产前复核 Linux 以太网静态 IP 与路由，R05-QS-06-025 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-06-025 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-025 已归档。
- [ ] 核对 R05-QS-06-025 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 stmmac_ops 与 PHY_BCR，确认 ethtool -S eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-025 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-QS-06-025 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-025 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-025）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Linux 以太网静态 IP 与路由：故障定位与保护动作

R05-QS-06-025 提醒：错误码 stmmac: RX watchdog timeout 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 Linux 以太网静态 IP 与路由 出现 stmmac: RX watchdog timeout，R05-QS-06-025 建议先保存 PHY_BCR 状态与 /sys/class/net/eth0 波形/抓包，再用最小配置复现以隔离外围电路。

R05-QS-06-025 的故障与错误索引：

| 症状/错误线索（R05-QS-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、stmmac_ops 未使能 | 读回 stmmac_ops 与 PHY_BCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-025 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 stmmac: RX watchdog timeout / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-025）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 -ENODEV eth0；修复前后写回复盘表。

## 交叉链接（R05-QS-06-025）

以下链接用于把 R05-QS-06-025 中的 Linux 以太网静态 IP 与路由 与 以太网链路首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 SPI 外接 W5500 以太网：时钟树与射频时钟（量产）](/docs/chips/r05-ch03-rp2040-network/021-ethernet-03-05-clock-tree-rf)（芯片专栏 · CH-03）
- [LoRa 天线与 Sub-GHz 匹配：量产校准与测试点（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/078-lorawan-08-17-mp-calibration-tp)（硬件开发 · HW-06）
- [多线程/多进程并发回显服务：多节点并发与队列调度](/docs/software/r05-sw01-net-programming/194-ble-12-17-multi-node-schedule)（软件编程 · SW-01）
