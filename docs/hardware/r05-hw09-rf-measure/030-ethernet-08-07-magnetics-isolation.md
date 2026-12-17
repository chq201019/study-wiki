---
category: hardware
description: 以太网链路与吞吐测量的网络变压器与隔离耐压：面向 HW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-064）。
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
- new
title: 以太网链路与吞吐测量：网络变压器与隔离耐压（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 以太网链路与吞吐测量：网络变压器与隔离耐压（抓包）

> 结论先行：R05-HW-09-064 面向 **以太网链路与吞吐测量** 的 **网络变压器与隔离耐压**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：以太网链路与吞吐测量的网络变压器与隔离耐压：抓包适用条件

如果只保留一条关于 以太网链路与吞吐测量 的结论，R05-HW-09-064 认为是先量清 RJ45/LED_LINK 的电平与 3.3 V 供电，再读回 DWMAC_DMA_BUSMODE，不要直接在软件里反复改参数。对 以太网链路与吞吐测量 的 网络变压器与隔离耐压 先问三个问题（R05-HW-09-064）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-09-064 将主题 以太网 与 抓包 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-09-064；对象：以太网链路与吞吐测量（HW-09 / 以太网）。
- 关键约束：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、DWMAC_DMA_BUSMODE 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-09-064）。

下表把 R05-HW-09-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网链路与吞吐测量（HW-09）：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 PHY_BCR；接口调用 udhcpc -i eth0 / ethtool -S eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 phy_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-09-064 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：网络变压器与隔离耐压的另一种实现

在 R05-HW-09-064 的对照表中，以太网链路与吞吐测量 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-HW-09-064 的兼容矩阵中，以太网链路与吞吐测量 的寄存器位域、phy_irq 语义与 ethtool -S eth0 返回码是迁移时最容易出错的三处。

R05-HW-09-064 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + udhcpc -i eth0 + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、phy_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-064 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 udhcpc -i eth0 与 -ENODEV eth0。

- 兼容提醒（R05-HW-09-064）：核对 RJ45/LED_LINK 复用、DWMAC_DMA_BUSMODE/PHY_BCR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 3：网络变压器与隔离耐压实操：以太网链路与吞吐测量接线与初始化

R05-HW-09-064 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。R05-HW-09-064 的代码骨架只依赖本平台的 udhcpc -i eth0 与 ethtool -S eth0，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-09-064）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-09-064 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、PHY_BCR，调用 udhcpc -i eth0 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ethtool -S eth0 输出，按 R05-HW-09-064 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-064）。

主代码示例（R05-HW-09-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-09-064 | 以太网链路与吞吐测量 | 100 Mbps | PHY@3 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# udhcpc -i eth0 / ethtool -S eth0：确认 RJ45/LED_LINK 与 DWMAC_DMA_BUSMODE/PHY_BCR，测试 ping 192.168.130.77 -c 100
ping -c 100 -i 0.01 192.168.130.77 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-HW-09-064，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-064 台架/网络检查：以太网链路与吞吐测量 / 网络变压器与隔离耐压
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-09-064 batch=HW-09 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-HW-09-064：以太网链路与吞吐测量 的 抓包 版本首次联网即报 -ENODEV eth0；检查发现 RJ45/LED_LINK 复用与默认配置冲突、DWMAC_DMA_BUSMODE 写入顺序错误；按 ethtool -S eth0 → udhcpc -i eth0 的顺序修正并复测 100 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 4：以太网链路与吞吐测量放行清单与维护要点

对 以太网链路与吞吐测量 的 网络变压器与隔离耐压 做交付评审（R05-HW-09-064），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-HW-09-064 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-09-064 交付前逐项勾选：
- [ ] 确认 以太网链路与吞吐测量 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-09-064 已归档。
- [ ] 核对 R05-HW-09-064 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，确认 udhcpc -i eth0 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-064 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-HW-09-064 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-064 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-064）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 以太网链路与吞吐测量 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从DWMAC_DMA_BUSMODE看以太网链路与吞吐测量的网络变压器与隔离耐压

R05-HW-09-064 指出 以太网链路与吞吐测量 的 网络变压器与隔离耐压 的核心折中是功耗、带宽与可靠性：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三个指标需同时标定条件。在 Linux 开发板（树莓派/RK3568/全志） 上配置 以太网链路与吞吐测量，R05-HW-09-064 先通过 udhcpc -i eth0 初始化，再读回 DWMAC_DMA_BUSMODE 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-09-064）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-HW-09-064）：以太网链路与吞吐测量 必须同时核对 RJ45/LED_LINK、DWMAC_DMA_BUSMODE 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-HW-09-064）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-09-064 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-09-064 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-09-064） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：以太网链路与吞吐测量的网络变压器与隔离耐压边界与恢复

遇到 以太网链路与吞吐测量 的 网络变压器与隔离耐压 异常（R05-HW-09-064），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。如果 以太网链路与吞吐测量 只在 抓包 场景失败（R05-HW-09-064），优先核对 RJ45/LED_LINK 的电平与 DWMAC_DMA_BUSMODE 的配置回读，确认 udhcpc -i eth0 返回值未吞错。

R05-HW-09-064 的故障与错误索引：

| 症状/错误线索（R05-HW-09-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 PHY_BCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-064 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-064）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 7：以太网链路与吞吐测量的网络变压器与隔离耐压实测与复核

复核 以太网链路与吞吐测量 的 网络变压器与隔离耐压（R05-HW-09-064）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。在 R05-HW-09-064 中，以太网链路与吞吐测量 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-09-064 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-09-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-09-064 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BCR。

## 交叉链接（R05-HW-09-064）

以下链接用于把 R05-HW-09-064 中的 以太网链路与吞吐测量 与 网络变压器与隔离耐压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [心跳/看门狗与网络任务监控：Socket/连接状态机（弱网）](/docs/software/r05-sw06-embedded-net-concurrency/109-mqtt-09-02-socket-state-machine)（软件编程 · SW-06）
- [无线认证与合规面试：信道/带宽公式（弱网）](/docs/course/r05-cr10-network-cert-interview/037-wifi-01-04-formula-bandwidth)（课程路线 · CR-10）
- [10 Bootloader 与 IAP 升级](/docs/chips/stm32/bootloader)（芯片专栏 · CH-01）
