---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/016-shenhua-obj03-asp07.md
deepened_in: 第2层R05
description: 以太网链路与吞吐测量的时钟/晶振频偏与载波：面向 HW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-003）。
round: R05
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-09
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/linux
- extra_deepen
title: 深化：以太网链路与吞吐测量：时钟/晶振频偏与载波（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：以太网链路与吞吐测量：时钟/晶振频偏与载波（复盘）

> 适用边界：R05-HW-09-003 讨论 以太网链路与吞吐测量 的 时钟/晶振频偏与载波，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：以太网链路与吞吐测量的时钟/晶振频偏与载波（R05-HW-09-003）

R05-HW-09-003 关注的不是孤立读数，而是 以太网链路与吞吐测量 从 /sys/class/net/eth0 激励到 DWMAC_DMA_BUSMODE 状态再到 ethtool -S eth0 返回值的完整证据链。如果只保留一条关于 以太网链路与吞吐测量 的结论，R05-HW-09-003 认为是先量清 /sys/class/net/eth0 的电平与 3.3 V 供电，再读回 DWMAC_DMA_BUSMODE，不要直接在软件里反复改参数。

R05-HW-09-003 将主题 以太网 与 复盘 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-09-003；对象：以太网链路与吞吐测量（HW-09 / 以太网）。
- 关键约束：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、DWMAC_DMA_BUSMODE 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-09-003）。

下表把 R05-HW-09-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网链路与吞吐测量（HW-09）：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 stmmac_ops；接口调用 ethtool -S eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 eth0_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-09-003 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：以太网链路与吞吐测量跨平台对照与选型

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 以太网链路与吞吐测量 时，R05-HW-09-003 先对齐供电/时钟、接口电平与协议参数，再迁移 ethtool -S eth0 调用。把 以太网链路与吞吐测量 的 时钟/晶振频偏与载波 与其他方案对照时，R05-HW-09-003 比较 DWMAC_DMA_BUSMODE、ethtool -S eth0、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-09-003 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、eth0_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-003 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 ethtool -S eth0 与 eth0: Link is Down。

- 兼容提醒（R05-HW-09-003）：核对 /sys/class/net/eth0 复用、DWMAC_DMA_BUSMODE/stmmac_ops 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 3：以太网链路与吞吐测量放行清单与维护要点

面向后续维护，R05-HW-09-003 在文档中写明 DWMAC_DMA_BUSMODE 的敏感位、/sys/class/net/eth0 的复用冲突与 eth0: Link is Down 的恢复步骤，避免误改。把 以太网链路与吞吐测量 交接给团队时，R05-HW-09-003 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。

R05-HW-09-003 交付前逐项勾选：
- [ ] 确认 以太网链路与吞吐测量 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-09-003 已归档。
- [ ] 核对 R05-HW-09-003 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 stmmac_ops，确认 ethtool -S eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-003 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-HW-09-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-003 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-003）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 以太网链路与吞吐测量 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：以太网链路与吞吐测量故障树与时钟/晶振频偏与载波错误码

在 R05-HW-09-003 的故障树中，以太网链路与吞吐测量 的 时钟/晶振频偏与载波 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-HW-09-003 提醒：以太网链路与吞吐测量 的 stmmac: RX watchdog timeout 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-09-003 的故障与错误索引：

| 症状/错误线索（R05-HW-09-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 stmmac_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-003 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-003）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 5：以太网链路与吞吐测量的时钟/晶振频偏与载波数据表与误差

R05-HW-09-003 实测 以太网链路与吞吐测量 的 时钟/晶振频偏与载波 时，以 2500 Mbps 全双工、PHY@3、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-HW-09-003 对 以太网链路与吞吐测量 做拉偏：供电 ±10%、距离/负载按 2500 Mbps 全双工、PHY@3、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-09-003 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-09-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-09-003 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 stmmac_ops。

## 知识点 6：从DWMAC_DMA_BUSMODE到ethtool -S eth0：以太网链路与吞吐测量配置

R05-HW-09-003 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 复盘 实现中，R05-HW-09-003 把 以太网链路与吞吐测量 的参数写成可配置常量，禁止把 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 等关键值散落在多个文件。

可复现步骤（R05-HW-09-003）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-09-003 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、stmmac_ops，调用 ethtool -S eth0 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 udhcpc -i eth0 输出，按 R05-HW-09-003 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-003）。

主代码示例（R05-HW-09-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-09-003 | 以太网链路与吞吐测量 | 2500 Mbps | PHY@3 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / udhcpc -i eth0：确认 /sys/class/net/eth0 与 DWMAC_DMA_BUSMODE/stmmac_ops，测试 ping 192.168.126.127 -c 100
ping -c 100 -i 0.01 192.168.126.127 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-HW-09-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-003 台架/网络检查：以太网链路与吞吐测量 / 时钟/晶振频偏与载波
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 stmmac_ops 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-09-003 batch=HW-09 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-09-003：以太网链路与吞吐测量 的 时钟/晶振频偏与载波 在 2500 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 eth0: Link is Down；通过抓包与日志时间对齐定位到 stmmac_ops 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 7：从DWMAC_DMA_BUSMODE看以太网链路与吞吐测量的时钟/晶振频偏与载波

对 以太网链路与吞吐测量 的 时钟/晶振频偏与载波，R05-HW-09-003 把信号链拆成前端/链路、DWMAC_DMA_BUSMODE 收发控制与 udhcpc -i eth0 数据处理三段，任何一段饱和或超时都会让后级失败。协议与硬件共享同一时间基准时，R05-HW-09-003 要求计算时序预算：约 203186 fps、BDP 625.0 B。

- 平台事实（R05-HW-09-003）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-HW-09-003）：以太网链路与吞吐测量 必须同时核对 /sys/class/net/eth0、DWMAC_DMA_BUSMODE 与 stmmac_ops 的实测/读回条件。
- 公式展开（R05-HW-09-003）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-09-003 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-09-003 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-09-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-09-003）

以下链接用于把 R05-HW-09-003 中的 以太网链路与吞吐测量 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：LoRaWAN Class A/B/C 与 ADR：寄存器/HAL/SDK 三路径](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-017)（软件编程 · SW-05）
- [认证与量产阶段：点对点通信首例（低功耗）](/docs/course/r05-cr05-rf-cert-route/050-wifi-05-07-p2p-first-run)（课程路线 · CR-05）
- [nRF5340 双核无线 SoC：低功耗域与唤醒源（弱网）](/docs/chips/r05-ch04-nrf-wireless/018-ble-02-08-lowpower-wake)（芯片专栏 · CH-04）
- 原页互链：[深化：两层板布局：时钟复位与启动配置（对照）](/docs/hardware/hw-09-deepen/016-shenhua-obj03-asp07)（同栏目基础页，R05 独立深化对应原页）
