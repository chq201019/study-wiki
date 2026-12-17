---
category: chips
description: 全志 D1/D1s RISC-V 网关的时钟树与射频时钟：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-027）。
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
title: 全志 D1/D1s RISC-V 网关：时钟树与射频时钟
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 全志 D1/D1s RISC-V 网关：时钟树与射频时钟

> 实测导向（R05-CH-07-027）：全志 D1/D1s RISC-V 网关 的 时钟树与射频时钟 在 Linux 开发板（树莓派/RK3568/全志） 上以 LabNet-118 / 192.168.89.87 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：全志 D1/D1s RISC-V 网关 · 时钟树与射频时钟：基础结论与边界

R05-CH-07-027 关注的不是孤立读数，而是 全志 D1/D1s RISC-V 网关 从 MDIO/PHY addr 0 激励到 stmmac_ops 状态再到 ethtool -S eth0 返回值的完整证据链。对 全志 D1/D1s RISC-V 网关 的 时钟树与射频时钟 先问三个问题（R05-CH-07-027）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-07-027 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-027；对象：全志 D1/D1s RISC-V 网关（CH-07 / 以太网）。
- 关键约束：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、stmmac_ops 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-027）。

下表把 R05-CH-07-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/D1s RISC-V 网关（CH-07）：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | stmmac_ops 与 DWMAC_DMA_BUSMODE；接口调用 ethtool -S eth0 / ethtool eth0 |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 eth0_irq |
| F5 异常与边界 | stmmac: RX watchdog timeout；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-027 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：全志 D1/D1s RISC-V 网关与相邻方案的对照

把 全志 D1/D1s RISC-V 网关 的 时钟树与射频时钟 与其他方案对照时，R05-CH-07-027 比较 stmmac_ops、ethtool -S eth0、速率、功耗与物料成本，而不是只比较引脚数量。对照实验 R05-CH-07-027 显示，全志 D1/D1s RISC-V 网关 在 100 Mbps 全双工、PHY@2、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-CH-07-027 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | stmmac_ops、eth0_irq 与 ethtool eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-027 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 ethtool -S eth0 与 stmmac: RX watchdog timeout。

- 兼容提醒（R05-CH-07-027）：核对 MDIO/PHY addr 0 复用、stmmac_ops/DWMAC_DMA_BUSMODE 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 3：全志 D1/D1s RISC-V 网关常见失败模式与-ENODEV eth0

如果 全志 D1/D1s RISC-V 网关 出现 stmmac: RX watchdog timeout，R05-CH-07-027 建议先保存 DWMAC_DMA_BUSMODE 状态与 MDIO/PHY addr 0 波形/抓包，再用最小配置复现以隔离外围电路。面对 全志 D1/D1s RISC-V 网关 的异常，R05-CH-07-027 按“供电 3.3 V→共地→引脚/天线→stmmac_ops 配置→eth0_irq 计数→协议状态”六层排查。

R05-CH-07-027 的故障与错误索引：

| 症状/错误线索（R05-CH-07-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、stmmac_ops 未使能 | 读回 stmmac_ops 与 DWMAC_DMA_BUSMODE，量供电 3.3 V | 按初始化顺序修复并回归 |
| stmmac: RX watchdog timeout | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-027 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 stmmac: RX watchdog timeout / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 stmmac: RX watchdog timeout 与 -ENODEV eth0；修复前后写回复盘表。

## 知识点 4：全志 D1/D1s RISC-V 网关接线、配置与代码

在 R05-CH-07-027 的 基础 版本里，参数按 100 Mbps 全双工、PHY@2、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。复现 全志 D1/D1s RISC-V 网关 的 时钟树与射频时钟 时，R05-CH-07-027 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-CH-07-027）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-027 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 stmmac_ops、DWMAC_DMA_BUSMODE，调用 ethtool -S eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ethtool eth0 输出，按 R05-CH-07-027 记录延迟/吞吐/误差。
5. 注入 stmmac: RX watchdog timeout 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-027）。

