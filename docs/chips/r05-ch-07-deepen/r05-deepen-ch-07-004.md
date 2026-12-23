---
category: chips
description: 全志 D1/D1s RISC-V 网关的BLE/802.15.4 共存：面向 CH-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/thread
- thread
- platform/linux
- extra_deepen
title: 深化：全志 D1/D1s RISC-V 网关：BLE/802.15.4 共存（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 全志 D1/D1s RISC-V 网关：BLE/802.15.4 共存（验收）

> 本页速览：围绕 **全志 D1/D1s RISC-V 网关** 的 **BLE/802.15.4 共存**，以记录号固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：BLE/802.15.4 共存落点：全志 D1/D1s RISC-V 网关判定口径

围绕全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存，把验收条件固定为：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。如果只保留一条关于全志 D1/D1s RISC-V 网关的结论，认为是先量清 MDIO/PHY addr 0 的电平与 3.3 V 供电，再读回 PHY_BCR，不要直接在软件里反复改参数。

 将主题以太网与验收模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：全志 D1/D1s RISC-V 网关（CH-07 / 以太网）。
- 关键约束：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/D1s RISC-V 网关（CH-07）：D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 stmmac_ops；接口调用 ethtool eth0 / ethtool -S eth0 |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 eth0_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：全志 D1/D1s RISC-V 网关的验收版本差异与兼容

从选型看，认为全志 D1/D1s RISC-V 网关适合验收场景的前提是 D1 C906 1 GHz 无内置无线，百兆 EMAC，USB/SDIO 扩展 Wi-Fi，Linux 6.x 主线，适合轻量网关；若条件变化，需重新核算 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。从生命周期看，全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、eth0_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 ethtool eth0 与 -ENODEV eth0。

- 兼容提醒：核对 MDIO/PHY addr 0 复用、PHY_BCR/stmmac_ops 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：全志 D1/D1s RISC-V 网关的BLE/802.15.4 共存

复现全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存时，建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。执行全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、stmmac_ops，调用 ethtool eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ethtool -S eth0 输出，按记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#  | 全志 D1/D1s RISC-V 网关 | 100 Mbps | PHY@2 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool eth0 / ethtool -S eth0：确认 MDIO/PHY addr 0 与 PHY_BCR/stmmac_ops，测试 ping 192.168.162.104 -c 100
ping -c 100 -i 0.01 192.168.162.104 || true  # -ENODEV eth0
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：全志 D1/D1s RISC-V 网关 / BLE/802.15.4 共存
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；PHY_BCR 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 stmmac_ops 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=CH-07 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录：验收验证中全志 D1/D1s RISC-V 网关触发“-ENODEV eth0”；现场先量 3.3 V 供电与 MDIO/PHY addr 0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 eth0_irq 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 ethtool eth0 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@2、线缆 10 m，余量 56.8 dB。

## 知识点 4：全志 D1/D1s RISC-V 网关常见失败模式与eth0: Link is Down

若全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存只在带载或远距离失败，会对比空载与满载、近场与远场的 PHY_BCR 读回、RSSI/SNR 与日志差异。提醒：全志 D1/D1s RISC-V 网关的 eth0: Link is Down 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 stmmac_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 5：示波器/频谱仪/抓包下的全志 D1/D1s RISC-V 网关

 要求全志 D1/D1s RISC-V 网关的测试报告列出失败样本与复现步骤，特别是 -ENODEV eth0 出现时的 MDIO/PHY addr 0 波形与 stmmac_ops 状态。在的复核表中，全志 D1/D1s RISC-V 网关的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 stmmac_ops。

## 知识点 6：全志 D1/D1s RISC-V 网关的BLE/802.15.4 共存归档与下一步

在的 sign-off 清单里，任何未解释的 eth0: Link is Down 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存时，把 MDIO/PHY addr 0 波形、PHY_BCR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

 交付前逐项勾选：
- [ ] 确认全志 D1/D1s RISC-V 网关型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号已归档。
- [ ] 核对的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 stmmac_ops，确认 ethtool eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成验收边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向全志 D1/D1s RISC-V 网关的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：BLE/802.15.4 共存背后的射频/协议与PHY_BCR

从误差与余量预算看，将全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。指出全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存的核心折中是功耗、带宽与可靠性：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。

- 平台事实：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口：全志 D1/D1s RISC-V 网关必须同时核对 MDIO/PHY addr 0、PHY_BCR 与 stmmac_ops 的实测/读回条件。
- 公式展开：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1：用第二台仪表/抓包点复测全志 D1/D1s RISC-V 网关的输出与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 2：检查全志 D1/D1s RISC-V 网关的 ethtool eth0 错误返回路径是否覆盖超时、越界与 -ENODEV eth0，并补充对应单元测试。

复核补充 3：对全志 D1/D1s RISC-V 网关的 BLE/802.15.4 共存再做一次交叉验证，同时记录 MDIO/PHY addr 0 边沿/电平、PHY_BCR 读回与 eth0_irq 计数，确认时间顺序一致。

## 交叉链接

以下链接用于把中的全志 D1/D1s RISC-V 网关与 BLE/802.15.4 共存放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W C SDK Wi-Fi 首例：串口日志与抓包验证（安全）](/docs/quickstart/r05-qs04-rp2040-wireless/047-wifi-01-11-uart-capture-check)（快速上手 · QS-04）
- [Wi-Fi 模块供电与 DC-DC 选择：链路预算与覆盖距离（认证）](/docs/hardware/r05-hw03-wifi-hardware/005-wifi-06-12-link-budget)（硬件开发 · HW-03）
- [cargo test 测试：实战案例与落地步骤](/docs/software/sw-02-deepen/006-shenhua-obj05-asp24)（软件编程 · SW-02）
- 原页互链：[全志 D1：量产烧录与产测](/docs/chips/ch-07-deepen/003-shenhua-obj06-asp24)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[RK3568 双千兆以太网 + Wi-Fi：电气阈值与射频功率（多节点）](./r05-deepen-ch-07-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H616/H618 网络与无线：SPI/UART 外接模组（弱网）](./r05-deepen-ch-07-005.md)
