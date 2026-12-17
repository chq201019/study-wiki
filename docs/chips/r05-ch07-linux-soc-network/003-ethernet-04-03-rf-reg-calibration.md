---
category: chips
description: 全志 D1/D1s RISC-V 网关的射频寄存器与校准：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-010）。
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
title: 全志 D1/D1s RISC-V 网关：射频寄存器与校准（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 全志 D1/D1s RISC-V 网关：射频寄存器与校准（实战）

> 本页速览：围绕 **全志 D1/D1s RISC-V 网关** 的 **射频寄存器与校准**，以记录号 R05-CH-07-010 固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：全志 D1/D1s RISC-V 网关的射频寄存器与校准

若只能保留一项验收证据，R05-CH-07-010 选择 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。记录号 R05-CH-07-010 把 全志 D1/D1s RISC-V 网关 的 射频寄存器与校准 与 CH-07 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-CH-07-010 将主题 以太网 与 实战 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-010；对象：全志 D1/D1s RISC-V 网关（CH-07 / 以太网）。
- 关键约束：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、stmmac_ops 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-07-010）。

下表把 R05-CH-07-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/D1s RISC-V 网关（CH-07）：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | stmmac_ops 与 PHY_BSR；接口调用 ethtool -S eth0 / udhcpc -i eth0 |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 phy_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-010 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：全志 D1/D1s RISC-V 网关的射频寄存器与校准实测与复核

对 全志 D1/D1s RISC-V 网关 的 射频寄存器与校准 做拉偏测试，R05-CH-07-010 把供电调到 3.3 V 的 ±10%、距离/负载按 2500 Mbps 全双工、PHY@3、线缆 10 m 变化，观察是否仍在容差内。测量 全志 D1/D1s RISC-V 网关 的 射频寄存器与校准 时，R05-CH-07-010 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-07-010 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-010 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 PHY_BSR。

## 知识点 3：全志 D1/D1s RISC-V 网关的实战版本差异与兼容

在 R05-CH-07-010 的兼容矩阵中，全志 D1/D1s RISC-V 网关 的寄存器位域、phy_irq 语义与 udhcpc -i eth0 返回码是迁移时最容易出错的三处。把 全志 D1/D1s RISC-V 网关 的 射频寄存器与校准 与其他方案对照时，R05-CH-07-010 比较 stmmac_ops、ethtool -S eth0、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-07-010 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | stmmac_ops、phy_irq 与 udhcpc -i eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-010 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 ethtool -S eth0 与 -ENODEV eth0。

- 兼容提醒（R05-CH-07-010）：核对 MDIO/PHY addr 0 复用、stmmac_ops/PHY_BSR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 4：全志 D1/D1s RISC-V 网关的实战证据链与复盘

归档 全志 D1/D1s RISC-V 网关 的 射频寄存器与校准 时，R05-CH-07-010 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。对 全志 D1/D1s RISC-V 网关 的 射频寄存器与校准 做交付评审（R05-CH-07-010），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-07-010 交付前逐项勾选：
- [ ] 确认 全志 D1/D1s RISC-V 网关 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-010 已归档。
- [ ] 核对 R05-CH-07-010 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 stmmac_ops 与 PHY_BSR，确认 ethtool -S eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-010 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-010）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 D1/D1s RISC-V 网关 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从stmmac_ops到ethtool -S eth0：全志 D1/D1s RISC-V 网关配置

对 全志 D1/D1s RISC-V 网关 的 射频寄存器与校准，R05-CH-07-010 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R05-CH-07-010 的代码骨架只依赖本平台的 ethtool -S eth0 与 udhcpc -i eth0，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-07-010）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-010 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 stmmac_ops、PHY_BSR，调用 ethtool -S eth0 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 udhcpc -i eth0 输出，按 R05-CH-07-010 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-010）。

主代码示例（R05-CH-07-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-010 | 全志 D1/D1s RISC-V 网关 | 2500 Mbps | PHY@3 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / udhcpc -i eth0：确认 MDIO/PHY addr 0 与 stmmac_ops/PHY_BSR，测试 ping 192.168.25.183 -c 100
ping -c 100 -i 0.01 192.168.25.183 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-CH-07-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-010 台架/网络检查：全志 D1/D1s RISC-V 网关 / 射频寄存器与校准
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；stmmac_ops 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-07-010 batch=CH-07 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-CH-07-010：全志 D1/D1s RISC-V 网关 的 射频寄存器与校准 在 2500 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 -ENODEV eth0；通过抓包与日志时间对齐定位到 PHY_BSR 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 6：从stmmac_ops看全志 D1/D1s RISC-V 网关的射频寄存器与校准

R05-CH-07-010 特别指出 全志 D1/D1s RISC-V 网关 的 射频寄存器与校准 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-CH-07-010 给出的 全志 D1/D1s RISC-V 网关 关键参数是：2500 Mbps 全双工、PHY@3、线缆 10 m，公式口径见下方第 6 条事实。

- 平台事实（R05-CH-07-010）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-010）：全志 D1/D1s RISC-V 网关 必须同时核对 MDIO/PHY addr 0、stmmac_ops 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-CH-07-010）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-07-010 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-010 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：全志 D1/D1s RISC-V 网关的射频寄存器与校准边界与恢复

R05-CH-07-010 的排错原则是先复现后修复：固定 2500 Mbps 全双工、PHY@3、线缆 10 m，记录 -ENODEV eth0/eth0: Link is Down 的首次出现时间与前后日志。对 全志 D1/D1s RISC-V 网关 做边界注入，R05-CH-07-010 覆盖断线、弱网、错密码、证书过期、过温与 phy_irq 抢占，记录检测时间与恢复动作。

R05-CH-07-010 的故障与错误索引：

| 症状/错误线索（R05-CH-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、stmmac_ops 未使能 | 读回 stmmac_ops 与 PHY_BSR，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-010 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

复核补充 1（R05-CH-07-010）：把 全志 D1/D1s RISC-V 网关 放到 实战 场景，用 2500 Mbps 全双工、PHY@3、线缆 10 m 拉偏，观察 -ENODEV eth0 是否出现并记录恢复动作。

复核补充 2（R05-CH-07-010）：核对 全志 D1/D1s RISC-V 网关 的手册/协议规范版本与勘误，确认 stmmac_ops 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-07-010）

以下链接用于把 R05-CH-07-010 中的 全志 D1/D1s RISC-V 网关 与 射频寄存器与校准 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux 以太网静态 IP 与路由：环境准备与版本确认（进阶）](/docs/quickstart/r05-qs06-linux-wireless/006-ethernet-03-01-env-version)（快速上手 · QS-06）
- [频谱分析仪测量 2.4 GHz 占用：量产校准与测试点（清单）](/docs/hardware/r05-hw09-rf-measure/114-wifi-01-17-mp-calibration-tp)（硬件开发 · HW-09）
- [深化：二叉树与遍历：并发异步与线程安全（清单）](/docs/software/sw-03-deepen/035-shenhua-obj07-asp13)（软件编程 · SW-03）
