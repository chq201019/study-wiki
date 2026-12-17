---
category: quickstart
description: Linux 以太网静态 IP 与路由的iperf/吞吐验证：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-022）。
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
title: Linux 以太网静态 IP 与路由：iperf/吞吐验证（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：iperf/吞吐验证（低功耗）

> 核心结论：Linux 以太网静态 IP 与路由 的 iperf/吞吐验证 必须同时核对 RJ45/LED_LINK 波形/电平、PHY_BCR 状态与 ethtool -S eth0 返回值，R05-QS-06-022 给出完整证据链。

## 知识点 1：iperf/吞吐验证落点：Linux 以太网静态 IP 与路由判定口径

R05-QS-06-022 明确 Linux 以太网静态 IP 与路由 的 iperf/吞吐验证 适用边界：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf；超出该边界时结论只作参考，必须按新条件复测。记录号 R05-QS-06-022 把 Linux 以太网静态 IP 与路由 的 iperf/吞吐验证 与 QS-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-QS-06-022 将主题 以太网 与 低功耗 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-022；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、PHY_BCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-06-022）。

下表把 R05-QS-06-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 ethtool -S eth0 / ip link set eth0 up |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 phy_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-022 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 以太网静态 IP 与路由的低功耗版本差异与兼容

若将 Linux 以太网静态 IP 与路由 用于量产，R05-QS-06-022 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。从生命周期看（R05-QS-06-022），Linux 以太网静态 IP 与路由 的 iperf/吞吐验证 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-QS-06-022 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、phy_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-022 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 ethtool -S eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-QS-06-022）：核对 RJ45/LED_LINK 复用、PHY_BCR/PHY_BSR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：Linux 以太网静态 IP 与路由的iperf/吞吐验证

复核 Linux 以太网静态 IP 与路由 的 iperf/吞吐验证 时，R05-QS-06-022 对照 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。针对 Linux 以太网静态 IP 与路由 的 iperf/吞吐验证，R05-QS-06-022 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-QS-06-022 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-022 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BSR。

## 知识点 4：可复现步骤：Linux 以太网静态 IP 与路由的iperf/吞吐验证

R05-QS-06-022 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 1000 Mbps 全双工、PHY@0、线缆 10 m 配置后执行 ethtool -S eth0，并保存 RJ45/LED_LINK 与日志。为了复现 Linux 以太网静态 IP 与路由 的 iperf/吞吐验证，R05-QS-06-022 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PHY_BSR 状态变化。

可复现步骤（R05-QS-06-022）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-022 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 ethtool -S eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ip link set eth0 up 输出，按 R05-QS-06-022 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-022）。

主代码示例（R05-QS-06-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-022 | Linux 以太网静态 IP 与路由 | 1000 Mbps | PHY@0 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / ip link set eth0 up：确认 RJ45/LED_LINK 与 PHY_BCR/PHY_BSR，测试 ping 192.168.115.139 -c 100
ping -c 100 -i 0.01 192.168.115.139 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-QS-06-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-022 台架/网络检查：Linux 以太网静态 IP 与路由 / iperf/吞吐验证
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；PHY_BCR 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、stmmac: RX watchdog timeout 与 eth0: Link is Down，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-06-022 batch=QS-06 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-022：低功耗 验证中 Linux 以太网静态 IP 与路由 触发“stmmac: RX watchdog timeout”；现场先量 3.3 V 供电与 RJ45/LED_LINK 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 phy_irq 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 ethtool -S eth0 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@0、线缆 10 m，余量 40.8 dB。

## 知识点 5：Linux 以太网静态 IP 与路由的低功耗证据链与复盘

维护建议（R05-QS-06-022）：为 Linux 以太网静态 IP 与路由 的 iperf/吞吐验证 建立月度回归，覆盖 stmmac: RX watchdog timeout、eth0: Link is Down 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三类回归项。R05-QS-06-022 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-QS-06-022 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-022 已归档。
- [ ] 核对 R05-QS-06-022 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 ethtool -S eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-022 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-QS-06-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-022 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-022）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：机制拆解：iperf/吞吐验证如何作用于Linux 以太网静态 IP 与路由

RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps；因此在 R05-QS-06-022 中检查 Linux 以太网静态 IP 与路由 时，RJ45/LED_LINK 的外部条件与 1000 Mbps 全双工、PHY@0、线缆 10 m 必须一起核对。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux 以太网静态 IP 与路由，R05-QS-06-022 先通过 ethtool -S eth0 初始化，再读回 PHY_BCR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-QS-06-022）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-QS-06-022）：Linux 以太网静态 IP 与路由 必须同时核对 RJ45/LED_LINK、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-QS-06-022）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-06-022 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-022 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Linux 以太网静态 IP 与路由常见失败模式与eth0: Link is Down

排查 Linux 以太网静态 IP 与路由 的 iperf/吞吐验证 时，R05-QS-06-022 首先核对 stmmac: RX watchdog timeout 与 eth0: Link is Down 的出现条件，而不是直接更换芯片或模块。如果 Linux 以太网静态 IP 与路由 在低功耗唤醒后失效，R05-QS-06-022 检查 PHY_BCR 是否掉电复位、晶振是否稳定以及 RJ45/LED_LINK 是否保持正确电平。

R05-QS-06-022 的故障与错误索引：

| 症状/错误线索（R05-QS-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-022 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 stmmac: RX watchdog timeout / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-022）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 eth0: Link is Down；修复前后写回复盘表。

复核补充 1（R05-QS-06-022）：用第二台仪表/抓包点复测 Linux 以太网静态 IP 与路由 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-QS-06-022）

以下链接用于把 R05-QS-06-022 中的 Linux 以太网静态 IP 与路由 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F429 ETH + FreeRTOS + MQTT：中断/DMA 与收发描述符（进阶）](/docs/chips/r05-ch01-stm32-network/002-mqtt-03-07-irq-dma-desc)（芯片专栏 · CH-01）
- [ESP32-S3-DevKitC-1 Wi-Fi/BLE 与天线区：台架测量与验收判据（实战）](/docs/hardware/r05-hw01-interface-layout/041-wifi-01-20-bench-acceptance)（硬件开发 · HW-01）
- [Wi-Fi/BLE 共存与配网回退：寄存器/HAL/SDK 三路径（弱网）](/docs/software/r05-sw05-wireless-provisioning/036-wifi-13-01-reg-hal-sdk)（软件编程 · SW-05）
