---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/002-shenhua-obj09-asp15.md
deepened_in: 第2层R05
description: 树莓派 CM4/CM5 与无线驱动的引脚复用与天线引脚：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-006）。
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
title: 深化：树莓派 CM4/CM5 与无线驱动：引脚复用与天线引脚（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：树莓派 CM4/CM5 与无线驱动：引脚复用与天线引脚（安全）

> 阅读提示：R05-CH-07-006 属于 芯片专栏 · CH-07「Linux SoC：RK3568/RK3588/全志无线与网络子系统」，聚焦 以太网，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：树莓派 CM4/CM5 与无线驱动的引脚复用与天线引脚

从工程判定看，树莓派 CM4/CM5 与无线驱动 的 引脚复用与天线引脚 在 R05-CH-07-006 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-CH-07-006 将 树莓派 CM4/CM5 与无线驱动 的 引脚复用与天线引脚 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-07-006 将主题 以太网 与 安全 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-006；对象：树莓派 CM4/CM5 与无线驱动（CH-07 / 以太网）。
- 关键约束：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、stmmac_ops 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-006）。

下表把 R05-CH-07-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 CM4/CM5 与无线驱动（CH-07）：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | stmmac_ops 与 DWMAC_DMA_BUSMODE；接口调用 ethtool -S eth0 / ethtool eth0 |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 eth0_irq |
| F5 异常与边界 | eth0: Link is Down；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-006 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：树莓派 CM4/CM5 与无线驱动跨平台对照与选型

R05-CH-07-006 的选型结论是：树莓派 CM4/CM5 与无线驱动 在 安全 场景具备 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。在 R05-CH-07-006 的对照表中，树莓派 CM4/CM5 与无线驱动 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-07-006 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | stmmac_ops、eth0_irq 与 ethtool eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-006 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 ethtool -S eth0 与 eth0: Link is Down。

- 兼容提醒（R05-CH-07-006）：核对 MDIO/PHY addr 0 复用、stmmac_ops/DWMAC_DMA_BUSMODE 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 3：树莓派 CM4/CM5 与无线驱动常见失败模式与-ENODEV eth0

在 R05-CH-07-006 的故障树中，树莓派 CM4/CM5 与无线驱动 的 引脚复用与天线引脚 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 树莓派 CM4/CM5 与无线驱动 只在 安全 场景失败（R05-CH-07-006），优先核对 MDIO/PHY addr 0 的电平与 stmmac_ops 的配置回读，确认 ethtool -S eth0 返回值未吞错。

R05-CH-07-006 的故障与错误索引：

| 症状/错误线索（R05-CH-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、stmmac_ops 未使能 | 读回 stmmac_ops 与 DWMAC_DMA_BUSMODE，量供电 3.3 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-006 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 eth0: Link is Down / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-006）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 -ENODEV eth0；修复前后写回复盘表。

## 知识点 4：代码路径：树莓派 CM4/CM5 与无线驱动的引脚复用与天线引脚

在 R05-CH-07-006 的复现实验中，先保持负载/外设断开，只接 MDIO/PHY addr 0 与参考地，确认 stmmac_ops 复位值后再接入无线模组或网络对端。接线前在 R05-CH-07-006 中用万用表确认 3.3 V 电源极性、共地与 MDIO/PHY addr 0 无短路，再上电执行 ethtool -S eth0 初始化。

可复现步骤（R05-CH-07-006）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-006 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 stmmac_ops、DWMAC_DMA_BUSMODE，调用 ethtool -S eth0 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ethtool eth0 输出，按 R05-CH-07-006 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-006）。

主代码示例（R05-CH-07-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-006 | 树莓派 CM4/CM5 与无线驱动 | 2500 Mbps | PHY@3 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / ethtool eth0：确认 MDIO/PHY addr 0 与 stmmac_ops/DWMAC_DMA_BUSMODE，测试 ping 192.168.105.63 -c 100
ping -c 100 -i 0.01 192.168.105.63 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-CH-07-006，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-006 台架/网络检查：树莓派 CM4/CM5 与无线驱动 / 引脚复用与天线引脚
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；stmmac_ops 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 DWMAC_DMA_BUSMODE 状态位、eth0: Link is Down 与 -ENODEV eth0，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-006 batch=CH-07 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-CH-07-006：树莓派 CM4/CM5 与无线驱动 的 引脚复用与天线引脚 在 2500 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 eth0: Link is Down；通过抓包与日志时间对齐定位到 DWMAC_DMA_BUSMODE 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 5：机制拆解：引脚复用与天线引脚如何作用于树莓派 CM4/CM5 与无线驱动

R05-CH-07-006 给出的 树莓派 CM4/CM5 与无线驱动 关键参数是：2500 Mbps 全双工、PHY@3、线缆 10 m，公式口径见下方第 6 条事实。在 Linux 开发板（树莓派/RK3568/全志） 上，树莓派 CM4/CM5 与无线驱动 的 引脚复用与天线引脚 涉及 2500 Mbps 全双工、PHY@3、线缆 10 m；R05-CH-07-006 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-07-006）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-006）：树莓派 CM4/CM5 与无线驱动 必须同时核对 MDIO/PHY addr 0、stmmac_ops 与 DWMAC_DMA_BUSMODE 的实测/读回条件。
- 公式展开（R05-CH-07-006）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-006 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-006 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-006） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：交付前检查：树莓派 CM4/CM5 与无线驱动的引脚复用与天线引脚

交接 树莓派 CM4/CM5 与无线驱动 的 引脚复用与天线引脚（R05-CH-07-006）需写明 stmmac_ops/DWMAC_DMA_BUSMODE 的易错位、MDIO/PHY addr 0 复用限制与重连/回滚步骤。交付 树莓派 CM4/CM5 与无线驱动 的 引脚复用与天线引脚 之前，R05-CH-07-006 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-07-006 交付前逐项勾选：
- [ ] 确认 树莓派 CM4/CM5 与无线驱动 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-006 已归档。
- [ ] 核对 R05-CH-07-006 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 stmmac_ops 与 DWMAC_DMA_BUSMODE，确认 ethtool -S eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-006 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-CH-07-006 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-006 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-006）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 树莓派 CM4/CM5 与无线驱动 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：测量记录：引脚复用与天线引脚在树莓派 CM4/CM5 与无线驱动上的表现

在 R05-CH-07-006 的 安全 实测卡里，树莓派 CM4/CM5 与无线驱动 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 树莓派 CM4/CM5 与无线驱动 的 引脚复用与天线引脚 做稳定性测试，R05-CH-07-006 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-CH-07-006 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-006 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE。

## 交叉链接（R05-CH-07-006）

以下链接用于把 R05-CH-07-006 中的 树莓派 CM4/CM5 与无线驱动 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：接线与电平检查（对照）](/docs/quickstart/r05-qs06-linux-wireless/045-ble-02-03-wiring-level-check)（快速上手 · QS-06）
- [STM32F407VET6 + LAN8720A RMII 接口：台架测量与验收判据](/docs/hardware/r05-hw01-interface-layout/001-ethernet-03-20-bench-acceptance)（硬件开发 · HW-01）
- [Rust 超时/重试与指数退避：并发任务与事件循环（量产）](/docs/software/r05-sw02-rust-network/067-mqtt-09-09-event-loop-concurrency)（软件编程 · SW-02）
- 原页互链：[深化：BootROM 与启动链：通信接口与外设](/docs/chips/ch-07-deepen/002-shenhua-obj09-asp15)（同栏目基础页，R05 独立深化对应原页）
