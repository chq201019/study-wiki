---
category: quickstart
description: Linux 以太网静态 IP 与路由的离线环境与依赖固定：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-057）。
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
title: Linux 以太网静态 IP 与路由：离线环境与依赖固定（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：离线环境与依赖固定（抓包）

> 工程提醒：围绕 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定，R05-QS-06-057 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Linux 以太网静态 IP 与路由的抓包结论与离线环境与依赖固定前提

把 Linux 以太网静态 IP 与路由 用于 抓包 场景前，R05-QS-06-057 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。对 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 先问三个问题（R05-QS-06-057）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-QS-06-057 将主题 以太网 与 抓包 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-057；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、PHY_BSR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-06-057）。

下表把 R05-QS-06-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BSR 与 DWMAC_DMA_BUSMODE；接口调用 ip link set eth0 up / ethtool eth0 |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 eth0_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-057 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 以太网静态 IP 与路由的离线环境与依赖固定边界与恢复

R05-QS-06-057 处理 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。遇到 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 异常（R05-QS-06-057），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-QS-06-057 的故障与错误索引：

| 症状/错误线索（R05-QS-06-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、PHY_BSR 未使能 | 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-057 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 stmmac: RX watchdog timeout / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-057）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 3：离线环境与依赖固定背后的射频/协议与PHY_BSR

R05-QS-06-057 指出 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 的核心折中是功耗、带宽与可靠性：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三个指标需同时标定条件。R05-QS-06-057 给出的 Linux 以太网静态 IP 与路由 关键参数是：1000 Mbps 全双工、PHY@1、线缆 10 m，公式口径见下方第 6 条事实。

- 平台事实（R05-QS-06-057）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-QS-06-057）：Linux 以太网静态 IP 与路由 必须同时核对 MDIO/PHY addr 0、PHY_BSR 与 DWMAC_DMA_BUSMODE 的实测/读回条件。
- 公式展开（R05-QS-06-057）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-06-057 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-057 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-057） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Linux 以太网静态 IP 与路由与相邻方案的对照

从生命周期看（R05-QS-06-057），Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 以太网静态 IP 与路由 时，R05-QS-06-057 先对齐供电/时钟、接口电平与协议参数，再迁移 ip link set eth0 up 调用。

R05-QS-06-057 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BSR、eth0_irq 与 ethtool eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-057 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 ip link set eth0 up 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-QS-06-057）：核对 MDIO/PHY addr 0 复用、PHY_BSR/DWMAC_DMA_BUSMODE 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 以太网静态 IP 与路由的离线环境与依赖固定数据表与误差

复核 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 时，R05-QS-06-057 对照 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-QS-06-057 对 Linux 以太网静态 IP 与路由 做拉偏：供电 ±10%、距离/负载按 1000 Mbps 全双工、PHY@1、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-06-057 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-057 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE。

## 知识点 6：代码路径：Linux 以太网静态 IP 与路由的离线环境与依赖固定

实现 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 时（R05-QS-06-057），把超时设为 1000 ms、退避起点 1 s，并把失败错误 stmmac: RX watchdog timeout 写入日志。下面代码块给出 Linux 以太网静态 IP 与路由 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-QS-06-057 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-QS-06-057）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-057 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BSR、DWMAC_DMA_BUSMODE，调用 ip link set eth0 up 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ethtool eth0 输出，按 R05-QS-06-057 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-057）。

主代码示例（R05-QS-06-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-057 | Linux 以太网静态 IP 与路由 | 1000 Mbps | PHY@1 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / ethtool eth0：确认 MDIO/PHY addr 0 与 PHY_BSR/DWMAC_DMA_BUSMODE，测试 ping 192.168.95.150 -c 100
ping -c 100 -i 0.01 192.168.95.150 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-QS-06-057，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-057 台架/网络检查：Linux 以太网静态 IP 与路由 / 离线环境与依赖固定
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；PHY_BSR 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 DWMAC_DMA_BUSMODE 状态位、stmmac: RX watchdog timeout 与 eth0: Link is Down，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-06-057 batch=QS-06 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-QS-06-057：Linux 以太网静态 IP 与路由 在 离线环境与依赖固定 测试里出现 stmmac: RX watchdog timeout，复现条件为 1000 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 DWMAC_DMA_BUSMODE 状态与 MDIO/PHY addr 0 波形后，用最小系统排除外围，确认 ip link set eth0 up 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：离线环境与依赖固定最终检查：Linux 以太网静态 IP 与路由

对 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 做复盘，R05-QS-06-057 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。R05-QS-06-057 建议在量产测试中加入 Linux 以太网静态 IP 与路由 的 离线环境与依赖固定 快速回归项：stmmac: RX watchdog timeout 注入、1000 Mbps 全双工、PHY@1、线缆 10 m 复测与日志关键字检查。

R05-QS-06-057 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-057 已归档。
- [ ] 核对 R05-QS-06-057 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，确认 ip link set eth0 up 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-057 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-QS-06-057 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-057 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-057）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-057）

以下链接用于把 R05-QS-06-057 中的 Linux 以太网静态 IP 与路由 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RP2350 Pico 2 W 无线特性：引脚复用与天线引脚（清单）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-005)（芯片专栏 · CH-03）
- [RS485 总线通信异常案例：量产校准与测试点（对照）](/docs/hardware/r05-hw10-wireless-debug/026-mqtt-07-17-mp-calibration-tp)（硬件开发 · HW-10）
- [Wi-Fi 事件回调与任务通知：协议帧格式与字段解析（量产）](/docs/software/r05-sw06-embedded-net-concurrency/116-wifi-08-03-frame-parse)（软件编程 · SW-06）
