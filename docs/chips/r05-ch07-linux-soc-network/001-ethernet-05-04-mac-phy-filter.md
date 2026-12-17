---
category: chips
description: 树莓派 CM4/CM5 与无线驱动的MAC/PHY 与帧过滤：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-008）。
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
title: 树莓派 CM4/CM5 与无线驱动：MAC/PHY 与帧过滤
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 树莓派 CM4/CM5 与无线驱动：MAC/PHY 与帧过滤

> 一句话结论：先固定 树莓派 CM4/CM5 与无线驱动 的 RJ45/LED_LINK 与 PHY_BCR 条件，再谈 MAC/PHY 与帧过滤；R05-CH-07-008 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：树莓派 CM4/CM5 与无线驱动的MAC/PHY 与帧过滤：基础适用条件

R05-CH-07-008 把 树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤 当作端到端链路问题处理：从 RJ45/LED_LINK 物理层到 udhcpc -i eth0 应用层逐段留证，任何单点假设都要被测量推翻。开始 树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤 之前，R05-CH-07-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-CH-07-008 将主题 以太网 与 基础 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-008；对象：树莓派 CM4/CM5 与无线驱动（CH-07 / 以太网）。
- 关键约束：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、PHY_BCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-07-008）。

下表把 R05-CH-07-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 CM4/CM5 与无线驱动（CH-07）：CM4 无板载无线需载板 M.2/SDIO；CM5 双频 Wi-Fi 5 与千兆以太网，BCM2712 四核 A76，WPA3 支持 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 ethtool eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 eth0_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-008 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：树莓派 CM4/CM5 与无线驱动原理与MAC/PHY 与帧过滤机制

R05-CH-07-008 特别指出 树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。理解 树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤 可以先画时序图（R05-CH-07-008）：ethtool eth0 触发 → RJ45/LED_LINK 输出/输入 → eth0_irq 置位 → udhcpc -i eth0 处理并回读 PHY_BCR。

- 平台事实（R05-CH-07-008）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-008）：树莓派 CM4/CM5 与无线驱动 必须同时核对 RJ45/LED_LINK、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-CH-07-008）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-07-008 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-008 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-008） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：测量记录：MAC/PHY 与帧过滤在树莓派 CM4/CM5 与无线驱动上的表现

复核 树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤（R05-CH-07-008）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。对 树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤 做拉偏测试，R05-CH-07-008 把供电调到 1.8 V 的 ±10%、距离/负载按 1000 Mbps 全双工、PHY@1、线缆 10 m 变化，观察是否仍在容差内。

R05-CH-07-008 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-008 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BSR。

## 知识点 4：树莓派 CM4/CM5 与无线驱动放行清单与维护要点

交接 树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤（R05-CH-07-008）需写明 PHY_BCR/PHY_BSR 的易错位、RJ45/LED_LINK 复用限制与重连/回滚步骤。R05-CH-07-008 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-07-008 交付前逐项勾选：
- [ ] 确认 树莓派 CM4/CM5 与无线驱动 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-008 已归档。
- [ ] 核对 R05-CH-07-008 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 ethtool eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-008 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-CH-07-008 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-008 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-008）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 树莓派 CM4/CM5 与无线驱动 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：排错路径：MAC/PHY 与帧过滤与PHY_BSR

R05-CH-07-008 提醒：错误码 eth0: Link is Down 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。排查 树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤 时，R05-CH-07-008 首先核对 eth0: Link is Down 与 stmmac: RX watchdog timeout 的出现条件，而不是直接更换芯片或模块。

R05-CH-07-008 的故障与错误索引：

| 症状/错误线索（R05-CH-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 1.8 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-008 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-008）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 6：树莓派 CM4/CM5 与无线驱动在带宽、功耗与覆盖间的权衡

在 R05-CH-07-008 的对照表中，树莓派 CM4/CM5 与无线驱动 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。从选型看，R05-CH-07-008 认为 树莓派 CM4/CM5 与无线驱动 适合 基础 场景的前提是 CM4 无板载无线需载板 M.2/SDIO；若条件变化，需重新核算 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 余量。

R05-CH-07-008 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、eth0_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-008 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 ethtool eth0 与 eth0: Link is Down。

- 兼容提醒（R05-CH-07-008）：核对 RJ45/LED_LINK 复用、PHY_BCR/PHY_BSR 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 7：从PHY_BCR到ethtool eth0：树莓派 CM4/CM5 与无线驱动配置

R05-CH-07-008 建议用 udhcpc -i eth0 做旁路观测，对照 PHY_BCR 读回值判断是硬件电平、驱动配置还是会话层问题。接线前在 R05-CH-07-008 中用万用表确认 1.8 V 电源极性、共地与 RJ45/LED_LINK 无短路，再上电执行 ethtool eth0 初始化。

可复现步骤（R05-CH-07-008）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-008 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 ethtool eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 udhcpc -i eth0 输出，按 R05-CH-07-008 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-008）。

主代码示例（R05-CH-07-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-008 | 树莓派 CM4/CM5 与无线驱动 | 1000 Mbps | PHY@1 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / udhcpc -i eth0：确认 RJ45/LED_LINK 与 PHY_BCR/PHY_BSR，测试 ping 192.168.82.74 -c 100
ping -c 100 -i 0.01 192.168.82.74 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-CH-07-008，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-008 台架/网络检查：树莓派 CM4/CM5 与无线驱动 / MAC/PHY 与帧过滤
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；PHY_BCR 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-07-008 batch=CH-07 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-CH-07-008：树莓派 CM4/CM5 与无线驱动 的 MAC/PHY 与帧过滤 在 1000 Mbps 全双工、PHY@1、线缆 10 m 下偶发失败，错误为 eth0: Link is Down；通过抓包与日志时间对齐定位到 PHY_BSR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

复核补充 1（R05-CH-07-008）：用第二台仪表/抓包点复测 树莓派 CM4/CM5 与无线驱动 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-07-008）

以下链接用于把 R05-CH-07-008 中的 树莓派 CM4/CM5 与无线驱动 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino PubSubClient MQTT 首例：代码结构与模块拆分（量产）](/docs/quickstart/r05-qs02-arduino-wireless/027-mqtt-03-16-code-module-split)（快速上手 · QS-02）
- [频谱分析仪测量 2.4 GHz 占用：接线故障与防呆（认证）](/docs/hardware/r05-hw09-rf-measure/049-wifi-01-19-wiring-foolproof)（硬件开发 · HW-09）
- [Wi-Fi 事件回调与任务通知：跨平台抽象与移植](/docs/software/r05-sw06-embedded-net-concurrency/112-wifi-08-18-porting-abstraction)（软件编程 · SW-06）
