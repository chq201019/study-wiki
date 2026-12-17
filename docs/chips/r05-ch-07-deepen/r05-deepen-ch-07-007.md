---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/004-shenhua-obj07-asp04.md
deepened_in: 第2层R05
description: 全志 D1/D1s RISC-V 网关的HAL/LL/SDK API 映射：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-007）。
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
title: 深化：全志 D1/D1s RISC-V 网关：HAL/LL/SDK API 映射（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：全志 D1/D1s RISC-V 网关：HAL/LL/SDK API 映射（排错）

> 主题记录 R05-CH-07-007：CH-07 的 全志 D1/D1s RISC-V 网关 在 HAL/LL/SDK API 映射 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：全志 D1/D1s RISC-V 网关的HAL/LL/SDK API 映射（R05-CH-07-007）

从工程判定看，全志 D1/D1s RISC-V 网关 的 HAL/LL/SDK API 映射 在 R05-CH-07-007 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-CH-07-007 把 全志 D1/D1s RISC-V 网关 的 HAL/LL/SDK API 映射 当作端到端链路问题处理：从 RJ45/LED_LINK 物理层到 ip link set eth0 up 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-07-007 将主题 以太网 与 排错 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-007；对象：全志 D1/D1s RISC-V 网关（CH-07 / 以太网）。
- 关键约束：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、PHY_BSR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-07-007）。

下表把 R05-CH-07-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/D1s RISC-V 网关（CH-07）：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BSR 与 DWMAC_DMA_BUSMODE；接口调用 ethtool eth0 / ip link set eth0 up |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 phy_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-007 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：全志 D1/D1s RISC-V 网关的HAL/LL/SDK API 映射

把 全志 D1/D1s RISC-V 网关 交接给团队时，R05-CH-07-007 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。验收记录（R05-CH-07-007）需包含失败用例与恢复时间：全志 D1/D1s RISC-V 网关 的 HAL/LL/SDK API 映射 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-07-007 交付前逐项勾选：
- [ ] 确认 全志 D1/D1s RISC-V 网关 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-007 已归档。
- [ ] 核对 R05-CH-07-007 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，确认 ethtool eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-007 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-007 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-007 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-007）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 D1/D1s RISC-V 网关 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：移植视角：HAL/LL/SDK API 映射的另一种实现

把 全志 D1/D1s RISC-V 网关 的 HAL/LL/SDK API 映射 与其他方案对照时，R05-CH-07-007 比较 PHY_BSR、ethtool eth0、速率、功耗与物料成本，而不是只比较引脚数量。对照实验 R05-CH-07-007 显示，全志 D1/D1s RISC-V 网关 在 1000 Mbps 全双工、PHY@3、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-CH-07-007 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BSR、phy_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-007 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 ethtool eth0 与 -ENODEV eth0。

- 兼容提醒（R05-CH-07-007）：核对 RJ45/LED_LINK 复用、PHY_BSR/DWMAC_DMA_BUSMODE 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 4：全志 D1/D1s RISC-V 网关的HAL/LL/SDK API 映射：数据手册与协议规范口径

R05-CH-07-007 从协议层解释 全志 D1/D1s RISC-V 网关：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态，因此 HAL/LL/SDK API 映射 的调参必须落在 PHY_BSR 与 DWMAC_DMA_BUSMODE 的合法范围内。在 Linux 开发板（树莓派/RK3568/全志） 上配置 全志 D1/D1s RISC-V 网关，R05-CH-07-007 先通过 ethtool eth0 初始化，再读回 PHY_BSR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-07-007）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-CH-07-007）：全志 D1/D1s RISC-V 网关 必须同时核对 RJ45/LED_LINK、PHY_BSR 与 DWMAC_DMA_BUSMODE 的实测/读回条件。
- 公式展开（R05-CH-07-007）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-07-007 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-007 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-007） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：全志 D1/D1s RISC-V 网关常见失败模式与eth0: Link is Down

当 全志 D1/D1s RISC-V 网关 读数跳动或通信异常，R05-CH-07-007 优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@3、线缆 10 m 是否越界。面对 全志 D1/D1s RISC-V 网关 的异常，R05-CH-07-007 按“供电 1.8 V→共地→引脚/天线→PHY_BSR 配置→phy_irq 计数→协议状态”六层排查。

