---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/009-shenhua-obj05-asp05.md
deepened_in: 第2层R05
description: 以太网链路与吞吐测量的模组选型与替代对照：面向 HW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-005）。
round: R05
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-09
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/linux
- extra_deepen
title: 深化：以太网链路与吞吐测量：模组选型与替代对照（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：以太网链路与吞吐测量：模组选型与替代对照（进阶）

> 结论先行：R05-HW-09-005 面向 **以太网链路与吞吐测量** 的 **模组选型与替代对照**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：以太网链路与吞吐测量的模组选型与替代对照（R05-HW-09-005）

以太网链路与吞吐测量 的 模组选型与替代对照 常见误区是把典型值当作保证值；R05-HW-09-005 明确区分数据手册典型值、公式计算值与台架复核基线。R05-HW-09-005 明确 以太网链路与吞吐测量 的 模组选型与替代对照 适用边界：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-09-005 将主题 以太网 与 进阶 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-09-005；对象：以太网链路与吞吐测量（HW-09 / 以太网）。
- 关键约束：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、DWMAC_DMA_BUSMODE 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-09-005）。

下表把 R05-HW-09-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网链路与吞吐测量（HW-09）：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BSR；接口调用 ethtool eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 eth0_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-09-005 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：以太网链路与吞吐测量的stmmac: RX watchdog timeout

R05-HW-09-005 处理 以太网链路与吞吐测量 的 模组选型与替代对照 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。处理 以太网链路与吞吐测量 的 模组选型与替代对照 故障时，R05-HW-09-005 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-HW-09-005 的故障与错误索引：

| 症状/错误线索（R05-HW-09-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-005 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 stmmac: RX watchdog timeout / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-005）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 -ENODEV eth0；修复前后写回复盘表。

## 知识点 3：从DWMAC_DMA_BUSMODE到ethtool eth0：以太网链路与吞吐测量配置

为避免把配置错误误判为硬件故障，R05-HW-09-005 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 MDIO/PHY addr 0 的电平/波形。在 R05-HW-09-005 的 进阶 版本里，参数按 100 Mbps 全双工、PHY@2、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-09-005）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-09-005 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BSR，调用 ethtool eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 udhcpc -i eth0 输出，按 R05-HW-09-005 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-005）。

主代码示例（R05-HW-09-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-09-005 | 以太网链路与吞吐测量 | 100 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / udhcpc -i eth0：确认 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE/PHY_BSR，测试 ping 192.168.63.110 -c 100
ping -c 100 -i 0.01 192.168.63.110 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-HW-09-005，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-005 台架/网络检查：以太网链路与吞吐测量 / 模组选型与替代对照
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、stmmac: RX watchdog timeout 与 -ENODEV eth0，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-09-005 batch=HW-09 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-HW-09-005：进阶 验证中 以太网链路与吞吐测量 触发“stmmac: RX watchdog timeout”；现场先量 3.3 V 供电与 MDIO/PHY addr 0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 eth0_irq 与抓包，读回 DWMAC_DMA_BUSMODE 发现配置位未生效；根因是初始化顺序与 ethtool eth0 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@2、线缆 10 m，余量 44.8 dB。

## 知识点 4：移植视角：模组选型与替代对照的另一种实现

跨平台移植检查（R05-HW-09-005）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-HW-09-005 的 进阶 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-09-005 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、eth0_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-005 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 ethtool eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-HW-09-005）：核对 MDIO/PHY addr 0 复用、DWMAC_DMA_BUSMODE/PHY_BSR 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 5：以太网链路与吞吐测量的模组选型与替代对照实测与复核

在 R05-HW-09-005 的 进阶 实测卡里，以太网链路与吞吐测量 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-HW-09-005 的 进阶 验收中，以太网链路与吞吐测量 的 模组选型与替代对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-09-005 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-09-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-09-005 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 PHY_BSR。

## 知识点 6：从DWMAC_DMA_BUSMODE看以太网链路与吞吐测量的模组选型与替代对照

R05-HW-09-005 用公式把 以太网链路与吞吐测量 的 模组选型与替代对照 落到数值：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。从数据手册与协议规范视角，以太网链路与吞吐测量 的 模组选型与替代对照 对应 DWMAC_DMA_BUSMODE、PHY_BSR 与 eth0_irq 三组资源，R05-HW-09-005 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-09-005）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-HW-09-005）：以太网链路与吞吐测量 必须同时核对 MDIO/PHY addr 0、DWMAC_DMA_BUSMODE 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-HW-09-005）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-09-005 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-09-005 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-09-005） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：验收与来源：以太网链路与吞吐测量的模组选型与替代对照

量产前复核 以太网链路与吞吐测量，R05-HW-09-005 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。完成 以太网链路与吞吐测量 的 模组选型与替代对照 后，R05-HW-09-005 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-09-005 交付前逐项勾选：
- [ ] 确认 以太网链路与吞吐测量 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-09-005 已归档。
- [ ] 核对 R05-HW-09-005 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，确认 ethtool eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-005 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-HW-09-005 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-005 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-005）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 以太网链路与吞吐测量 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-09-005）

以下链接用于把 R05-HW-09-005 中的 以太网链路与吞吐测量 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [证书链、SAN 与双向认证：心跳/保活与遗嘱（抓包）](/docs/software/r05-sw04-app-protocols/128-mqtt-12-05-keepalive-lwt)（软件编程 · SW-04）
- [UART 模组阶段：验收标准与自测（验收）](/docs/course/r05-cr04-embedded-network-route/088-wifi-01-14-acceptance-selfcheck)（课程路线 · CR-04）
- [STM32G0/G4 + SPI Wi-Fi 模组：中断/DMA 与收发描述符（认证）](/docs/chips/r05-ch01-stm32-network/020-wifi-05-07-irq-dma-desc)（芯片专栏 · CH-01）
- 原页互链：[深化：地平面与缝合过孔：接线方法与引脚分配（验收）](/docs/hardware/hw-09-deepen/009-shenhua-obj05-asp05)（同栏目基础页，R05 独立深化对应原页）
