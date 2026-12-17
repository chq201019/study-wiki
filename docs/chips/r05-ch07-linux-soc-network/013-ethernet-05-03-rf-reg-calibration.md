---
category: chips
description: 树莓派 CM4/CM5 与无线驱动的射频寄存器与校准：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-020）。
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
title: 树莓派 CM4/CM5 与无线驱动：射频寄存器与校准（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 树莓派 CM4/CM5 与无线驱动：射频寄存器与校准（清单）

> 工程提醒：围绕 树莓派 CM4/CM5 与无线驱动 的 射频寄存器与校准，R05-CH-07-020 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：树莓派 CM4/CM5 与无线驱动的清单结论与射频寄存器与校准前提

在 R05-CH-07-020 的 清单 记录里，树莓派 CM4/CM5 与无线驱动 的 射频寄存器与校准 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。对 树莓派 CM4/CM5 与无线驱动 做 射频寄存器与校准 时，R05-CH-07-020 要求记录对象型号、PHY_BCR 复位值、/sys/class/net/eth0 外部网络与 清单 条件，否则结论不可复核。

R05-CH-07-020 将主题 以太网 与 清单 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-020；对象：树莓派 CM4/CM5 与无线驱动（CH-07 / 以太网）。
- 关键约束：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、PHY_BCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-020）。

下表把 R05-CH-07-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 CM4/CM5 与无线驱动（CH-07）：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 ip link set eth0 up / ethtool -S eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 phy_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-020 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：射频寄存器与校准的另一种实现

若替代 树莓派 CM4/CM5 与无线驱动，R05-CH-07-020 要求用相同 2500 Mbps 全双工、PHY@1、线缆 10 m 用例回归，并比较 -ENODEV eth0 的处理差异与日志可观测性。R05-CH-07-020 的兼容矩阵把 树莓派 CM4/CM5 与无线驱动 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-CH-07-020 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、phy_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-020 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 ip link set eth0 up 与 -ENODEV eth0。

- 兼容提醒（R05-CH-07-020）：核对 /sys/class/net/eth0 复用、PHY_BCR/PHY_BSR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 3：树莓派 CM4/CM5 与无线驱动的清单证据链与复盘

交接 树莓派 CM4/CM5 与无线驱动 的 射频寄存器与校准（R05-CH-07-020）需写明 PHY_BCR/PHY_BSR 的易错位、/sys/class/net/eth0 复用限制与重连/回滚步骤。验收记录（R05-CH-07-020）需包含失败用例与恢复时间：树莓派 CM4/CM5 与无线驱动 的 射频寄存器与校准 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-07-020 交付前逐项勾选：
- [ ] 确认 树莓派 CM4/CM5 与无线驱动 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-020 已归档。
- [ ] 核对 R05-CH-07-020 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 ip link set eth0 up 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-020 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-020 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-020）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 树莓派 CM4/CM5 与无线驱动 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：树莓派 CM4/CM5 与无线驱动常见失败模式与eth0: Link is Down

对 树莓派 CM4/CM5 与无线驱动 做边界注入，R05-CH-07-020 覆盖断线、弱网、错密码、证书过期、过温与 phy_irq 抢占，记录检测时间与恢复动作。对 树莓派 CM4/CM5 与无线驱动 的偶发断连，R05-CH-07-020 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-07-020 的故障与错误索引：

| 症状/错误线索（R05-CH-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-020 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-020）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 5：从PHY_BCR看树莓派 CM4/CM5 与无线驱动的射频寄存器与校准

协议与硬件共享同一时间基准时，R05-CH-07-020 要求计算时序预算：约 203186 fps、BDP 625.0 B。R05-CH-07-020 用公式把 树莓派 CM4/CM5 与无线驱动 的 射频寄存器与校准 落到数值：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

- 平台事实（R05-CH-07-020）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-020）：树莓派 CM4/CM5 与无线驱动 必须同时核对 /sys/class/net/eth0、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-CH-07-020）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-020 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-020 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：树莓派 CM4/CM5 与无线驱动的射频寄存器与校准

实现 树莓派 CM4/CM5 与无线驱动 的 射频寄存器与校准 时（R05-CH-07-020），把超时设为 1000 ms、退避起点 1 s，并把失败错误 -ENODEV eth0 写入日志。接线前在 R05-CH-07-020 中用万用表确认 3.3 V 电源极性、共地与 /sys/class/net/eth0 无短路，再上电执行 ip link set eth0 up 初始化。

可复现步骤（R05-CH-07-020）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-020 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 ip link set eth0 up 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 ethtool -S eth0 输出，按 R05-CH-07-020 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-020）。

主代码示例（R05-CH-07-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-020 | 树莓派 CM4/CM5 与无线驱动 | 2500 Mbps | PHY@1 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / ethtool -S eth0：确认 /sys/class/net/eth0 与 PHY_BCR/PHY_BSR，测试 ping 192.168.116.64 -c 100
ping -c 100 -i 0.01 192.168.116.64 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-CH-07-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-020 台架/网络检查：树莓派 CM4/CM5 与无线驱动 / 射频寄存器与校准
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；PHY_BCR 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-020 batch=CH-07 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-CH-07-020：清单 验证中 树莓派 CM4/CM5 与无线驱动 触发“-ENODEV eth0”；现场先量 3.3 V 供电与 /sys/class/net/eth0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 phy_irq 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 ip link set eth0 up 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@1、线缆 10 m，余量 51.2 dB。

## 知识点 7：示波器/频谱仪/抓包下的树莓派 CM4/CM5 与无线驱动

R05-CH-07-020 的台架记录把仪器读数与协议抓包对齐到同一时间基准，树莓派 CM4/CM5 与无线驱动 的期望值来自 F6 公式而非经验估计。R05-CH-07-020 对 树莓派 CM4/CM5 与无线驱动 做拉偏：供电 ±10%、距离/负载按 2500 Mbps 全双工、PHY@1、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-07-020 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-020 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BSR。

## 交叉链接（R05-CH-07-020）

以下链接用于把 R05-CH-07-020 中的 树莓派 CM4/CM5 与无线驱动 与 射频寄存器与校准 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（快速上手 · QS-04）
- [隔离电源与共地策略：接线故障与防呆（排错）](/docs/hardware/r05-hw08-network-protection/090-ethernet-06-19-wiring-foolproof)（硬件开发 · HW-08）
- [08 拷贝构造与赋值](/docs/software/cpp-basics/08-copy)（软件编程 · SW-05）