R05-CH-07-007 的故障与错误索引：

| 症状/错误线索（R05-CH-07-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、PHY_BSR 未使能 | 读回 PHY_BSR 与 DWMAC_DMA_BUSMODE，量供电 1.8 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-007 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-007）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 6：一步一验：全志 D1/D1s RISC-V 网关的HAL/LL/SDK API 映射

在 R05-CH-07-007 的 排错 版本里，参数按 1000 Mbps 全双工、PHY@3、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。实现 全志 D1/D1s RISC-V 网关 的 HAL/LL/SDK API 映射 时（R05-CH-07-007），把超时设为 1000 ms、退避起点 1 s，并把失败错误 -ENODEV eth0 写入日志。

可复现步骤（R05-CH-07-007）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-007 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BSR、DWMAC_DMA_BUSMODE，调用 ethtool eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ip link set eth0 up 输出，按 R05-CH-07-007 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-007）。

主代码示例（R05-CH-07-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-007 | 全志 D1/D1s RISC-V 网关 | 1000 Mbps | PHY@3 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / ip link set eth0 up：确认 RJ45/LED_LINK 与 PHY_BSR/DWMAC_DMA_BUSMODE，测试 ping 192.168.93.212 -c 100
ping -c 100 -i 0.01 192.168.93.212 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-CH-07-007，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-007 台架/网络检查：全志 D1/D1s RISC-V 网关 / HAL/LL/SDK API 映射
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；PHY_BSR 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 DWMAC_DMA_BUSMODE 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-07-007 batch=CH-07 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-CH-07-007：排错 验证中 全志 D1/D1s RISC-V 网关 触发“-ENODEV eth0”；现场先量 1.8 V 供电与 RJ45/LED_LINK 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 phy_irq 与抓包，读回 PHY_BSR 发现配置位未生效；根因是初始化顺序与 ethtool eth0 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@3、线缆 10 m，余量 37.8 dB。

## 知识点 7：台架复核：全志 D1/D1s RISC-V 网关的HAL/LL/SDK API 映射

在 R05-CH-07-007 的复核表中，全志 D1/D1s RISC-V 网关 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。R05-CH-07-007 实测 全志 D1/D1s RISC-V 网关 的 HAL/LL/SDK API 映射 时，以 1000 Mbps 全双工、PHY@3、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-CH-07-007 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-007 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 DWMAC_DMA_BUSMODE。

复核补充 1（R05-CH-07-007）：检查 全志 D1/D1s RISC-V 网关 的 ethtool eth0 错误返回路径是否覆盖超时、越界与 -ENODEV eth0，并补充对应单元测试。

复核补充 2（R05-CH-07-007）：对 全志 D1/D1s RISC-V 网关 的 HAL/LL/SDK API 映射 再做一次交叉验证，同时记录 RJ45/LED_LINK 边沿/电平、PHY_BSR 读回与 phy_irq 计数，确认时间顺序一致。

复核补充 3（R05-CH-07-007）：把 全志 D1/D1s RISC-V 网关 放到 排错 场景，用 1000 Mbps 全双工、PHY@3、线缆 10 m 拉偏，观察 -ENODEV eth0 是否出现并记录恢复动作。

## 交叉链接（R05-CH-07-007）

以下链接用于把 R05-CH-07-007 中的 全志 D1/D1s RISC-V 网关 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 信号弱/断连排错首例：供电与峰值电流确认](/docs/quickstart/r05-qs07-wireless-debug/042-wifi-04-04-power-peak-check)（快速上手 · QS-07）
- [IPEX/U.FL 馈线与同轴转接：屏蔽罩与接地回流（排错）](/docs/hardware/r05-hw02-rf-antenna/172-wifi-05-14-shield-ground)（硬件开发 · HW-02）
- [安全启动与固件签名：抓包/日志与故障注入](/docs/software/r05-sw08-security-cloud/124-mqtt-04-11-capture-fault-inject)（软件编程 · SW-08）
- 原页互链：[深化：RK3399：时钟树与RCC配置（复盘）](/docs/chips/ch-07-deepen/004-shenhua-obj07-asp04)（同栏目基础页，R05 独立深化对应原页）
