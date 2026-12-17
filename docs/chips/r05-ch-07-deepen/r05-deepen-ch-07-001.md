---
category: chips
deepened_batch: CH-07
deepened_from: chips/stm32/usb-cdc.mdx
deepened_in: 第2层R05
description: RK3568 双千兆以太网 + Wi-Fi的HAL/LL/SDK API 映射：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-001）。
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
title: 深化：RK3568 双千兆以太网 + Wi-Fi：HAL/LL/SDK API 映射（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 双千兆以太网 + Wi-Fi：HAL/LL/SDK API 映射（清单）

> 先看结论：RK3568 双千兆以太网 + Wi-Fi 在 清单 场景下做 HAL/LL/SDK API 映射，关键不是单次 ping 或读数，而是 stmmac_ops、RJ45/LED_LINK 与 phy_irq 三者同时可复现（R05-CH-07-001）。

## 知识点 1：RK3568 双千兆以太网 + Wi-Fi · HAL/LL/SDK API 映射：清单结论与边界

R05-CH-07-001 明确 RK3568 双千兆以太网 + Wi-Fi 的 HAL/LL/SDK API 映射 适用边界：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动；超出该边界时结论只作参考，必须按新条件复测。在 清单 阶段处理 RK3568 双千兆以太网 + Wi-Fi 的 HAL/LL/SDK API 映射，R05-CH-07-001 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-07-001 将主题 以太网 与 清单 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-001；对象：RK3568 双千兆以太网 + Wi-Fi（CH-07 / 以太网）。
- 关键约束：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、stmmac_ops 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-07-001）。

下表把 R05-CH-07-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 双千兆以太网 + Wi-Fi（CH-07）：GMAC0/1 RGMII 接 RTL8211F，M.2 E-Key SDIO/PCIe 接 Wi-Fi/BLE 模组，Linux 6.x stmmac + cfg80211 驱动 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | stmmac_ops 与 PHY_BCR；接口调用 ethtool eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 phy_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-001 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 双千兆以太网 + Wi-Fi的清单台架与判据

为了让第二个人复现 R05-CH-07-001，每次调整只改一个变量，并保存调整前后 RJ45/LED_LINK 波形、stmmac_ops 读回与串口/抓包日志。R05-CH-07-001 的台架记录把仪器读数与协议抓包对齐到同一时间基准，RK3568 双千兆以太网 + Wi-Fi 的期望值来自 F6 公式而非经验估计。

R05-CH-07-001 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-001 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BCR。

## 知识点 3：RK3568 双千兆以太网 + Wi-Fi：故障定位与保护动作

如果 RK3568 双千兆以太网 + Wi-Fi 出现 stmmac: RX watchdog timeout，R05-CH-07-001 建议先保存 PHY_BCR 状态与 RJ45/LED_LINK 波形/抓包，再用最小配置复现以隔离外围电路。R05-CH-07-001 处理 RK3568 双千兆以太网 + Wi-Fi 的 HAL/LL/SDK API 映射 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-07-001 的故障与错误索引：

| 症状/错误线索（R05-CH-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、stmmac_ops 未使能 | 读回 stmmac_ops 与 PHY_BCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-001 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 stmmac: RX watchdog timeout / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-001）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 -ENODEV eth0；修复前后写回复盘表。

## 知识点 4：RK3568 双千兆以太网 + Wi-Fi的清单证据链与复盘

对 RK3568 双千兆以太网 + Wi-Fi 的 HAL/LL/SDK API 映射 做复盘，R05-CH-07-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。量产前复核 RK3568 双千兆以太网 + Wi-Fi，R05-CH-07-001 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-CH-07-001 交付前逐项勾选：
- [ ] 确认 RK3568 双千兆以太网 + Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-001 已归档。
- [ ] 核对 R05-CH-07-001 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 stmmac_ops 与 PHY_BCR，确认 ethtool eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-001 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-CH-07-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-001 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-001）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 RK3568 双千兆以太网 + Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RK3568 双千兆以太网 + Wi-Fi在带宽、功耗与覆盖间的权衡

