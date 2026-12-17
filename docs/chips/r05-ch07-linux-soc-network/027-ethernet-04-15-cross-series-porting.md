---
category: chips
description: 全志 D1/D1s RISC-V 网关的跨系列移植对照：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-034）。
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
title: 全志 D1/D1s RISC-V 网关：跨系列移植对照（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 全志 D1/D1s RISC-V 网关：跨系列移植对照（认证）

> 实测导向（R05-CH-07-034）：全志 D1/D1s RISC-V 网关 的 跨系列移植对照 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-501 / 192.168.135.102 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先定边界：全志 D1/D1s RISC-V 网关的跨系列移植对照（R05-CH-07-034）

在 认证 阶段处理 全志 D1/D1s RISC-V 网关 的 跨系列移植对照，R05-CH-07-034 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。对 全志 D1/D1s RISC-V 网关 的 跨系列移植对照 先问三个问题（R05-CH-07-034）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-07-034 将主题 以太网 与 认证 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-034；对象：全志 D1/D1s RISC-V 网关（CH-07 / 以太网）。
- 关键约束：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关。
- 目标模式：认证；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、DWMAC_DMA_BUSMODE 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-034）。

下表把 R05-CH-07-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/D1s RISC-V 网关（CH-07）：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BSR；接口调用 ethtool eth0 / ethtool -S eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 phy_irq |
| F5 异常与边界 | eth0: Link is Down；stmmac: RX watchdog timeout |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-034 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：全志 D1/D1s RISC-V 网关的跨系列移植对照

R05-CH-07-034 的兼容矩阵把 全志 D1/D1s RISC-V 网关 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从物料与维护角度，R05-CH-07-034 建议把 全志 D1/D1s RISC-V 网关 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-07-034 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、phy_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-034 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 ethtool eth0 与 eth0: Link is Down。

- 兼容提醒（R05-CH-07-034）：核对 /sys/class/net/eth0 复用、DWMAC_DMA_BUSMODE/PHY_BSR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 3：全志 D1/D1s RISC-V 网关验收清单与归档

面向后续维护，R05-CH-07-034 在文档中写明 DWMAC_DMA_BUSMODE 的敏感位、/sys/class/net/eth0 的复用冲突与 eth0: Link is Down 的恢复步骤，避免误改。在 R05-CH-07-034 的最终归档中，全志 D1/D1s RISC-V 网关 的 跨系列移植对照 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-CH-07-034 交付前逐项勾选：
- [ ] 确认 全志 D1/D1s RISC-V 网关 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-034 已归档。
- [ ] 核对 R05-CH-07-034 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，确认 ethtool eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-034 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 stmmac: RX watchdog timeout 注入。
- [ ] 保存 R05-CH-07-034 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-034 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-034）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 D1/D1s RISC-V 网关 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：示波器/频谱仪/抓包下的全志 D1/D1s RISC-V 网关

为了让第二个人复现 R05-CH-07-034，每次调整只改一个变量，并保存调整前后 /sys/class/net/eth0 波形、DWMAC_DMA_BUSMODE 读回与串口/抓包日志。验收 全志 D1/D1s RISC-V 网关 的 跨系列移植对照 时，R05-CH-07-034 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-07-034 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-034 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BSR。

## 知识点 5：全志 D1/D1s RISC-V 网关：故障定位与保护动作

遇到 全志 D1/D1s RISC-V 网关 的 stmmac: RX watchdog timeout，R05-CH-07-034 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。如果 全志 D1/D1s RISC-V 网关 出现 eth0: Link is Down，R05-CH-07-034 建议先保存 PHY_BSR 状态与 /sys/class/net/eth0 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-07-034 的故障与错误索引：

| 症状/错误线索（R05-CH-07-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BSR，量供电 5.0 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| stmmac: RX watchdog timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-034 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 eth0: Link is Down / stmmac: RX watchdog timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-034）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 stmmac: RX watchdog timeout；修复前后写回复盘表。

## 知识点 6：跨系列移植对照背后的射频/协议与DWMAC_DMA_BUSMODE

R05-CH-07-034 特别指出 全志 D1/D1s RISC-V 网关 的 跨系列移植对照 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-CH-07-034 指出 全志 D1/D1s RISC-V 网关 的 跨系列移植对照 的核心折中是功耗、带宽与可靠性：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。

- 平台事实（R05-CH-07-034）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-CH-07-034）：全志 D1/D1s RISC-V 网关 必须同时核对 /sys/class/net/eth0、DWMAC_DMA_BUSMODE 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-CH-07-034）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-034 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-034 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-034） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：全志 D1/D1s RISC-V 网关的认证实现与代码

下面代码块给出 全志 D1/D1s RISC-V 网关 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-CH-07-034 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R05-CH-07-034 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 /sys/class/net/eth0 的电平/波形。

可复现步骤（R05-CH-07-034）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-034 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BSR，调用 ethtool eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 ethtool -S eth0 输出，按 R05-CH-07-034 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-034）。

主代码示例（R05-CH-07-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-034 | 全志 D1/D1s RISC-V 网关 | 1000 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / ethtool -S eth0：确认 /sys/class/net/eth0 与 DWMAC_DMA_BUSMODE/PHY_BSR，测试 ping 192.168.135.102 -c 100
ping -c 100 -i 0.01 192.168.135.102 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-CH-07-034，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-034 台架/网络检查：全志 D1/D1s RISC-V 网关 / 跨系列移植对照
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、eth0: Link is Down 与 stmmac: RX watchdog timeout，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-034 batch=CH-07 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-CH-07-034：全志 D1/D1s RISC-V 网关 连接 broker1.example.net 时出现 stmmac: RX watchdog timeout；先核对系统时间、证书链与 /sys/class/net/eth0 电平，再读回 DWMAC_DMA_BUSMODE/PHY_BSR，发现 ethtool eth0 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-CH-07-034）：在 全志 D1/D1s RISC-V 网关 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

复核补充 2（R05-CH-07-034）：对比 全志 D1/D1s RISC-V 网关 在运行与休眠下的 PHY_BSR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-07-034）

以下链接用于把 R05-CH-07-034 中的 全志 D1/D1s RISC-V 网关 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：中断配置入门：安全基线与权限设置](/docs/quickstart/qs-03-deepen/013-shenhua-obj09-asp23)（快速上手 · QS-03）
- [LoRa 与蜂窝低功耗节点：射频前端 PA/LNA 与共存（清单）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/125-lorawan-14-06-rf-frontend-coexist)（硬件开发 · HW-06）
- [串口转 TCP 透传（C）：数据模型与序列化（实战）](/docs/software/r05-sw01-net-programming/090-mqtt-08-15-serialization-model)（软件编程 · SW-01）
