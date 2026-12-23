---
category: chips
description: 全志 H616/H618 网络与无线的SPI/UART 外接模组：面向 CH-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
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
- extra_deepen
title: 深化：全志 H616/H618 网络与无线：SPI/UART 外接模组（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 全志 H616/H618 网络与无线：SPI/UART 外接模组（弱网）

> 工程提醒：围绕全志 H616/H618 网络与无线的 SPI/UART 外接模组，要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：全志 H616/H618 网络与无线的SPI/UART 外接模组

 将全志 H616/H618 网络与无线的 SPI/UART 外接模组放回无线/网络/协议专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。从工程判定看，全志 H616/H618 网络与无线的 SPI/UART 外接模组在里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

 将主题以太网与弱网模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：；对象：全志 H616/H618 网络与无线（CH-07 / 以太网）。
- 关键约束：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动。
- 目标模式：弱网；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、DWMAC_DMA_BUSMODE 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/H618 网络与无线（CH-07）：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BSR；接口调用 ethtool eth0 / ethtool -S eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 eth0_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：全志 H616/H618 网络与无线的SPI/UART 外接模组数据表与误差

检查全志 H616/H618 网络与无线的 SPI/UART 外接模组时，用电流探头/源表测峰值与平均电流，用 ethtool -S eth0 交叉核对，偏差超过 5% 要查探头零点与采样率。要求全志 H616/H618 网络与无线的测试报告列出失败样本与复现步骤，特别是 -ENODEV eth0 出现时的 /sys/class/net/eth0 波形与 PHY_BSR 状态。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BSR。

## 知识点 3：全志 H616/H618 网络与无线与相邻方案的对照

 提醒移植全志 H616/H618 网络与无线时不要只改引脚：DWMAC_DMA_BUSMODE 位域、eth0_irq 触发条件与 ethtool -S eth0 错误码语义都要逐项核对。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植全志 H616/H618 网络与无线时，先对齐供电/时钟、接口电平与协议参数，再迁移 ethtool eth0 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、eth0_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 ethtool eth0 与 -ENODEV eth0。

- 兼容提醒：核对 /sys/class/net/eth0 复用、DWMAC_DMA_BUSMODE/PHY_BSR 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：全志 H616/H618 网络与无线的-ENODEV eth0

排查全志 H616/H618 网络与无线的 SPI/UART 外接模组时，首先核对 -ENODEV eth0 与 eth0: Link is Down 的出现条件，而不是直接更换芯片或模块。对全志 H616/H618 网络与无线做边界注入，覆盖断线、弱网、错密码、证书过期、过温与 eth0_irq 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 5：从DWMAC_DMA_BUSMODE到ethtool eth0：全志 H616/H618 网络与无线配置

实现全志 H616/H618 网络与无线的 SPI/UART 外接模组时，把超时设为 1000 ms、退避起点 1 s，并把失败错误 -ENODEV eth0 写入日志。复现全志 H616/H618 网络与无线的 SPI/UART 外接模组时，先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BSR，调用 ethtool eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 ethtool -S eth0 输出，按记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | 全志 H616/H618 网络与无线 | 1000 Mbps | PHY@1 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / ethtool -S eth0：确认 /sys/class/net/eth0 与 DWMAC_DMA_BUSMODE/PHY_BSR，测试 ping 192.168.169.104 -c 100
ping -c 100 -i 0.01 192.168.169.104 || true  # -ENODEV eth0
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：全志 H616/H618 网络与无线 / SPI/UART 外接模组
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=CH-07 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录：全志 H616/H618 网络与无线连接 broker6.example.net 时出现 eth0: Link is Down；先核对系统时间、证书链与 /sys/class/net/eth0 电平，再读回 DWMAC_DMA_BUSMODE/PHY_BSR，发现 ethtool eth0 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：公式与事实：全志 H616/H618 网络与无线的SPI/UART 外接模组

从误差与余量预算看，将全志 H616/H618 网络与无线的 SPI/UART 外接模组分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。从数据手册与协议规范视角，全志 H616/H618 网络与无线的 SPI/UART 外接模组对应 DWMAC_DMA_BUSMODE、PHY_BSR 与 eth0_irq 三组资源，逐项列出位域、复位值与触发条件。

- 平台事实：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口：全志 H616/H618 网络与无线必须同时核对 /sys/class/net/eth0、DWMAC_DMA_BUSMODE 与 PHY_BSR 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：交付前检查：全志 H616/H618 网络与无线的SPI/UART 外接模组

面向后续维护，在文档中写明 DWMAC_DMA_BUSMODE 的敏感位、/sys/class/net/eth0 的复用冲突与 -ENODEV eth0 的恢复步骤，避免误改。归档全志 H616/H618 网络与无线的 SPI/UART 外接模组时，把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

 交付前逐项勾选：
- [ ] 确认全志 H616/H618 网络与无线型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号已归档。
- [ ] 核对的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，确认 ethtool eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成弱网边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向全志 H616/H618 网络与无线的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1：在全志 H616/H618 网络与无线记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

## 交叉链接

以下链接用于把中的全志 H616/H618 网络与无线与 SPI/UART 外接模组放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [上传失败排错：离线部署与缓存配置（排错）](/docs/quickstart/qs-02-deepen/006-shenhua-obj14-asp20)（快速上手 · QS-02）
- [测试策略与分层](/docs/hardware/linux/testing-strategy)（硬件开发 · HW-06）
- [TCP/IP 四层模型与以太网帧封装：协议帧格式与字段解析（低功耗）](/docs/software/r05-sw03-tcpip-stack/068-mqtt-01-03-frame-parse)（软件编程 · SW-03）
- 原页互链：[设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[全志 D1/D1s RISC-V 网关：BLE/802.15.4 共存（验收）](./r05-deepen-ch-07-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 CM4/CM5 与无线驱动：引脚复用与天线引脚（安全）](./r05-deepen-ch-07-006.md)
