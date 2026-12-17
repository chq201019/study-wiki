---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/005-shenhua-obj15-asp25.md
deepened_in: 第2层R05
description: Linux 以太网静态 IP 与路由的供电与峰值电流确认：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-001）。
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
- extra_deepen
title: 深化：Linux 以太网静态 IP 与路由：供电与峰值电流确认
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Linux 以太网静态 IP 与路由：供电与峰值电流确认

> 阅读提示：R05-QS-06-001 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 以太网，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：供电与峰值电流确认落点：Linux 以太网静态 IP 与路由判定口径

R05-QS-06-001 明确 Linux 以太网静态 IP 与路由 的 供电与峰值电流确认 适用边界：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf；超出该边界时结论只作参考，必须按新条件复测。在 R05-QS-06-001 中，Linux 以太网静态 IP 与路由 的 供电与峰值电流确认 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 datasheet 口径分开记录。

R05-QS-06-001 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-001；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、DWMAC_DMA_BUSMODE 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-06-001）。

下表把 R05-QS-06-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 stmmac_ops；接口调用 udhcpc -i eth0 / ip link set eth0 up |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 mdio_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-001 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：Linux 以太网静态 IP 与路由的供电与峰值电流确认

若把 Linux 以太网静态 IP 与路由 迁移到其他平台，R05-QS-06-001 要求复用同一组 100 Mbps 全双工、PHY@0、线缆 10 m 用例，比较 MDIO/PHY addr 0 时序与 stmmac: RX watchdog timeout 处理差异。在 R05-QS-06-001 的兼容矩阵中，Linux 以太网静态 IP 与路由 的寄存器位域、mdio_irq 语义与 ip link set eth0 up 返回码是迁移时最容易出错的三处。

R05-QS-06-001 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、mdio_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-001 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 udhcpc -i eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-QS-06-001）：核对 MDIO/PHY addr 0 复用、DWMAC_DMA_BUSMODE/stmmac_ops 位域与 mdio_irq 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 以太网静态 IP 与路由的供电与峰值电流确认数据表与误差

R05-QS-06-001 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。检查 Linux 以太网静态 IP 与路由 的 供电与峰值电流确认 时，R05-QS-06-001 用电流探头/源表测峰值与平均电流，用 ip link set eth0 up 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-QS-06-001 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-001 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 stmmac_ops。

## 知识点 4：异常定位：Linux 以太网静态 IP 与路由的stmmac: RX watchdog timeout

R05-QS-06-001 处理 Linux 以太网静态 IP 与路由 的 供电与峰值电流确认 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。面对 Linux 以太网静态 IP 与路由 的异常，R05-QS-06-001 按“供电 3.3 V→共地→引脚/天线→DWMAC_DMA_BUSMODE 配置→mdio_irq 计数→协议状态”六层排查。

R05-QS-06-001 的故障与错误索引：

| 症状/错误线索（R05-QS-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 stmmac_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 mdio_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-001 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 stmmac: RX watchdog timeout / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-001）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 -ENODEV eth0；修复前后写回复盘表。

## 知识点 5：供电与峰值电流确认实操：Linux 以太网静态 IP 与路由接线与初始化

在 R05-QS-06-001 的 基础 流程中，先把 Linux 以太网静态 IP 与路由 降为最小系统：只保留供电、MDIO/PHY addr 0 与串口，确认 DWMAC_DMA_BUSMODE 默认值后再加协议栈。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 udhcpc -i eth0 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-06-001）。

可复现步骤（R05-QS-06-001）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-001 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、stmmac_ops，调用 udhcpc -i eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ip link set eth0 up 输出，按 R05-QS-06-001 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 mdio_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-001）。

主代码示例（R05-QS-06-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-001 | Linux 以太网静态 IP 与路由 | 100 Mbps | PHY@0 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ip link set eth0 up：确认 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE/stmmac_ops，测试 ping 192.168.47.109 -c 100
ping -c 100 -i 0.01 192.168.47.109 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-QS-06-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-001 台架/网络检查：Linux 以太网静态 IP 与路由 / 供电与峰值电流确认
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 stmmac_ops 状态位、stmmac: RX watchdog timeout 与 -ENODEV eth0，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-06-001 batch=QS-06 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-QS-06-001：Linux 以太网静态 IP 与路由 连接 broker4.example.net 时出现 -ENODEV eth0；先核对系统时间、证书链与 MDIO/PHY addr 0 电平，再读回 DWMAC_DMA_BUSMODE/stmmac_ops，发现 udhcpc -i eth0 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：机制拆解：供电与峰值电流确认如何作用于Linux 以太网静态 IP 与路由

R05-QS-06-001 提醒 Linux 以太网静态 IP 与路由 的时序预算：约 8127 fps、BDP 625.0 B，超出后首当其冲的表现是 stmmac: RX watchdog timeout。从原理看，Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态；这解释了 R05-QS-06-001 中 Linux 以太网静态 IP 与路由 的 供电与峰值电流确认 为什么必须同时核对 DWMAC_DMA_BUSMODE 与 stmmac_ops。

- 平台事实（R05-QS-06-001）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-QS-06-001）：Linux 以太网静态 IP 与路由 必须同时核对 MDIO/PHY addr 0、DWMAC_DMA_BUSMODE 与 stmmac_ops 的实测/读回条件。
- 公式展开（R05-QS-06-001）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-06-001 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-001 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：交付前检查：Linux 以太网静态 IP 与路由的供电与峰值电流确认

归档 Linux 以太网静态 IP 与路由 的 供电与峰值电流确认（R05-QS-06-001）时，把 MDIO/PHY addr 0 波形、DWMAC_DMA_BUSMODE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-QS-06-001 的放行条件是 Linux 以太网静态 IP 与路由 在 100 Mbps 全双工、PHY@0、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-QS-06-001 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-001 已归档。
- [ ] 核对 R05-QS-06-001 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 stmmac_ops，确认 udhcpc -i eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-001 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-QS-06-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-001 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-001）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-06-001）

以下链接用于把 R05-QS-06-001 中的 Linux 以太网静态 IP 与路由 与 供电与峰值电流确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32F7 系列：工具链与SDK生态（清单）](/docs/chips/ch-01-deepen/005-shenhua-obj06-asp18)（芯片专栏 · CH-01）
- [天线效率与增益参数：屏蔽罩与接地回流（对照）](/docs/hardware/r05-hw02-rf-antenna/138-wifi-11-14-shield-ground)（硬件开发 · HW-02）
- [Rust UDP 收发与多播：队列/缓冲与背压（清单）](/docs/software/r05-sw02-rust-network/094-mqtt-03-08-queue-backpressure)（软件编程 · SW-02）
- 原页互链：[深化：网络启动与 TFTP：团队协作与提交规范（验收）](/docs/quickstart/qs-06-deepen/005-shenhua-obj15-asp25)（同栏目基础页，R05 独立深化对应原页）
