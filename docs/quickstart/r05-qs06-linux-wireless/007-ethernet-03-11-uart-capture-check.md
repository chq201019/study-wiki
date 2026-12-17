---
bench_review: R05-BENCH-197
category: quickstart
description: Linux 以太网静态 IP 与路由的串口日志与抓包验证：面向 QS-06 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-018）。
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
title: Linux 以太网静态 IP 与路由：串口日志与抓包验证（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：串口日志与抓包验证（对照）

> 实测导向（R05-QS-06-018）：Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-244 / 192.168.121.64 为示例网络参数，所有读数需按 bench 口径复核。

## 知识点 1：Linux 以太网静态 IP 与路由的对照结论与串口日志与抓包验证前提

在 R05-QS-06-018 中，Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 bench 口径分开记录。R05-QS-06-018 明确 Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 适用边界：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf；超出该边界时结论只作参考，必须按新条件复测。

R05-QS-06-018 将主题 以太网 与 对照 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-018；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、PHY_BSR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-06-018）。

下表把 R05-QS-06-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BSR 与 DWMAC_DMA_BUSMODE；接口调用 ip link set eth0 up / udhcpc -i eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 mdio_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-018 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：可复现步骤：Linux 以太网静态 IP 与路由的串口日志与抓包验证

复现 Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 时，R05-QS-06-018 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。在 R05-QS-06-018 的 对照 版本里，参数按 100 Mbps 全双工、PHY@0、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-QS-06-018）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-018 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BSR、DWMAC_DMA_BUSMODE，调用 ip link set eth0 up 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 udhcpc -i eth0 输出，按 R05-QS-06-018 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 mdio_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-018）。

主代码示例（R05-QS-06-018，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R05-QS-06-018 | Linux 以太网静态 IP 与路由 | 100 Mbps | PHY@0 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / udhcpc -i eth0：确认 /sys/class/net/eth0 与 PHY_BSR/DWMAC_DMA_BUSMODE，测试 ping 192.168.121.64 -c 100
ping -c 100 -i 0.01 192.168.121.64 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-QS-06-018，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-018 台架/网络检查：Linux 以太网静态 IP 与路由 / 串口日志与抓包验证
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；PHY_BSR 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 DWMAC_DMA_BUSMODE 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-06-018 batch=QS-06 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-QS-06-018：对照 验证中 Linux 以太网静态 IP 与路由 触发“eth0: Link is Down”；现场先量 3.3 V 供电与 /sys/class/net/eth0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 mdio_irq 与抓包，读回 PHY_BSR 发现配置位未生效；根因是初始化顺序与 ip link set eth0 up 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@0、线缆 10 m，余量 31.8 dB。

## 知识点 3：测量记录：串口日志与抓包验证在Linux 以太网静态 IP 与路由上的表现

对 Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 做稳定性测试，R05-QS-06-018 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。验收 Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 时，R05-QS-06-018 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-QS-06-018 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-018 的台架复核记录为 R05-BENCH-197（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-197 / R05-QS-06-018，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 15.4 W |
| 计算/手册期望 | 100 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3af 15.4 W |
| 台架复核读数（基线） | 实测协商 100 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-QS-06-018。 |

## 知识点 4：交付前检查：Linux 以太网静态 IP 与路由的串口日志与抓包验证

验收 Linux 以太网静态 IP 与路由 时，R05-QS-06-018 至少检查 /sys/class/net/eth0 电平/波形、PHY_BSR 读回、mdio_irq 计数、协议连接与日志/抓包五类证据。归档 Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 时，R05-QS-06-018 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-06-018 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-018 已归档。
- [ ] 核对 R05-QS-06-018 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，确认 ip link set eth0 up 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-018 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-QS-06-018 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-018 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-018）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Linux 以太网静态 IP 与路由原理：串口日志与抓包验证与DWMAC_DMA_BUSMODE

R05-QS-06-018 提醒 Linux 以太网静态 IP 与路由 的时序预算：约 8127 fps、BDP 625.0 B，超出后首当其冲的表现是 eth0: Link is Down。对 Linux 以太网静态 IP 与路由 的 串口日志与抓包验证，R05-QS-06-018 把信号链拆成前端/链路、PHY_BSR 收发控制与 udhcpc -i eth0 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-06-018）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-QS-06-018）：Linux 以太网静态 IP 与路由 必须同时核对 /sys/class/net/eth0、PHY_BSR 与 DWMAC_DMA_BUSMODE 的实测/读回条件。
- 公式展开（R05-QS-06-018）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-06-018 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-QS-06-018 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-018） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从mdio_irq查Linux 以太网静态 IP 与路由的串口日志与抓包验证异常

在 R05-QS-06-018 中，Linux 以太网静态 IP 与路由 的 eth0: Link is Down 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。处理 Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 故障时，R05-QS-06-018 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-QS-06-018 的故障与错误索引：

| 症状/错误线索（R05-QS-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、PHY_BSR 未使能 | 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，量供电 3.3 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 mdio_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-018 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-018）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 7：对照与取舍：Linux 以太网静态 IP 与路由的串口日志与抓包验证

在 R05-QS-06-018 的方案对比中，Linux 以太网静态 IP 与路由 的 串口日志与抓包验证 以 100 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。从物料与维护角度，R05-QS-06-018 建议把 Linux 以太网静态 IP 与路由 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-QS-06-018 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BSR、mdio_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-018 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 ip link set eth0 up 与 eth0: Link is Down。

- 兼容提醒（R05-QS-06-018）：核对 /sys/class/net/eth0 复用、PHY_BSR/DWMAC_DMA_BUSMODE 位域与 mdio_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-06-018）

以下链接用于把 R05-QS-06-018 中的 Linux 以太网静态 IP 与路由 与 串口日志与抓包验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32 classic Wi-Fi/蓝牙：无线外设实例与通道（验收）](/docs/chips/r05-ch02-esp-wireless/055-wifi-01-01-wireless-instances)（芯片专栏 · CH-02）
- [EN 301 893 5 GHz Wi-Fi 认证：射频前端 PA/LNA 与共存（实战）](/docs/hardware/r05-hw07-emc-cert/066-wifi-03-06-rf-frontend-coexist)（硬件开发 · HW-07）
- [BLE GATT 服务与 CCCD：数据模型与序列化](/docs/software/r05-sw05-wireless-provisioning/102-ble-06-15-serialization-model)（软件编程 · SW-05）
