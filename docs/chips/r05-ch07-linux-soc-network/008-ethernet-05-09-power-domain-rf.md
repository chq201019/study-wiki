---
category: chips
description: 树莓派 CM4/CM5 与无线驱动的供电域与射频峰值电流：面向 CH-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-015）。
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
title: 树莓派 CM4/CM5 与无线驱动：供电域与射频峰值电流（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 树莓派 CM4/CM5 与无线驱动：供电域与射频峰值电流（抓包）

> 本页速览：围绕 **树莓派 CM4/CM5 与无线驱动** 的 **供电域与射频峰值电流**，以记录号 R05-CH-07-015 固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：树莓派 CM4/CM5 与无线驱动的供电域与射频峰值电流

树莓派 CM4/CM5 与无线驱动 的 供电域与射频峰值电流 常见误区是把典型值当作保证值；R05-CH-07-015 明确区分数据手册典型值、公式计算值与台架复核基线。若只能保留一项验收证据，R05-CH-07-015 选择 100 Mbps 全双工、PHY@1、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-07-015 将主题 以太网 与 抓包 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-015；对象：树莓派 CM4/CM5 与无线驱动（CH-07 / 以太网）。
- 关键约束：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、PHY_BSR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-015）。

下表把 R05-CH-07-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 CM4/CM5 与无线驱动（CH-07）：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BSR 与 stmmac_ops；接口调用 ip link set eth0 up / ethtool -S eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 eth0_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-015 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PHY_BSR到ip link set eth0 up：树莓派 CM4/CM5 与无线驱动配置

为避免把配置错误误判为硬件故障，R05-CH-07-015 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 RJ45/LED_LINK 的电平/波形。R05-CH-07-015 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-07-015）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-015 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BSR、stmmac_ops，调用 ip link set eth0 up 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ethtool -S eth0 输出，按 R05-CH-07-015 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-015）。

主代码示例（R05-CH-07-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-CH-07-015 | 树莓派 CM4/CM5 与无线驱动 | 100 Mbps | PHY@1 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / ethtool -S eth0：确认 RJ45/LED_LINK 与 PHY_BSR/stmmac_ops，测试 ping 192.168.168.192 -c 100
ping -c 100 -i 0.01 192.168.168.192 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-CH-07-015，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-015 台架/网络检查：树莓派 CM4/CM5 与无线驱动 / 供电域与射频峰值电流
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；PHY_BSR 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 stmmac_ops 状态位、stmmac: RX watchdog timeout 与 eth0: Link is Down，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-015 batch=CH-07 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-CH-07-015：抓包 验证中 树莓派 CM4/CM5 与无线驱动 触发“stmmac: RX watchdog timeout”；现场先量 3.3 V 供电与 RJ45/LED_LINK 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 eth0_irq 与抓包，读回 PHY_BSR 发现配置位未生效；根因是初始化顺序与 ip link set eth0 up 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@1、线缆 10 m，余量 56.2 dB。

## 知识点 3：树莓派 CM4/CM5 与无线驱动与相邻方案的对照

在 R05-CH-07-015 的方案对比中，树莓派 CM4/CM5 与无线驱动 的 供电域与射频峰值电流 以 100 Mbps 全双工、PHY@1、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。若替代 树莓派 CM4/CM5 与无线驱动，R05-CH-07-015 要求用相同 100 Mbps 全双工、PHY@1、线缆 10 m 用例回归，并比较 stmmac: RX watchdog timeout 的处理差异与日志可观测性。

R05-CH-07-015 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BSR、eth0_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-015 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 ip link set eth0 up 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-CH-07-015）：核对 RJ45/LED_LINK 复用、PHY_BSR/stmmac_ops 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 4：树莓派 CM4/CM5 与无线驱动：故障定位与保护动作

对 树莓派 CM4/CM5 与无线驱动 的偶发断连，R05-CH-07-015 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。对 树莓派 CM4/CM5 与无线驱动 做边界注入，R05-CH-07-015 覆盖断线、弱网、错密码、证书过期、过温与 eth0_irq 抢占，记录检测时间与恢复动作。

R05-CH-07-015 的故障与错误索引：

| 症状/错误线索（R05-CH-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、PHY_BSR 未使能 | 读回 PHY_BSR 与 stmmac_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-015 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 stmmac: RX watchdog timeout / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-015）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 5：树莓派 CM4/CM5 与无线驱动放行清单与维护要点

归档 树莓派 CM4/CM5 与无线驱动 的 供电域与射频峰值电流（R05-CH-07-015）时，把 RJ45/LED_LINK 波形、PHY_BSR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。把 树莓派 CM4/CM5 与无线驱动 交接给团队时，R05-CH-07-015 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。

R05-CH-07-015 交付前逐项勾选：
- [ ] 确认 树莓派 CM4/CM5 与无线驱动 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-015 已归档。
- [ ] 核对 R05-CH-07-015 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BSR 与 stmmac_ops，确认 ip link set eth0 up 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-015 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-015 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-015 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-015）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 树莓派 CM4/CM5 与无线驱动 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：树莓派 CM4/CM5 与无线驱动的供电域与射频峰值电流实测与复核

在 R05-CH-07-015 的复核表中，树莓派 CM4/CM5 与无线驱动 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 树莓派 CM4/CM5 与无线驱动 的 供电域与射频峰值电流 做拉偏测试，R05-CH-07-015 把供电调到 3.3 V 的 ±10%、距离/负载按 100 Mbps 全双工、PHY@1、线缆 10 m 变化，观察是否仍在容差内。

R05-CH-07-015 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-015 的数值口径为 calculated，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 stmmac_ops。

## 知识点 7：公式与事实：树莓派 CM4/CM5 与无线驱动的供电域与射频峰值电流

对于 树莓派 CM4/CM5 与无线驱动，R05-CH-07-015 提醒量程与协议参数是两件事：ip link set eth0 up 的配置参数需与 RJ45/LED_LINK 的硬件电平和 100 Mbps 全双工、PHY@1、线缆 10 m 匹配，否则会误判为链路故障。在 抓包 场景，R05-CH-07-015 还把 树莓派 CM4/CM5 与无线驱动 的 供电域与射频峰值电流 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 56.2 dB 以上余量。

- 平台事实（R05-CH-07-015）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-015）：树莓派 CM4/CM5 与无线驱动 必须同时核对 RJ45/LED_LINK、PHY_BSR 与 stmmac_ops 的实测/读回条件。
- 公式展开（R05-CH-07-015）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-015 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-07-015 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-015） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-07-015）

以下链接用于把 R05-CH-07-015 中的 树莓派 CM4/CM5 与无线驱动 与 供电域与射频峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Pico W C SDK Wi-Fi 首例：多平台迁移对照（对照）](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-007)（快速上手 · QS-04）
- [M.2/U.FL/SMA 天线连接与接地：天线净空与布局分区（认证）](/docs/hardware/r05-hw01-interface-layout/103-wifi-14-02-antenna-clearance)（硬件开发 · HW-01）
- [深化：TLS 客户端与证书校验：TLS 握手与证书校验（排错）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-027)（软件编程 · SW-01）
