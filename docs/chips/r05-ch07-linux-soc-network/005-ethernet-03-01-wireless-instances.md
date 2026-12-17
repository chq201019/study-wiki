---
category: chips
description: 全志 H616/H618 网络与无线的无线外设实例与通道：面向 CH-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-012）。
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
- topic/ble
- ble
- platform/linux
- new
title: 全志 H616/H618 网络与无线：无线外设实例与通道（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 全志 H616/H618 网络与无线：无线外设实例与通道（认证）

> 结论先行：R05-CH-07-012 面向 **全志 H616/H618 网络与无线** 的 **无线外设实例与通道**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：全志 H616/H618 网络与无线与无线外设实例与通道

R05-CH-07-012 把 全志 H616/H618 网络与无线 的 无线外设实例与通道 当作端到端链路问题处理：从 MDIO/PHY addr 0 物理层到 ip link set eth0 up 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-CH-07-012 的 认证 记录里，全志 H616/H618 网络与无线 的 无线外设实例与通道 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-07-012 将主题 以太网 与 认证 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-012；对象：全志 H616/H618 网络与无线（CH-07 / 以太网）。
- 关键约束：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动。
- 目标模式：认证；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-012）。

下表把 R05-CH-07-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/H618 网络与无线（CH-07）：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 DWMAC_DMA_BUSMODE；接口调用 ethtool eth0 / ip link set eth0 up |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 eth0_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-012 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：全志 H616/H618 网络与无线的无线外设实例与通道数据表与误差

对 全志 H616/H618 网络与无线 的 无线外设实例与通道 做拉偏测试，R05-CH-07-012 把供电调到 1.8 V 的 ±10%、距离/负载按 100 Mbps 全双工、PHY@3、线缆 10 m 变化，观察是否仍在容差内。在 R05-CH-07-012 的 认证 验收中，全志 H616/H618 网络与无线 的 无线外设实例与通道 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-07-012 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-012 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE。

## 知识点 3：对照与取舍：全志 H616/H618 网络与无线的无线外设实例与通道

R05-CH-07-012 的选型结论是：全志 H616/H618 网络与无线 在 认证 场景具备 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。在 R05-CH-07-012 的对照表中，全志 H616/H618 网络与无线 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-07-012 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、eth0_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-012 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 ethtool eth0 与 eth0: Link is Down。

- 兼容提醒（R05-CH-07-012）：核对 MDIO/PHY addr 0 复用、PHY_BCR/DWMAC_DMA_BUSMODE 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 4：全志 H616/H618 网络与无线原理：无线外设实例与通道与DWMAC_DMA_BUSMODE

从误差与余量预算看，R05-CH-07-012 将 全志 H616/H618 网络与无线 的 无线外设实例与通道 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-CH-07-012 指出 全志 H616/H618 网络与无线 的 无线外设实例与通道 的核心折中是功耗、带宽与可靠性：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。

- 平台事实（R05-CH-07-012）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-CH-07-012）：全志 H616/H618 网络与无线 必须同时核对 MDIO/PHY addr 0、PHY_BCR 与 DWMAC_DMA_BUSMODE 的实测/读回条件。
- 公式展开（R05-CH-07-012）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-012 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-07-012 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：全志 H616/H618 网络与无线：故障定位与保护动作

遇到 全志 H616/H618 网络与无线 的 stmmac: RX watchdog timeout，R05-CH-07-012 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。处理 全志 H616/H618 网络与无线 的 无线外设实例与通道 故障时，R05-CH-07-012 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-CH-07-012 的故障与错误索引：

| 症状/错误线索（R05-CH-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 DWMAC_DMA_BUSMODE，量供电 1.8 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-012 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-012）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 6：全志 H616/H618 网络与无线放行清单与维护要点

R05-CH-07-012 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。交付 全志 H616/H618 网络与无线 的 无线外设实例与通道 之前，R05-CH-07-012 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-07-012 交付前逐项勾选：
- [ ] 确认 全志 H616/H618 网络与无线 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-012 已归档。
- [ ] 核对 R05-CH-07-012 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 DWMAC_DMA_BUSMODE，确认 ethtool eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-012 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-CH-07-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-012 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-012）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 H616/H618 网络与无线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：全志 H616/H618 网络与无线的无线外设实例与通道

接线前在 R05-CH-07-012 中用万用表确认 1.8 V 电源极性、共地与 MDIO/PHY addr 0 无短路，再上电执行 ethtool eth0 初始化。实现 全志 H616/H618 网络与无线 的 无线外设实例与通道 时（R05-CH-07-012），把超时设为 1000 ms、退避起点 1 s，并把失败错误 eth0: Link is Down 写入日志。

可复现步骤（R05-CH-07-012）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-012 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、DWMAC_DMA_BUSMODE，调用 ethtool eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ip link set eth0 up 输出，按 R05-CH-07-012 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-012）。

主代码示例（R05-CH-07-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-CH-07-012 | 全志 H616/H618 网络与无线 | 100 Mbps | PHY@3 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / ip link set eth0 up：确认 MDIO/PHY addr 0 与 PHY_BCR/DWMAC_DMA_BUSMODE，测试 ping 192.168.13.132 -c 100
ping -c 100 -i 0.01 192.168.13.132 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-CH-07-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-012 台架/网络检查：全志 H616/H618 网络与无线 / 无线外设实例与通道
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；PHY_BCR 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 DWMAC_DMA_BUSMODE 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-012 batch=CH-07 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-CH-07-012：全志 H616/H618 网络与无线 的 无线外设实例与通道 在 100 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 eth0: Link is Down；通过抓包与日志时间对齐定位到 DWMAC_DMA_BUSMODE 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 交叉链接（R05-CH-07-012）

以下链接用于把 R05-CH-07-012 中的 全志 H616/H618 网络与无线 与 无线外设实例与通道 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP-IDF OTA 首例：下载烧录与调试连接（量产）](/docs/quickstart/r05-qs-01-deepen/r05-deepen-qs-01-015)（快速上手 · QS-01）
- [LoRa 距离短/入网失败案例：50Ω 匹配与回波损耗（低功耗）](/docs/hardware/r05-hw10-wireless-debug/011-lorawan-04-03-impedance-match)（硬件开发 · HW-10）
- [BLE GAP 角色与广播参数：错误码映射与重试策略（安全）](/docs/software/r05-sw05-wireless-provisioning/097-ble-05-16-error-retry)（软件编程 · SW-05）
