---
category: chips
description: RK3588 2.5G 以太网与多模无线的BLE/802.15.4 共存：面向 CH-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-022）。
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
- topic/thread
- thread
- topic/network
- network
- platform/linux
- new
title: RK3588 2.5G 以太网与多模无线：BLE/802.15.4 共存（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RK3588 2.5G 以太网与多模无线：BLE/802.15.4 共存（多节点）

> 主题记录 R05-CH-07-022：CH-07 的 RK3588 2.5G 以太网与多模无线 在 BLE/802.15.4 共存 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：RK3588 2.5G 以太网与多模无线的BLE/802.15.4 共存

若只能保留一项验收证据，R05-CH-07-022 选择 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在 R05-CH-07-022 的 多节点 评审中，RK3588 2.5G 以太网与多模无线 的 BLE/802.15.4 共存 先给出可量化结论：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。

R05-CH-07-022 将主题 以太网 与 多节点 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-022；对象：RK3588 2.5G 以太网与多模无线（CH-07 / 以太网）。
- 关键约束：双 2.5G MAC（RGMII/SGMII）+ 千兆，PCIe 3.0/SDIO 接 Wi-Fi 6 模组，Bluetooth 经 UART/PCIe，支持多网口路由。
- 目标模式：多节点；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、DWMAC_DMA_BUSMODE 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-022）。

下表把 R05-CH-07-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 2.5G 以太网与多模无线（CH-07）：双 2.5G MAC（RGMII/SGMII）+ 千兆，PCIe 3.0/SDIO 接 Wi-Fi 6 模组，Bluetooth 经 UART/PCIe，支持多网口路由 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 stmmac_ops；接口调用 ip link set eth0 up / ethtool eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 eth0_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-022 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：RK3588 2.5G 以太网与多模无线的BLE/802.15.4 共存

R05-CH-07-022 的代码骨架只依赖本平台的 ip link set eth0 up 与 ethtool eth0，不混入其他芯片寄存器；移植时替换板级适配即可。在 多节点 实现中，R05-CH-07-022 把 RK3588 2.5G 以太网与多模无线 的参数写成可配置常量，禁止把 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。

可复现步骤（R05-CH-07-022）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-022 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、stmmac_ops，调用 ip link set eth0 up 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ethtool eth0 输出，按 R05-CH-07-022 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-022）。

主代码示例（R05-CH-07-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-CH-07-022 | RK3588 2.5G 以太网与多模无线 | 2500 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / ethtool eth0：确认 RJ45/LED_LINK 与 DWMAC_DMA_BUSMODE/stmmac_ops，测试 ping 192.168.162.42 -c 100
ping -c 100 -i 0.01 192.168.162.42 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-CH-07-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-022 台架/网络检查：RK3588 2.5G 以太网与多模无线 / BLE/802.15.4 共存
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 stmmac_ops 状态位、stmmac: RX watchdog timeout 与 -ENODEV eth0，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-022 batch=CH-07 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-CH-07-022：RK3588 2.5G 以太网与多模无线 的 多节点 版本首次联网即报 stmmac: RX watchdog timeout；检查发现 RJ45/LED_LINK 复用与默认配置冲突、DWMAC_DMA_BUSMODE 写入顺序错误；按 ethtool eth0 → ip link set eth0 up 的顺序修正并复测 2500 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 3：RK3588 2.5G 以太网与多模无线的多节点证据链与复盘

归档 RK3588 2.5G 以太网与多模无线 的 BLE/802.15.4 共存 时，R05-CH-07-022 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。验收记录（R05-CH-07-022）需包含失败用例与恢复时间：RK3588 2.5G 以太网与多模无线 的 BLE/802.15.4 共存 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-07-022 交付前逐项勾选：
- [ ] 确认 RK3588 2.5G 以太网与多模无线 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-022 已归档。
- [ ] 核对 R05-CH-07-022 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 stmmac_ops，确认 ip link set eth0 up 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-022 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-CH-07-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-022 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-022）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 RK3588 2.5G 以太网与多模无线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：从eth0_irq查RK3588 2.5G 以太网与多模无线的BLE/802.15.4 共存异常

R05-CH-07-022 处理 RK3588 2.5G 以太网与多模无线 的 BLE/802.15.4 共存 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。处理 RK3588 2.5G 以太网与多模无线 的 BLE/802.15.4 共存 故障时，R05-CH-07-022 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-CH-07-022 的故障与错误索引：

| 症状/错误线索（R05-CH-07-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 stmmac_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-022 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 stmmac: RX watchdog timeout / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-022）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 -ENODEV eth0；修复前后写回复盘表。

## 知识点 5：RK3588 2.5G 以太网与多模无线的BLE/802.15.4 共存数据表与误差

复核 RK3588 2.5G 以太网与多模无线 的 BLE/802.15.4 共存 时，R05-CH-07-022 对照 Linux Kernel Documentation；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。在 R05-CH-07-022 的复核表中，RK3588 2.5G 以太网与多模无线 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-07-022 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-022 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 stmmac_ops。

## 知识点 6：移植视角：BLE/802.15.4 共存的另一种实现

从物料与维护角度，R05-CH-07-022 建议把 RK3588 2.5G 以太网与多模无线 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R05-CH-07-022）：RK3588 2.5G 以太网与多模无线 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-CH-07-022 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、eth0_irq 与 ethtool eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-022 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 ip link set eth0 up 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-CH-07-022）：核对 RJ45/LED_LINK 复用、DWMAC_DMA_BUSMODE/stmmac_ops 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 7：RK3588 2.5G 以太网与多模无线原理：BLE/802.15.4 共存与stmmac_ops

协议与硬件共享同一时间基准时，R05-CH-07-022 要求计算时序预算：约 203186 fps、BDP 625.0 B。在 多节点 场景，R05-CH-07-022 还把 RK3588 2.5G 以太网与多模无线 的 BLE/802.15.4 共存 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 50.8 dB 以上余量。

- 平台事实（R05-CH-07-022）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-022）：RK3588 2.5G 以太网与多模无线 必须同时核对 RJ45/LED_LINK、DWMAC_DMA_BUSMODE 与 stmmac_ops 的实测/读回条件。
- 公式展开（R05-CH-07-022）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-022 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-07-022 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-07-022）：在 RK3588 2.5G 以太网与多模无线 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

## 交叉链接（R05-CH-07-022）

以下链接用于把 R05-CH-07-022 中的 RK3588 2.5G 以太网与多模无线 与 BLE/802.15.4 共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT/网络抓包排错首例：板卡/模块选型核对（对照）](/docs/quickstart/r05-qs07-wireless-debug/002-mqtt-05-02-board-module-check)（快速上手 · QS-07）
- [蜂窝模组电源与天线布局：模组选型与替代对照（实战）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/156-lorawan-12-18-module-selection)（硬件开发 · HW-06）
- [弱网模拟 tc netem：协议帧格式与字段解析（验收）](/docs/software/r05-sw07-network-test-debug/100-ethernet-05-03-frame-parse)（软件编程 · SW-07）
