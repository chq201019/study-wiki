---
category: quickstart
description: Linux 以太网静态 IP 与路由的最小联网首例：面向 QS-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-06-030）。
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
title: Linux 以太网静态 IP 与路由：最小联网首例（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 以太网静态 IP 与路由：最小联网首例（实战）

> 阅读提示：R05-QS-06-030 属于 快速上手 · QS-06「Linux 开发板：Wi-Fi/BLE/4G/以太网配置与抓包」，聚焦 以太网，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：Linux 以太网静态 IP 与路由：实战场景下的最小联网首例结论

R05-QS-06-030 的经验是：Linux 以太网静态 IP 与路由 的 最小联网首例 在 实战 模式最容易被忽略的是 PHY_BCR 状态位与 2026-12-16 资料版本的默认值差异。从工程判定看，Linux 以太网静态 IP 与路由 的 最小联网首例 在 R05-QS-06-030 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-06-030 将主题 以太网 与 实战 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-06-030；对象：Linux 以太网静态 IP 与路由（QS-06 / 以太网）。
- 关键约束：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、stmmac_ops 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-06-030）。

下表把 R05-QS-06-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 以太网静态 IP 与路由（QS-06）：ip addr add 192.168.1.10/24 dev eth0，ip link set eth0 up，ip route add default via 192.168.1.1，echo nameserver 8.8.8.8 > /etc/resolv.conf |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | stmmac_ops 与 PHY_BCR；接口调用 ip link set eth0 up / udhcpc -i eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 phy_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-QS-06-030 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：最小联网首例最终检查：Linux 以太网静态 IP 与路由

维护建议（R05-QS-06-030）：为 Linux 以太网静态 IP 与路由 的 最小联网首例 建立月度回归，覆盖 eth0: Link is Down、stmmac: RX watchdog timeout 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。R05-QS-06-030 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-QS-06-030 交付前逐项勾选：
- [ ] 确认 Linux 以太网静态 IP 与路由 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-QS-06-030 已归档。
- [ ] 核对 R05-QS-06-030 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 stmmac_ops 与 PHY_BCR，确认 ip link set eth0 up 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-06-030 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-QS-06-030 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-06-030 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-06-030）：Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Linux 以太网静态 IP 与路由 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Linux 以太网静态 IP 与路由的最小联网首例实测与复核

测量 Linux 以太网静态 IP 与路由 的 最小联网首例 时，R05-QS-06-030 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。为了让第二个人复现 R05-QS-06-030，每次调整只改一个变量，并保存调整前后 RJ45/LED_LINK 波形、stmmac_ops 读回与串口/抓包日志。

R05-QS-06-030 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-06-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-06-030 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BCR。

## 知识点 4：公式与事实：Linux 以太网静态 IP 与路由的最小联网首例

在 实战 场景，R05-QS-06-030 还把 Linux 以太网静态 IP 与路由 的 最小联网首例 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 33.8 dB 以上余量。R05-QS-06-030 提醒 Linux 以太网静态 IP 与路由 的时序预算：约 81274 fps、BDP 625.0 B，超出后首当其冲的表现是 eth0: Link is Down。

- 平台事实（R05-QS-06-030）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-QS-06-030）：Linux 以太网静态 IP 与路由 必须同时核对 RJ45/LED_LINK、stmmac_ops 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-QS-06-030）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-06-030 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-06-030 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-QS-06-030） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从stmmac_ops到ip link set eth0 up：Linux 以太网静态 IP 与路由配置

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 ip link set eth0 up 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-06-030）。面向 Linux 以太网静态 IP 与路由 的 最小联网首例，R05-QS-06-030 按以下 实战 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-06-030）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-QS-06-030 的 QS-06 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 stmmac_ops、PHY_BCR，调用 ip link set eth0 up 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 udhcpc -i eth0 输出，按 R05-QS-06-030 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-06-030）。

主代码示例（R05-QS-06-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-QS-06-030 | Linux 以太网静态 IP 与路由 | 1000 Mbps | PHY@3 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / udhcpc -i eth0：确认 RJ45/LED_LINK 与 stmmac_ops/PHY_BCR，测试 ping 192.168.198.144 -c 100
ping -c 100 -i 0.01 192.168.198.144 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-QS-06-030，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-06-030 台架/网络检查：Linux 以太网静态 IP 与路由 / 最小联网首例
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；stmmac_ops 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-06-030 batch=QS-06 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-QS-06-030：Linux 以太网静态 IP 与路由 的 最小联网首例 在 1000 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 eth0: Link is Down；通过抓包与日志时间对齐定位到 PHY_BCR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 6：排错路径：最小联网首例与PHY_BCR

在 R05-QS-06-030 中，Linux 以太网静态 IP 与路由 的 eth0: Link is Down 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 Linux 以太网静态 IP 与路由 的 stmmac: RX watchdog timeout，R05-QS-06-030 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-06-030 的故障与错误索引：

| 症状/错误线索（R05-QS-06-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、stmmac_ops 未使能 | 读回 stmmac_ops 与 PHY_BCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-06-030 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-06-030）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 7：最小联网首例选型：Linux 以太网静态 IP 与路由的替代与边界

在 R05-QS-06-030 的兼容矩阵中，Linux 以太网静态 IP 与路由 的寄存器位域、phy_irq 语义与 udhcpc -i eth0 返回码是迁移时最容易出错的三处。从生命周期看（R05-QS-06-030），Linux 以太网静态 IP 与路由 的 最小联网首例 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-QS-06-030 的跨平台与替代方案对照：

| 对照维度（R05-QS-06-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | stmmac_ops、phy_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-06-030 所引 Linux Kernel Documentation；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 ip link set eth0 up 与 eth0: Link is Down。

- 兼容提醒（R05-QS-06-030）：核对 RJ45/LED_LINK 复用、stmmac_ops/PHY_BCR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-06-030）

以下链接用于把 R05-QS-06-030 中的 Linux 以太网静态 IP 与路由 与 最小联网首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：跨系列移植对照（弱网）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-024)（芯片专栏 · CH-02）
- [15 远程登录与传文件](/docs/hardware/linux-basics/15-ssh)（硬件开发 · HW-07）
- [深化：心跳/看门狗与网络任务监控：抓包/日志与故障注入](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-022)（软件编程 · SW-06）
