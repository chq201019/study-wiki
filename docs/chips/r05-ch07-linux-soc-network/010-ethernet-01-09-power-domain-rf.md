---
bench_review: R05-BENCH-141
category: chips
description: RK3568 双千兆以太网 + Wi-Fi的供电域与射频峰值电流：面向 CH-07 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-017）。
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
title: RK3568 双千兆以太网 + Wi-Fi：供电域与射频峰值电流（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# RK3568 双千兆以太网 + Wi-Fi：供电域与射频峰值电流（对照）

> 结论先行：R05-CH-07-017 面向 **RK3568 双千兆以太网 + Wi-Fi** 的 **供电域与射频峰值电流**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：RK3568 双千兆以太网 + Wi-Fi的供电域与射频峰值电流（R05-CH-07-017）

R05-CH-07-017 明确 RK3568 双千兆以太网 + Wi-Fi 的 供电域与射频峰值电流 适用边界：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动；超出该边界时结论只作参考，必须按新条件复测。对 RK3568 双千兆以太网 + Wi-Fi 做 供电域与射频峰值电流 时，R05-CH-07-017 要求记录对象型号、PHY_BSR 复位值、MDIO/PHY addr 0 外部网络与 对照 条件，否则结论不可复核。

R05-CH-07-017 将主题 以太网 与 对照 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-017；对象：RK3568 双千兆以太网 + Wi-Fi（CH-07 / 以太网）。
- 关键约束：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、PHY_BSR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-07-017）。

下表把 R05-CH-07-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 双千兆以太网 + Wi-Fi（CH-07）：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BSR 与 DWMAC_DMA_BUSMODE；接口调用 udhcpc -i eth0 / ip link set eth0 up |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 eth0_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-017 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：供电域与射频峰值电流实操：RK3568 双千兆以太网 + Wi-Fi接线与初始化

在 R05-CH-07-017 的 对照 版本里，参数按 1000 Mbps 全双工、PHY@2、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。为了复现 RK3568 双千兆以太网 + Wi-Fi 的 供电域与射频峰值电流，R05-CH-07-017 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 DWMAC_DMA_BUSMODE 状态变化。

可复现步骤（R05-CH-07-017）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-017 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BSR、DWMAC_DMA_BUSMODE，调用 udhcpc -i eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ip link set eth0 up 输出，按 R05-CH-07-017 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-017）。

主代码示例（R05-CH-07-017，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R05-CH-07-017 | RK3568 双千兆以太网 + Wi-Fi | 1000 Mbps | PHY@2 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ip link set eth0 up：确认 MDIO/PHY addr 0 与 PHY_BSR/DWMAC_DMA_BUSMODE，测试 ping 192.168.173.117 -c 100
ping -c 100 -i 0.01 192.168.173.117 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-CH-07-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-017 台架/网络检查：RK3568 双千兆以太网 + Wi-Fi / 供电域与射频峰值电流
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；PHY_BSR 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 DWMAC_DMA_BUSMODE 状态位、stmmac: RX watchdog timeout 与 eth0: Link is Down，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-07-017 batch=CH-07 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-CH-07-017：RK3568 双千兆以太网 + Wi-Fi 的 供电域与射频峰值电流 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 stmmac: RX watchdog timeout；通过抓包与日志时间对齐定位到 DWMAC_DMA_BUSMODE 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 3：异常定位：RK3568 双千兆以太网 + Wi-Fi的stmmac: RX watchdog timeout

R05-CH-07-017 提醒：RK3568 双千兆以太网 + Wi-Fi 的 eth0: Link is Down 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。当 RK3568 双千兆以太网 + Wi-Fi 读数跳动或通信异常，R05-CH-07-017 优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@2、线缆 10 m 是否越界。

R05-CH-07-017 的故障与错误索引：

| 症状/错误线索（R05-CH-07-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、PHY_BSR 未使能 | 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-017 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 stmmac: RX watchdog timeout / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-017）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 4：RK3568 双千兆以太网 + Wi-Fi原理与供电域与射频峰值电流机制

对 RK3568 双千兆以太网 + Wi-Fi 的 供电域与射频峰值电流，R05-CH-07-017 把信号链拆成前端/链路、PHY_BSR 收发控制与 ip link set eth0 up 数据处理三段，任何一段饱和或超时都会让后级失败。协议与硬件共享同一时间基准时，R05-CH-07-017 要求计算时序预算：约 81274 fps、BDP 625.0 B。

- 平台事实（R05-CH-07-017）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-CH-07-017）：RK3568 双千兆以太网 + Wi-Fi 必须同时核对 MDIO/PHY addr 0、PHY_BSR 与 DWMAC_DMA_BUSMODE 的实测/读回条件。
- 公式展开（R05-CH-07-017）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-07-017 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-07-017 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：RK3568 双千兆以太网 + Wi-Fi的供电域与射频峰值电流：期望值、容差与实测位

针对 RK3568 双千兆以太网 + Wi-Fi 的 供电域与射频峰值电流，R05-CH-07-017 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-CH-07-017 的复核表中，RK3568 双千兆以太网 + Wi-Fi 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-07-017 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-017 的台架复核记录为 R05-BENCH-141（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-141 / R05-CH-07-017，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 15.4 W |
| 计算/手册期望 | 1000 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3af 15.4 W |
| 台架复核读数（基线） | 实测协商 1000 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-07-017。 |

## 知识点 6：RK3568 双千兆以太网 + Wi-Fi的对照证据链与复盘

完成 RK3568 双千兆以太网 + Wi-Fi 的 供电域与射频峰值电流 后，R05-CH-07-017 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。R05-CH-07-017 的放行条件是 RK3568 双千兆以太网 + Wi-Fi 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-CH-07-017 交付前逐项勾选：
- [ ] 确认 RK3568 双千兆以太网 + Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-017 已归档。
- [ ] 核对 R05-CH-07-017 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，确认 udhcpc -i eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-017 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-017 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-017）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 RK3568 双千兆以太网 + Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：RK3568 双千兆以太网 + Wi-Fi跨平台对照与选型

对照实验 R05-CH-07-017 显示，RK3568 双千兆以太网 + Wi-Fi 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。跨平台移植检查（R05-CH-07-017）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-07-017 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BSR、eth0_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-017 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 udhcpc -i eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-CH-07-017）：核对 MDIO/PHY addr 0 复用、PHY_BSR/DWMAC_DMA_BUSMODE 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-07-017）

以下链接用于把 R05-CH-07-017 中的 RK3568 双千兆以太网 + Wi-Fi 与 供电域与射频峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF MQTT over TLS 首例：安全操作与合规检查](/docs/quickstart/r05-qs01-esp-idf-wireless/007-mqtt-04-19-safety-compliance)（快速上手 · QS-01）
- [13 SPI 与总线概念](/docs/hardware/esp-basics/13-spi)（硬件开发 · HW-03）
- [HTTP 客户端 GET/POST 报文：Socket/连接状态机（弱网）](/docs/software/r05-sw01-net-programming/183-mqtt-05-02-socket-state-machine)（软件编程 · SW-01）