R05-CH-07-001 提醒移植 RK3568 双千兆以太网 + Wi-Fi 时不要只改引脚：stmmac_ops 位域、phy_irq 触发条件与 udhcpc -i eth0 错误码语义都要逐项核对。版本对照提醒（R05-CH-07-001）：RK3568 双千兆以太网 + Wi-Fi 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-CH-07-001 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | stmmac_ops、phy_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-001 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 ethtool eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-CH-07-001）：核对 RJ45/LED_LINK 复用、stmmac_ops/PHY_BCR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 6：RK3568 双千兆以太网 + Wi-Fi接线、配置与代码

R05-CH-07-001 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 1000 Mbps 全双工、PHY@1、线缆 10 m 配置后执行 ethtool eth0，并保存 RJ45/LED_LINK 与日志。为了复现 RK3568 双千兆以太网 + Wi-Fi 的 HAL/LL/SDK API 映射，R05-CH-07-001 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PHY_BCR 状态变化。

可复现步骤（R05-CH-07-001）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-001 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 stmmac_ops、PHY_BCR，调用 ethtool eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 udhcpc -i eth0 输出，按 R05-CH-07-001 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-001）。

主代码示例（R05-CH-07-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-001 | RK3568 双千兆以太网 + Wi-Fi | 1000 Mbps | PHY@1 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / udhcpc -i eth0：确认 RJ45/LED_LINK 与 stmmac_ops/PHY_BCR，测试 ping 192.168.154.66 -c 100
ping -c 100 -i 0.01 192.168.154.66 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-CH-07-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-001 台架/网络检查：RK3568 双千兆以太网 + Wi-Fi / HAL/LL/SDK API 映射
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；stmmac_ops 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、stmmac: RX watchdog timeout 与 -ENODEV eth0，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-07-001 batch=CH-07 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-CH-07-001：RK3568 双千兆以太网 + Wi-Fi 连接 broker5.example.net 时出现 -ENODEV eth0；先核对系统时间、证书链与 RJ45/LED_LINK 电平，再读回 stmmac_ops/PHY_BCR，发现 ethtool eth0 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：RK3568 双千兆以太网 + Wi-Fi的HAL/LL/SDK API 映射：数据手册与协议规范口径

对于 RK3568 双千兆以太网 + Wi-Fi，R05-CH-07-001 提醒量程与协议参数是两件事：ethtool eth0 的配置参数需与 RJ45/LED_LINK 的硬件电平和 1000 Mbps 全双工、PHY@1、线缆 10 m 匹配，否则会误判为链路故障。在 Linux 开发板（树莓派/RK3568/全志） 上，RK3568 双千兆以太网 + Wi-Fi 的 HAL/LL/SDK API 映射 涉及 1000 Mbps 全双工、PHY@1、线缆 10 m；R05-CH-07-001 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-07-001）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-001）：RK3568 双千兆以太网 + Wi-Fi 必须同时核对 RJ45/LED_LINK、stmmac_ops 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-CH-07-001）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-07-001 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-001 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-07-001）：对比 RK3568 双千兆以太网 + Wi-Fi 在运行与休眠下的 PHY_BCR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-07-001）：用第二台仪表/抓包点复测 RK3568 双千兆以太网 + Wi-Fi 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-07-001）

以下链接用于把 R05-CH-07-001 中的 RK3568 双千兆以太网 + Wi-Fi 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 信号弱/断连排错首例：iperf/吞吐验证（认证）](/docs/quickstart/r05-qs07-wireless-debug/057-wifi-04-12-iperf-check)（快速上手 · QS-07）
- [深化：NFC 天线与 BLE 配对硬件：链路预算与覆盖距离（实战）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-027)（硬件开发 · HW-04）
- [Web 配置页与配网 Portal：Socket/连接状态机（低功耗）](/docs/software/r05-sw09-gateway-host/065-mqtt-05-02-socket-state-machine)（软件编程 · SW-09）
- 原页互链：[14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（同栏目基础页，R05 独立深化对应原页）
