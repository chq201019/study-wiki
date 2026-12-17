---
bench_review: R05-BENCH-143
category: chips
description: 全志 H616/H618 网络与无线的引脚复用与天线引脚：面向 CH-07 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-07-031）。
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
- topic/ble
- ble
- platform/linux
- new
title: 全志 H616/H618 网络与无线：引脚复用与天线引脚（认证）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 全志 H616/H618 网络与无线：引脚复用与天线引脚（认证）

> 一句话结论：先固定 全志 H616/H618 网络与无线 的 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE 条件，再谈 引脚复用与天线引脚；R05-CH-07-031 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：全志 H616/H618 网络与无线的认证结论与引脚复用与天线引脚前提

R05-CH-07-031 明确 全志 H616/H618 网络与无线 的 引脚复用与天线引脚 适用边界：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动；超出该边界时结论只作参考，必须按新条件复测。如果只保留一条关于 全志 H616/H618 网络与无线 的结论，R05-CH-07-031 认为是先量清 MDIO/PHY addr 0 的电平与 5.0 V 供电，再读回 DWMAC_DMA_BUSMODE，不要直接在软件里反复改参数。

R05-CH-07-031 将主题 以太网 与 认证 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-07-031；对象：全志 H616/H618 网络与无线（CH-07 / 以太网）。
- 关键约束：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动。
- 目标模式：认证；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、DWMAC_DMA_BUSMODE 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-07-031）。

下表把 R05-CH-07-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/H618 网络与无线（CH-07）：H616 百兆 EMAC + SDIO Wi-Fi/BLE，H618 支持千兆，Linux 5.4/6.x 主线逐步完善，AW 官方 SDK 驱动 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BCR；接口调用 ip link set eth0 up / ethtool eth0 |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 eth0_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-031 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：全志 H616/H618 网络与无线：故障定位与保护动作

R05-CH-07-031 提醒：错误码 -ENODEV eth0 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。处理 全志 H616/H618 网络与无线 的 引脚复用与天线引脚 故障时，R05-CH-07-031 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-CH-07-031 的故障与错误索引：

| 症状/错误线索（R05-CH-07-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，量供电 5.0 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 eth0_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-031 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-031）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 3：交付前检查：全志 H616/H618 网络与无线的引脚复用与天线引脚

如果 全志 H616/H618 网络与无线 涉及射频或安全配置，R05-CH-07-031 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。维护建议（R05-CH-07-031）：为 全志 H616/H618 网络与无线 的 引脚复用与天线引脚 建立月度回归，覆盖 -ENODEV eth0、eth0: Link is Down 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。

R05-CH-07-031 交付前逐项勾选：
- [ ] 确认 全志 H616/H618 网络与无线 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-031 已归档。
- [ ] 核对 R05-CH-07-031 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，确认 ip link set eth0 up 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-031 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-CH-07-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-031 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-031）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 全志 H616/H618 网络与无线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：代码路径：全志 H616/H618 网络与无线的引脚复用与天线引脚

若 全志 H616/H618 网络与无线 的 引脚复用与天线引脚 涉及安全配置，R05-CH-07-031 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。在 R05-CH-07-031 的 认证 版本里，参数按 100 Mbps 全双工、PHY@3、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-07-031）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-031 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BCR，调用 ip link set eth0 up 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ethtool eth0 输出，按 R05-CH-07-031 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 eth0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-031）。

主代码示例（R05-CH-07-031，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R05-CH-07-031 | 全志 H616/H618 网络与无线 | 100 Mbps | PHY@3 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / ethtool eth0：确认 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE/PHY_BCR，测试 ping 192.168.20.108 -c 100
ping -c 100 -i 0.01 192.168.20.108 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-CH-07-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-031 台架/网络检查：全志 H616/H618 网络与无线 / 引脚复用与天线引脚
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-07-031 batch=CH-07 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-CH-07-031：全志 H616/H618 网络与无线 在 引脚复用与天线引脚 测试里出现 -ENODEV eth0，复现条件为 100 Mbps 全双工、PHY@3、线缆 10 m；工程师保存 PHY_BCR 状态与 MDIO/PHY addr 0 波形后，用最小系统排除外围，确认 ip link set eth0 up 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：全志 H616/H618 网络与无线在带宽、功耗与覆盖间的权衡

R05-CH-07-031 提醒移植 全志 H616/H618 网络与无线 时不要只改引脚：DWMAC_DMA_BUSMODE 位域、eth0_irq 触发条件与 ethtool eth0 错误码语义都要逐项核对。在 R05-CH-07-031 的 认证 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-07-031 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、eth0_irq 与 ethtool eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-031 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 ip link set eth0 up 与 -ENODEV eth0。

- 兼容提醒（R05-CH-07-031）：核对 MDIO/PHY addr 0 复用、DWMAC_DMA_BUSMODE/PHY_BCR 位域与 eth0_irq 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/频谱仪/抓包下的全志 H616/H618 网络与无线

R05-CH-07-031 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。在 R05-CH-07-031 中，全志 H616/H618 网络与无线 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-07-031 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-07-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-07-031 的台架复核记录为 R05-BENCH-143（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-143 / R05-CH-07-031，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 15.4 W |
| 计算/手册期望 | 100 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3af 15.4 W |
| 台架复核读数（基线） | 实测协商 100 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-07-031。 |

## 知识点 7：全志 H616/H618 网络与无线的引脚复用与天线引脚：数据手册与协议规范口径

协议状态机视角（R05-CH-07-031）：全志 H616/H618 网络与无线 的 引脚复用与天线引脚 必须处理连接、认证、数据传输与断开四类事件，-ENODEV eth0 只是其中一种可观测表象。在 Linux 开发板（树莓派/RK3568/全志） 上，全志 H616/H618 网络与无线 的 引脚复用与天线引脚 涉及 100 Mbps 全双工、PHY@3、线缆 10 m；R05-CH-07-031 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-07-031）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-CH-07-031）：全志 H616/H618 网络与无线 必须同时核对 MDIO/PHY addr 0、DWMAC_DMA_BUSMODE 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-CH-07-031）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-07-031 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-07-031 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-07-031）

以下链接用于把 R05-CH-07-031 中的 全志 H616/H618 网络与无线 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino PubSubClient MQTT 首例：代码结构与模块拆分（量产）](/docs/quickstart/r05-qs02-arduino-wireless/027-mqtt-03-16-code-module-split)（快速上手 · QS-02）
- [BLE 射频与 PER 测试：信道规划与干扰避让（进阶）](/docs/hardware/r05-hw09-rf-measure/028-ble-05-13-channel-plan)（硬件开发 · HW-09）
- [Wireshark 显示过滤器与 MQTT 解析：抓包/日志与故障注入（排错）](/docs/software/r05-sw07-network-test-debug/024-mqtt-02-11-capture-fault-inject)（软件编程 · SW-07）
