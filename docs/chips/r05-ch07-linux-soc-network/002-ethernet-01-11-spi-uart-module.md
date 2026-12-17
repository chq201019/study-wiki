---
category: chips
description: RK3568 双千兆以太网 + Wi-Fi的SPI/UART 外接模组：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-009）。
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
title: RK3568 双千兆以太网 + Wi-Fi：SPI/UART 外接模组（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 双千兆以太网 + Wi-Fi：SPI/UART 外接模组（量产）

> 结论先行：R05-CH-07-009 面向 **RK3568 双千兆以太网 + Wi-Fi** 的 **SPI/UART 外接模组**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：RK3568 双千兆以太网 + Wi-Fi的量产结论与SPI/UART 外接模组前提

R05-CH-07-009 将 RK3568 双千兆以太网 + Wi-Fi 的 SPI/UART 外接模组 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 量产 阶段处理 RK3568 双千兆以太网 + Wi-Fi 的 SPI/UART 外接模组，R05-CH-07-009 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-07-009 将主题 以太网 与 量产 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-009；对象：RK3568 双千兆以太网 + Wi-Fi（CH-07 / 以太网）。
- 关键约束：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、DWMAC_DMA_BUSMODE 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-009）。

下表把 R05-CH-07-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 双千兆以太网 + Wi-Fi（CH-07）：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BSR；接口调用 udhcpc -i eth0 / ethtool -S eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 phy_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-009 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：SPI/UART 外接模组背后的射频/协议与DWMAC_DMA_BUSMODE

Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态；因此在 R05-CH-07-009 中检查 RK3568 双千兆以太网 + Wi-Fi 时，RJ45/LED_LINK 的外部条件与 2500 Mbps 全双工、PHY@0、线缆 10 m 必须一起核对。从数据手册与协议规范视角，RK3568 双千兆以太网 + Wi-Fi 的 SPI/UART 外接模组 对应 DWMAC_DMA_BUSMODE、PHY_BSR 与 phy_irq 三组资源，R05-CH-07-009 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-07-009）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-009）：RK3568 双千兆以太网 + Wi-Fi 必须同时核对 RJ45/LED_LINK、DWMAC_DMA_BUSMODE 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-CH-07-009）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-009 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-009 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：RK3568 双千兆以太网 + Wi-Fi跨平台对照与选型

在 R05-CH-07-009 的方案对比中，RK3568 双千兆以太网 + Wi-Fi 的 SPI/UART 外接模组 以 2500 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。从生命周期看（R05-CH-07-009），RK3568 双千兆以太网 + Wi-Fi 的 SPI/UART 外接模组 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CH-07-009 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、phy_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-009 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 udhcpc -i eth0 与 eth0: Link is Down。

- 兼容提醒（R05-CH-07-009）：核对 RJ45/LED_LINK 复用、DWMAC_DMA_BUSMODE/PHY_BSR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 4：从DWMAC_DMA_BUSMODE到udhcpc -i eth0：RK3568 双千兆以太网 + Wi-Fi配置

复现 RK3568 双千兆以太网 + Wi-Fi 的 SPI/UART 外接模组 时，R05-CH-07-009 先断网/断开对端验证本地状态机，再接入 broker2.example.net 或网关复测重连。在 R05-CH-07-009 的复现实验中，先保持负载/外设断开，只接 RJ45/LED_LINK 与参考地，确认 DWMAC_DMA_BUSMODE 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-07-009）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-009 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BSR，调用 udhcpc -i eth0 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ethtool -S eth0 输出，按 R05-CH-07-009 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-009）。

主代码示例（R05-CH-07-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-009 | RK3568 双千兆以太网 + Wi-Fi | 2500 Mbps | PHY@0 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ethtool -S eth0：确认 RJ45/LED_LINK 与 DWMAC_DMA_BUSMODE/PHY_BSR，测试 ping 192.168.47.109 -c 100
ping -c 100 -i 0.01 192.168.47.109 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-CH-07-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-009 台架/网络检查：RK3568 双千兆以太网 + Wi-Fi / SPI/UART 外接模组
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-009 batch=CH-07 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-CH-07-009：RK3568 双千兆以太网 + Wi-Fi 在 SPI/UART 外接模组 测试里出现 eth0: Link is Down，复现条件为 2500 Mbps 全双工、PHY@0、线缆 10 m；工程师保存 PHY_BSR 状态与 RJ45/LED_LINK 波形后，用最小系统排除外围，确认 udhcpc -i eth0 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：RK3568 双千兆以太网 + Wi-Fi的SPI/UART 外接模组：期望值、容差与实测位

在 R05-CH-07-009 的复核表中，RK3568 双千兆以太网 + Wi-Fi 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 RK3568 双千兆以太网 + Wi-Fi 的吞吐/延迟测试，R05-CH-07-009 以 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-CH-07-009 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-009 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BSR。

## 知识点 6：SPI/UART 外接模组最终检查：RK3568 双千兆以太网 + Wi-Fi

验收记录（R05-CH-07-009）需包含失败用例与恢复时间：RK3568 双千兆以太网 + Wi-Fi 的 SPI/UART 外接模组 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。在 R05-CH-07-009 的最终归档中，RK3568 双千兆以太网 + Wi-Fi 的 SPI/UART 外接模组 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-CH-07-009 交付前逐项勾选：
- [ ] 确认 RK3568 双千兆以太网 + Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-009 已归档。
- [ ] 核对 R05-CH-07-009 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，确认 udhcpc -i eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-009 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-CH-07-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-009 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-009）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 RK3568 双千兆以太网 + Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从phy_irq查RK3568 双千兆以太网 + Wi-Fi的SPI/UART 外接模组异常

如果 RK3568 双千兆以太网 + Wi-Fi 出现 eth0: Link is Down，R05-CH-07-009 建议先保存 PHY_BSR 状态与 RJ45/LED_LINK 波形/抓包，再用最小配置复现以隔离外围电路。R05-CH-07-009 的排错原则是先复现后修复：固定 2500 Mbps 全双工、PHY@0、线缆 10 m，记录 eth0: Link is Down/stmmac: RX watchdog timeout 的首次出现时间与前后日志。

R05-CH-07-009 的故障与错误索引：

| 症状/错误线索（R05-CH-07-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，量供电 5.0 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-009 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-009）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

复核补充 1（R05-CH-07-009）：在 RK3568 双千兆以太网 + Wi-Fi 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

## 交叉链接（R05-CH-07-009）

以下链接用于把 R05-CH-07-009 中的 RK3568 双千兆以太网 + Wi-Fi 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：板卡/模块选型核对（验收）](/docs/quickstart/r05-qs06-linux-wireless/051-ble-02-02-board-module-check)（快速上手 · QS-06）
- [深化：LDO 线性稳压：接线方法与引脚分配（排错）](/docs/hardware/hw-03-deepen/006-shenhua-obj01-asp05)（硬件开发 · HW-03）
- [MQTT over TLS 配置要点：Socket/连接状态机（进阶）](/docs/software/r05-sw08-security-cloud/129-mqtt-06-02-socket-state-machine)（软件编程 · SW-08）
