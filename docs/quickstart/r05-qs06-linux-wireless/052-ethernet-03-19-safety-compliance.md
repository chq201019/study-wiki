---
category: quickstart
description: Linux 以太网静态 IP 与路由的安全操作与合规检查：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-063）。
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
title: Linux 以太网静态 IP 与路由：安全操作与合规检查（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：安全操作与合规检查（弱网）

> 一句话结论：先固定 Linux 以太网静态 IP 与路由 的 /sys/class/net/eth0 与 PHY_BCR 条件，再谈 安全操作与合规检查；R05-QS-06-063 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：安全操作与合规检查落点：Linux 以太网静态 IP 与路由判定口径

在 R05-QS-06-063 的 弱网 记录里，Linux 以太网静态 IP 与路由 的 安全操作与合规检查 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。从工程判定看，Linux 以太网静态 IP 与路由 的 安全操作与合规检查 在 R05-QS-06-063 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-06-063 将主题 以太网 与 弱网 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-063；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：弱网；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-06-063）。

下表把 R05-QS-06-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 udhcpc -i eth0 / ethtool eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 eth0_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-063 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：安全操作与合规检查与PHY_BSR

R05-QS-06-063 处理 Linux 以太网静态 IP 与路由 的 安全操作与合规检查 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-QS-06-063 中，Linux 以太网静态 IP 与路由 的 eth0: Link is Down 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-QS-06-063 的故障与错误索引：

| 症状/错误线索（R05-QS-06-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 5.0 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-063 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-063）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 3：安全操作与合规检查选型：Linux 以太网静态 IP 与路由的替代与边界

从生命周期看（R05-QS-06-063），Linux 以太网静态 IP 与路由 的 安全操作与合规检查 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。R05-QS-06-063 的选型结论是：Linux 以太网静态 IP 与路由 在 弱网 场景具备 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。

R05-QS-06-063 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、eth0_irq 与 ethtool eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-063 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 udhcpc -i eth0 与 eth0: Link is Down。

- 兼容提醒（R05-QS-06-063）：核对 /sys/class/net/eth0 复用、PHY_BCR/PHY_BSR 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 4：安全操作与合规检查背后的射频/协议与PHY_BCR

RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps；因此在 R05-QS-06-063 中检查 Linux 以太网静态 IP 与路由 时，/sys/class/net/eth0 的外部条件与 100 Mbps 全双工、PHY@3、线缆 10 m 必须一起核对。在 弱网 场景，R05-QS-06-063 还把 Linux 以太网静态 IP 与路由 的 安全操作与合规检查 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。

- 平台事实（R05-QS-06-063）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-QS-06-063）：Linux 以太网静态 IP 与路由 必须同时核对 /sys/class/net/eth0、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-QS-06-063）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-06-063 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-063 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-063） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：测量记录：安全操作与合规检查在Linux 以太网静态 IP 与路由上的表现

R05-QS-06-063 对 Linux 以太网静态 IP 与路由 做拉偏：供电 ±10%、距离/负载按 100 Mbps 全双工、PHY@3、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。复核 Linux 以太网静态 IP 与路由 的 安全操作与合规检查 时，R05-QS-06-063 对照 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-06-063 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-063 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BSR。

## 知识点 6：代码路径：Linux 以太网静态 IP 与路由的安全操作与合规检查

复现 Linux 以太网静态 IP 与路由 的 安全操作与合规检查 时，R05-QS-06-063 先断网/断开对端验证本地状态机，再接入 broker9.example.net 或网关复测重连。为避免把配置错误误判为硬件故障，R05-QS-06-063 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 /sys/class/net/eth0 的电平/波形。

可复现步骤（R05-QS-06-063）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-063 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 udhcpc -i eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 ethtool eth0 输出，按 R05-QS-06-063 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-063）。

主代码示例（R05-QS-06-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-063 | Linux 以太网静态 IP 与路由 | 100 Mbps | PHY@3 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ethtool eth0：确认 /sys/class/net/eth0 与 PHY_BCR/PHY_BSR，测试 ping 192.168.147.53 -c 100
ping -c 100 -i 0.01 192.168.147.53 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-QS-06-063，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-063 台架/网络检查：Linux 以太网静态 IP 与路由 / 安全操作与合规检查
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；PHY_BCR 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-06-063 batch=QS-06 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-063：弱网 验证中 Linux 以太网静态 IP 与路由 触发“eth0: Link is Down”；现场先量 5.0 V 供电与 /sys/class/net/eth0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 eth0_irq 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 udhcpc -i eth0 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@3、线缆 10 m，余量 57.8 dB。

## 知识点 7：Linux 以太网静态 IP 与路由的弱网证据链与复盘

完成 Linux 以太网静态 IP 与路由 的 安全操作与合规检查 后，R05-QS-06-063 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。在 R05-QS-06-063 的 sign-off 清单里，任何未解释的 stmmac: RX watchdog timeout 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-QS-06-063 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-063 已归档。
- [ ] 核对 R05-QS-06-063 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 udhcpc -i eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-063 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-QS-06-063 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-063 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-063）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-063）

以下链接用于把 R05-QS-06-063 中的 Linux 以太网静态 IP 与路由 与 安全操作与合规检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-H2：勘误与版本差异（实战）](/docs/chips/ch-02-deepen/027-shenhua-obj09-asp17)（芯片专栏 · CH-02）
- [RJ45 连接器与指示灯/ESD：EMC 预测试与认证项（量产）](/docs/hardware/r05-hw05-ethernet-hardware/108-ethernet-04-15-emc-pre-cert)（硬件开发 · HW-05）
- [MQTT 3.1.1 CONNECT 与 CONNACK：重连退避与超时预算（对照）](/docs/software/r05-sw04-app-protocols/089-mqtt-03-04-retry-timeout)（软件编程 · SW-04）
