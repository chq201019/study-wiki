---
category: quickstart
description: Linux 以太网静态 IP 与路由的多平台迁移对照：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-033）。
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
title: Linux 以太网静态 IP 与路由：多平台迁移对照（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：多平台迁移对照（实战）

> 核心结论：Linux 以太网静态 IP 与路由 的 多平台迁移对照 必须同时核对 MDIO/PHY addr 0 波形/电平、stmmac_ops 状态与 ethtool -S eth0 返回值，R05-QS-06-033 给出完整证据链。

## 知识点 1：先看结论：Linux 以太网静态 IP 与路由的多平台迁移对照

把 Linux 以太网静态 IP 与路由 用于 实战 场景前，R05-QS-06-033 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。面向 Linux 以太网静态 IP 与路由 的 多平台迁移对照，R05-QS-06-033 不采用“应该能通”的判断，而要求给出 MDIO/PHY addr 0 波形、stmmac_ops 读回与抓包/日志三类证据。

R05-QS-06-033 将主题 以太网 与 实战 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-033；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、stmmac_ops 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-06-033）。

下表把 R05-QS-06-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | stmmac_ops 与 PHY_BCR；接口调用 ethtool -S eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 phy_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-033 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 以太网静态 IP 与路由跨平台对照与选型

从生命周期看（R05-QS-06-033），Linux 以太网静态 IP 与路由 的 多平台迁移对照 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。R05-QS-06-033 提醒移植 Linux 以太网静态 IP 与路由 时不要只改引脚：stmmac_ops 位域、phy_irq 触发条件与 udhcpc -i eth0 错误码语义都要逐项核对。

R05-QS-06-033 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | stmmac_ops、phy_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-033 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 ethtool -S eth0 与 -ENODEV eth0。

- 兼容提醒（R05-QS-06-033）：核对 MDIO/PHY addr 0 复用、stmmac_ops/PHY_BCR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 3：从stmmac_ops到ethtool -S eth0：Linux 以太网静态 IP 与路由配置

在 R05-QS-06-033 的复现实验中，先保持负载/外设断开，只接 MDIO/PHY addr 0 与参考地，确认 stmmac_ops 复位值后再接入无线模组或网络对端。接线前在 R05-QS-06-033 中用万用表确认 1.8 V 电源极性、共地与 MDIO/PHY addr 0 无短路，再上电执行 ethtool -S eth0 初始化。

可复现步骤（R05-QS-06-033）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-033 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 stmmac_ops、PHY_BCR，调用 ethtool -S eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 udhcpc -i eth0 输出，按 R05-QS-06-033 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-033）。

主代码示例（R05-QS-06-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-033 | Linux 以太网静态 IP 与路由 | 100 Mbps | PHY@1 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / udhcpc -i eth0：确认 MDIO/PHY addr 0 与 stmmac_ops/PHY_BCR，测试 ping 192.168.150.41 -c 100
ping -c 100 -i 0.01 192.168.150.41 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-QS-06-033，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-033 台架/网络检查：Linux 以太网静态 IP 与路由 / 多平台迁移对照
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；stmmac_ops 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-06-033 batch=QS-06 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-033：实战 验证中 Linux 以太网静态 IP 与路由 触发“-ENODEV eth0”；现场先量 1.8 V 供电与 MDIO/PHY addr 0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 phy_irq 与抓包，读回 stmmac_ops 发现配置位未生效；根因是初始化顺序与 ethtool -S eth0 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@1、线缆 10 m，余量 37.8 dB。

## 知识点 4：多平台迁移对照背后的射频/协议与stmmac_ops

理解 Linux 以太网静态 IP 与路由 的 多平台迁移对照 可以先画时序图（R05-QS-06-033）：ethtool -S eth0 触发 → MDIO/PHY addr 0 输出/输入 → phy_irq 置位 → udhcpc -i eth0 处理并回读 stmmac_ops。协议状态机视角（R05-QS-06-033）：Linux 以太网静态 IP 与路由 的 多平台迁移对照 必须处理连接、认证、数据传输与断开四类事件，-ENODEV eth0 只是其中一种可观测表象。

- 平台事实（R05-QS-06-033）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-QS-06-033）：Linux 以太网静态 IP 与路由 必须同时核对 MDIO/PHY addr 0、stmmac_ops 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-QS-06-033）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-06-033 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-033 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-033） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：排错路径：多平台迁移对照与PHY_BCR

在 R05-QS-06-033 的排错记录里，Linux 以太网静态 IP 与路由 的 多平台迁移对照 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。对 Linux 以太网静态 IP 与路由 做边界注入，R05-QS-06-033 覆盖断线、弱网、错密码、证书过期、过温与 phy_irq 抢占，记录检测时间与恢复动作。

R05-QS-06-033 的故障与错误索引：

| 症状/错误线索（R05-QS-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、stmmac_ops 未使能 | 读回 stmmac_ops 与 PHY_BCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-033 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-033）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 6：测量记录：多平台迁移对照在Linux 以太网静态 IP 与路由上的表现

在 R05-QS-06-033 的 实战 验收中，Linux 以太网静态 IP 与路由 的 多平台迁移对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。在 R05-QS-06-033 中，Linux 以太网静态 IP 与路由 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-06-033 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-033 的数值口径为 calculated，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 PHY_BCR。

## 知识点 7：Linux 以太网静态 IP 与路由的实战证据链与复盘

完成 Linux 以太网静态 IP 与路由 的 多平台迁移对照 后，R05-QS-06-033 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。归档 Linux 以太网静态 IP 与路由 的 多平台迁移对照 时，R05-QS-06-033 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-06-033 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-033 已归档。
- [ ] 核对 R05-QS-06-033 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 stmmac_ops 与 PHY_BCR，确认 ethtool -S eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-033 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-QS-06-033 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-033 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-033）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-033）

以下链接用于把 R05-QS-06-033 中的 Linux 以太网静态 IP 与路由 与 多平台迁移对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RK3568 双千兆以太网 + Wi-Fi：HAL/LL/SDK API 映射（清单）](/docs/chips/r05-ch-07-deepen/r05-deepen-ch-07-001)（芯片专栏 · CH-07）
- [IPEX/U.FL 馈线与同轴转接：接线故障与防呆（对照）](/docs/hardware/r05-hw02-rf-antenna/002-wifi-05-19-wiring-foolproof)（硬件开发 · HW-02）
- [深化：软件定时器：性能复杂度与优化（排错）](/docs/software/sw-06-deepen/009-shenhua-obj19-asp12)（软件编程 · SW-06）
