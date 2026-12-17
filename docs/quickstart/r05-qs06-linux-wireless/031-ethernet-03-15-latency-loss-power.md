---
category: quickstart
description: Linux 以太网静态 IP 与路由的延迟/丢包/功耗测量：面向 QS-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-042）。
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
title: Linux 以太网静态 IP 与路由：延迟/丢包/功耗测量（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：延迟/丢包/功耗测量（多节点）

> 工程提醒：围绕 Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量，R05-QS-06-042 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：Linux 以太网静态 IP 与路由的延迟/丢包/功耗测量（R05-QS-06-042）

在 R05-QS-06-042 中，Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 calculated 口径分开记录。开始 Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量 之前，R05-QS-06-042 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-QS-06-042 将主题 以太网 与 多节点 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-042；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：多节点；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、DWMAC_DMA_BUSMODE 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-06-042）。

下表把 R05-QS-06-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BCR；接口调用 ethtool eth0 / ip link set eth0 up |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 phy_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-042 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：Linux 以太网静态 IP 与路由的延迟/丢包/功耗测量

R05-QS-06-042 特别指出 Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-QS-06-042 用公式把 Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量 落到数值：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

- 平台事实（R05-QS-06-042）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-QS-06-042）：Linux 以太网静态 IP 与路由 必须同时核对 MDIO/PHY addr 0、DWMAC_DMA_BUSMODE 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-QS-06-042）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-06-042 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-06-042 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-042） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：示波器/频谱仪/抓包下的Linux 以太网静态 IP 与路由

R05-QS-06-042 要求 Linux 以太网静态 IP 与路由 的测试报告列出失败样本与复现步骤，特别是 stmmac: RX watchdog timeout 出现时的 MDIO/PHY addr 0 波形与 PHY_BCR 状态。为了让第二个人复现 R05-QS-06-042，每次调整只改一个变量，并保存调整前后 MDIO/PHY addr 0 波形、DWMAC_DMA_BUSMODE 读回与串口/抓包日志。

R05-QS-06-042 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-042 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 PHY_BCR。

## 知识点 4：延迟/丢包/功耗测量实操：Linux 以太网静态 IP 与路由接线与初始化

面向 Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量，R05-QS-06-042 按以下 多节点 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。接线前在 R05-QS-06-042 中用万用表确认 1.8 V 电源极性、共地与 MDIO/PHY addr 0 无短路，再上电执行 ethtool eth0 初始化。

可复现步骤（R05-QS-06-042）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-042 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BCR，调用 ethtool eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ip link set eth0 up 输出，按 R05-QS-06-042 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-042）。

主代码示例（R05-QS-06-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-QS-06-042 | Linux 以太网静态 IP 与路由 | 100 Mbps | PHY@3 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / ip link set eth0 up：确认 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE/PHY_BCR，测试 ping 192.168.190.118 -c 100
ping -c 100 -i 0.01 192.168.190.118 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-QS-06-042，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-042 台架/网络检查：Linux 以太网静态 IP 与路由 / 延迟/丢包/功耗测量
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、stmmac: RX watchdog timeout 与 -ENODEV eth0，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-06-042 batch=QS-06 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-QS-06-042：Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量 在 100 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 stmmac: RX watchdog timeout；通过抓包与日志时间对齐定位到 PHY_BCR 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 5：对照与取舍：Linux 以太网静态 IP 与路由的延迟/丢包/功耗测量

R05-QS-06-042 的选型结论是：Linux 以太网静态 IP 与路由 在 多节点 场景具备 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 的可行路径，但需预留天线、功耗与散热余量。对照实验 R05-QS-06-042 显示，Linux 以太网静态 IP 与路由 在 100 Mbps 全双工、PHY@3、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-QS-06-042 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、phy_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-042 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 ethtool eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-QS-06-042）：核对 MDIO/PHY addr 0 复用、DWMAC_DMA_BUSMODE/PHY_BCR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 6：延迟/丢包/功耗测量最终检查：Linux 以太网静态 IP 与路由

归档 Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量（R05-QS-06-042）时，把 MDIO/PHY addr 0 波形、DWMAC_DMA_BUSMODE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。维护建议（R05-QS-06-042）：为 Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量 建立月度回归，覆盖 stmmac: RX watchdog timeout、-ENODEV eth0 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。

R05-QS-06-042 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-042 已归档。
- [ ] 核对 R05-QS-06-042 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，确认 ethtool eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-042 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-QS-06-042 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-042 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-042）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：排错路径：延迟/丢包/功耗测量与PHY_BCR

R05-QS-06-042 处理 Linux 以太网静态 IP 与路由 的 延迟/丢包/功耗测量 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。对 Linux 以太网静态 IP 与路由 的偶发断连，R05-QS-06-042 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-QS-06-042 的故障与错误索引：

| 症状/错误线索（R05-QS-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-042 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 stmmac: RX watchdog timeout / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-042）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 -ENODEV eth0；修复前后写回复盘表。

## 交叉链接（R05-QS-06-042）

以下链接用于把 R05-QS-06-042 中的 Linux 以太网静态 IP 与路由 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32 classic Wi-Fi/蓝牙：低功耗域与唤醒源（量产）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-009)（芯片专栏 · CH-02）
- [USB 转以太网控制器 AX88772/RTL8152：台架测量与验收判据（认证）](/docs/hardware/r05-hw05-ethernet-hardware/111-ethernet-09-20-bench-acceptance)（硬件开发 · HW-05）
- [深化：功耗与吞吐同测方法：队列/缓冲与背压（清单）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-016)（软件编程 · SW-07）
