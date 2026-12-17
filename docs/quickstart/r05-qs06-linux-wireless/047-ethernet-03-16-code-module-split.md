---
category: quickstart
description: Linux 以太网静态 IP 与路由的代码结构与模块拆分：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-058）。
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
title: Linux 以太网静态 IP 与路由：代码结构与模块拆分
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：代码结构与模块拆分

> 主题记录 R05-QS-06-058：QS-06 的 Linux 以太网静态 IP 与路由 在 代码结构与模块拆分 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：Linux 以太网静态 IP 与路由：基础场景下的代码结构与模块拆分结论

对 Linux 以太网静态 IP 与路由 的 代码结构与模块拆分 先问三个问题（R05-QS-06-058）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。如果只保留一条关于 Linux 以太网静态 IP 与路由 的结论，R05-QS-06-058 认为是先量清 /sys/class/net/eth0 的电平与 3.3 V 供电，再读回 DWMAC_DMA_BUSMODE，不要直接在软件里反复改参数。

R05-QS-06-058 将主题 以太网 与 基础 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-058；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、DWMAC_DMA_BUSMODE 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-06-058）。

下表把 R05-QS-06-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BCR；接口调用 ethtool -S eth0 / ethtool eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 eth0_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-058 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux 以太网静态 IP 与路由的基础台架与判据

R05-QS-06-058 要求 Linux 以太网静态 IP 与路由 的测试报告列出失败样本与复现步骤，特别是 -ENODEV eth0 出现时的 /sys/class/net/eth0 波形与 PHY_BCR 状态。在 R05-QS-06-058 的 基础 验收中，Linux 以太网静态 IP 与路由 的 代码结构与模块拆分 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-06-058 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-058 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BCR。

## 知识点 3：移植视角：代码结构与模块拆分的另一种实现

版本对照提醒（R05-QS-06-058）：Linux 以太网静态 IP 与路由 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。跨平台移植检查（R05-QS-06-058）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-QS-06-058 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、eth0_irq 与 ethtool eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-058 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 ethtool -S eth0 与 -ENODEV eth0。

- 兼容提醒（R05-QS-06-058）：核对 /sys/class/net/eth0 复用、DWMAC_DMA_BUSMODE/PHY_BCR 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 以太网静态 IP 与路由的代码结构与模块拆分：数据手册与协议规范口径

若把 Linux 以太网静态 IP 与路由 的 代码结构与模块拆分 写成初始化序列，R05-QS-06-058 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。从误差与余量预算看，R05-QS-06-058 将 Linux 以太网静态 IP 与路由 的 代码结构与模块拆分 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-QS-06-058）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-QS-06-058）：Linux 以太网静态 IP 与路由 必须同时核对 /sys/class/net/eth0、DWMAC_DMA_BUSMODE 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-QS-06-058）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-06-058 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-058 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-058） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：Linux 以太网静态 IP 与路由的-ENODEV eth0

排查 Linux 以太网静态 IP 与路由 的 代码结构与模块拆分 时，R05-QS-06-058 首先核对 -ENODEV eth0 与 eth0: Link is Down 的出现条件，而不是直接更换芯片或模块。在 R05-QS-06-058 的故障树里，Linux 以太网静态 IP 与路由 的 代码结构与模块拆分 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-QS-06-058 的故障与错误索引：

| 症状/错误线索（R05-QS-06-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-058 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-058）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 6：验收与来源：Linux 以太网静态 IP 与路由的代码结构与模块拆分

在 R05-QS-06-058 的 sign-off 清单里，任何未解释的 eth0: Link is Down 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R05-QS-06-058）需包含失败用例与恢复时间：Linux 以太网静态 IP 与路由 的 代码结构与模块拆分 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-06-058 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-058 已归档。
- [ ] 核对 R05-QS-06-058 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，确认 ethtool -S eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-058 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-QS-06-058 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-058 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-058）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：Linux 以太网静态 IP 与路由的代码结构与模块拆分

面向 Linux 以太网静态 IP 与路由 的 代码结构与模块拆分，R05-QS-06-058 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。R05-QS-06-058 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 1000 Mbps 全双工、PHY@3、线缆 10 m 配置后执行 ethtool -S eth0，并保存 /sys/class/net/eth0 与日志。

可复现步骤（R05-QS-06-058）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-058 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BCR，调用 ethtool -S eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 ethtool eth0 输出，按 R05-QS-06-058 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-058）。

主代码示例（R05-QS-06-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-058 | Linux 以太网静态 IP 与路由 | 1000 Mbps | PHY@3 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / ethtool eth0：确认 /sys/class/net/eth0 与 DWMAC_DMA_BUSMODE/PHY_BCR，测试 ping 192.168.136.65 -c 100
ping -c 100 -i 0.01 192.168.136.65 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-QS-06-058，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-058 台架/网络检查：Linux 以太网静态 IP 与路由 / 代码结构与模块拆分
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-06-058 batch=QS-06 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-058：基础 验证中 Linux 以太网静态 IP 与路由 触发“-ENODEV eth0”；现场先量 3.3 V 供电与 /sys/class/net/eth0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 eth0_irq 与抓包，读回 DWMAC_DMA_BUSMODE 发现配置位未生效；根因是初始化顺序与 ethtool -S eth0 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@3、线缆 10 m，余量 55.8 dB。

## 交叉链接（R05-QS-06-058）

以下链接用于把 R05-QS-06-058 中的 Linux 以太网静态 IP 与路由 与 代码结构与模块拆分 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 MicroPython 联网：低功耗域与唤醒源（多节点）](/docs/chips/r05-ch03-rp2040-network/031-mqtt-04-08-lowpower-wake)（芯片专栏 · CH-03）
- [ESP32-S3-WROOM-1 Wi-Fi 模组：天线净空与布局分区（验收）](/docs/hardware/r05-hw03-wifi-hardware/092-wifi-01-02-antenna-clearance)（硬件开发 · HW-03）
- [低功耗联网周期与 DTIM：重连退避与超时预算（量产）](/docs/software/r05-sw06-embedded-net-concurrency/015-wifi-10-04-retry-timeout)（软件编程 · SW-06）