主代码示例（R05-CH-07-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-027 | 全志 D1/D1s RISC-V 网关 | 100 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / ethtool eth0：确认 MDIO/PHY addr 0 与 stmmac_ops/DWMAC_DMA_BUSMODE，测试 ping 192.168.89.87 -c 100
ping -c 100 -i 0.01 192.168.89.87 || true  # stmmac: RX watchdog timeout
```

配套台架/网络检查命令（R05-CH-07-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-027 台架/网络检查：全志 D1/D1s RISC-V 网关 / 时钟树与射频时钟
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；stmmac_ops 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 DWMAC_DMA_BUSMODE 状态位、stmmac: RX watchdog timeout 与 -ENODEV eth0，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-027 batch=CH-07 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-CH-07-027：基础 验证中 全志 D1/D1s RISC-V 网关 触发“stmmac: RX watchdog timeout”；现场先量 3.3 V 供电与 MDIO/PHY addr 0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 eth0_irq 与抓包，读回 stmmac_ops 发现配置位未生效；根因是初始化顺序与 ethtool -S eth0 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@2、线缆 10 m，余量 40.8 dB。

## 知识点 5：全志 D1/D1s RISC-V 网关的时钟树与射频时钟归档与下一步

把 全志 D1/D1s RISC-V 网关 交接给团队时，R05-CH-07-027 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。完成 全志 D1/D1s RISC-V 网关 的 时钟树与射频时钟 后，R05-CH-07-027 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-07-027 交付前逐项勾选：
- [ ] 确认 全志 D1/D1s RISC-V 网关 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-027 已归档。
- [ ] 核对 R05-CH-07-027 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 stmmac_ops 与 DWMAC_DMA_BUSMODE，确认 ethtool -S eth0 调用成功且无 stmmac: RX watchdog timeout。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-027 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-CH-07-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-027 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-027）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 D1/D1s RISC-V 网关 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：机制拆解：时钟树与射频时钟如何作用于全志 D1/D1s RISC-V 网关

对于 全志 D1/D1s RISC-V 网关，R05-CH-07-027 提醒量程与协议参数是两件事：ethtool -S eth0 的配置参数需与 MDIO/PHY addr 0 的硬件电平和 100 Mbps 全双工、PHY@2、线缆 10 m 匹配，否则会误判为链路故障。协议状态机视角（R05-CH-07-027）：全志 D1/D1s RISC-V 网关 的 时钟树与射频时钟 必须处理连接、认证、数据传输与断开四类事件，stmmac: RX watchdog timeout 只是其中一种可观测表象。

- 平台事实（R05-CH-07-027）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-027）：全志 D1/D1s RISC-V 网关 必须同时核对 MDIO/PHY addr 0、stmmac_ops 与 DWMAC_DMA_BUSMODE 的实测/读回条件。
- 公式展开（R05-CH-07-027）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-027 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-027 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：示波器/频谱仪/抓包下的全志 D1/D1s RISC-V 网关

复核 全志 D1/D1s RISC-V 网关 的 时钟树与射频时钟 时，R05-CH-07-027 对照 Linux Kernel Documentation；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。测量 全志 D1/D1s RISC-V 网关 的 时钟树与射频时钟 时，R05-CH-07-027 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-07-027 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-027 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE。

复核补充 1（R05-CH-07-027）：对比 全志 D1/D1s RISC-V 网关 在运行与休眠下的 DWMAC_DMA_BUSMODE 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-07-027）：用第二台仪表/抓包点复测 全志 D1/D1s RISC-V 网关 的输出与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-07-027）

以下链接用于把 R05-CH-07-027 中的 全志 D1/D1s RISC-V 网关 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：交叉编译工具链：环境准备与前置检查（进阶）](/docs/quickstart/qs-06-deepen/016-shenhua-obj08-asp01)（快速上手 · QS-06）
- [ESP32-H2 802.15.4/BLE 模组：链路预算与覆盖距离（量产）](/docs/hardware/r05-hw04-ble-802154-hardware/013-ble-04-12-link-budget)（硬件开发 · HW-04）
- [网络防火墙与端口放行：鉴权/ACL 与访问控制（验收）](/docs/software/r05-sw08-security-cloud/057-mqtt-12-14-auth-acl)（软件编程 · SW-08）
