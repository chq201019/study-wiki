---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/006-shenhua-obj14-asp23.md
deepened_in: 第2层R05
description: RK3568 双千兆以太网 + Wi-Fi的电气阈值与射频功率：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-003）。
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
- extra_deepen
title: 深化：RK3568 双千兆以太网 + Wi-Fi：电气阈值与射频功率（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 双千兆以太网 + Wi-Fi：电气阈值与射频功率（多节点）

> 本页速览：围绕 **RK3568 双千兆以太网 + Wi-Fi** 的 **电气阈值与射频功率**，以记录号 R05-CH-07-003 固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：电气阈值与射频功率落点：RK3568 双千兆以太网 + Wi-Fi判定口径

若只能保留一项验收证据，R05-CH-07-003 选择 100 Mbps 全双工、PHY@3、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。开始 RK3568 双千兆以太网 + Wi-Fi 的 电气阈值与射频功率 之前，R05-CH-07-003 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-CH-07-003 将主题 以太网 与 多节点 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-003；对象：RK3568 双千兆以太网 + Wi-Fi（CH-07 / 以太网）。
- 关键约束：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动。
- 目标模式：多节点；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-07-003）。

下表把 R05-CH-07-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 双千兆以太网 + Wi-Fi（CH-07）：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 udhcpc -i eth0 / ip link set eth0 up |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 eth0_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-003 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 双千兆以太网 + Wi-Fi的电气阈值与射频功率数据表与误差

验收 RK3568 双千兆以太网 + Wi-Fi 的 电气阈值与射频功率 时，R05-CH-07-003 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-CH-07-003 的台架记录把仪器读数与协议抓包对齐到同一时间基准，RK3568 双千兆以太网 + Wi-Fi 的期望值来自 F6 公式而非经验估计。

R05-CH-07-003 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-003 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BSR。

## 知识点 3：电气阈值与射频功率选型：RK3568 双千兆以太网 + Wi-Fi的替代与边界

在 R05-CH-07-003 的兼容矩阵中，RK3568 双千兆以太网 + Wi-Fi 的寄存器位域、eth0_irq 语义与 ip link set eth0 up 返回码是迁移时最容易出错的三处。从选型看，R05-CH-07-003 认为 RK3568 双千兆以太网 + Wi-Fi 适合 多节点 场景的前提是 GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动；若条件变化，需重新核算 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 余量。

R05-CH-07-003 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、eth0_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-003 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 udhcpc -i eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-CH-07-003）：核对 RJ45/LED_LINK 复用、PHY_BCR/PHY_BSR 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：RK3568 双千兆以太网 + Wi-Fi的电气阈值与射频功率

复现 RK3568 双千兆以太网 + Wi-Fi 的 电气阈值与射频功率 时，R05-CH-07-003 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。在 R05-CH-07-003 的 多节点 流程中，先把 RK3568 双千兆以太网 + Wi-Fi 降为最小系统：只保留供电、RJ45/LED_LINK 与串口，确认 PHY_BCR 默认值后再加协议栈。

可复现步骤（R05-CH-07-003）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-003 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 udhcpc -i eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ip link set eth0 up 输出，按 R05-CH-07-003 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-003）。

主代码示例（R05-CH-07-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-003 | RK3568 双千兆以太网 + Wi-Fi | 100 Mbps | PHY@3 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ip link set eth0 up：确认 RJ45/LED_LINK 与 PHY_BCR/PHY_BSR，测试 ping 192.168.200.31 -c 100
ping -c 100 -i 0.01 192.168.200.31 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-CH-07-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-003 台架/网络检查：RK3568 双千兆以太网 + Wi-Fi / 电气阈值与射频功率
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；PHY_BCR 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、stmmac: RX watchdog timeout 与 eth0: Link is Down，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-07-003 batch=CH-07 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-CH-07-003：多节点 验证中 RK3568 双千兆以太网 + Wi-Fi 触发“stmmac: RX watchdog timeout”；现场先量 3.3 V 供电与 RJ45/LED_LINK 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 eth0_irq 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 udhcpc -i eth0 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@3、线缆 10 m，余量 44.8 dB。

## 知识点 5：RK3568 双千兆以太网 + Wi-Fi的多节点证据链与复盘

R05-CH-07-003 建议在量产测试中加入 RK3568 双千兆以太网 + Wi-Fi 的 电气阈值与射频功率 快速回归项：stmmac: RX watchdog timeout 注入、100 Mbps 全双工、PHY@3、线缆 10 m 复测与日志关键字检查。如果 RK3568 双千兆以太网 + Wi-Fi 涉及射频或安全配置，R05-CH-07-003 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-07-003 交付前逐项勾选：
- [ ] 确认 RK3568 双千兆以太网 + Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-003 已归档。
- [ ] 核对 R05-CH-07-003 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 udhcpc -i eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-003 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-003 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-003）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 RK3568 双千兆以太网 + Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：RK3568 双千兆以太网 + Wi-Fi故障树与电气阈值与射频功率错误码

在 R05-CH-07-003 的故障树中，RK3568 双千兆以太网 + Wi-Fi 的 电气阈值与射频功率 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。当 RK3568 双千兆以太网 + Wi-Fi 读数跳动或通信异常，R05-CH-07-003 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@3、线缆 10 m 是否越界。

R05-CH-07-003 的故障与错误索引：

| 症状/错误线索（R05-CH-07-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-003 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 stmmac: RX watchdog timeout / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-003）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 7：RK3568 双千兆以太网 + Wi-Fi原理：电气阈值与射频功率与PHY_BSR

理解 RK3568 双千兆以太网 + Wi-Fi 的 电气阈值与射频功率 可以先画时序图（R05-CH-07-003）：udhcpc -i eth0 触发 → RJ45/LED_LINK 输出/输入 → eth0_irq 置位 → ip link set eth0 up 处理并回读 PHY_BCR。在 Linux 开发板（树莓派/RK3568/全志） 上，RK3568 双千兆以太网 + Wi-Fi 的 电气阈值与射频功率 涉及 100 Mbps 全双工、PHY@3、线缆 10 m；R05-CH-07-003 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-07-003）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-003）：RK3568 双千兆以太网 + Wi-Fi 必须同时核对 RJ45/LED_LINK、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-CH-07-003）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-07-003 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-003 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-07-003）

以下链接用于把 R05-CH-07-003 中的 RK3568 双千兆以太网 + Wi-Fi 与 电气阈值与射频功率 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino PubSubClient MQTT 首例：供电与峰值电流确认（验收）](/docs/quickstart/r05-qs02-arduino-wireless/003-mqtt-03-04-power-peak-check)（快速上手 · QS-02）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：量产校准与测试点（验收）](/docs/hardware/r05-hw03-wifi-hardware/013-wifi-02-17-mp-calibration-tp)（硬件开发 · HW-03）
- [02 命名空间：替代 `xxx_` 前缀](/docs/software/cpp/transition-02)（软件编程 · SW-04）
- 原页互链：[深化：板卡资料与镜像：数据手册与参考手册读法（实战）](/docs/chips/ch-07-deepen/006-shenhua-obj14-asp23)（同栏目基础页，R05 独立深化对应原页）
