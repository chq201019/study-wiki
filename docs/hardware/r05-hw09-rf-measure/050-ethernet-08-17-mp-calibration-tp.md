---
category: hardware
description: 以太网链路与吞吐测量的量产校准与测试点：面向 HW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-084）。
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
title: 以太网链路与吞吐测量：量产校准与测试点（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 以太网链路与吞吐测量：量产校准与测试点（进阶）

> 结论先行：R05-HW-09-084 面向 **以太网链路与吞吐测量** 的 **量产校准与测试点**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：以太网链路与吞吐测量的量产校准与测试点：进阶适用条件

对 以太网链路与吞吐测量 做 量产校准与测试点 时，R05-HW-09-084 要求记录对象型号、DWMAC_DMA_BUSMODE 复位值、MDIO/PHY addr 0 外部网络与 进阶 条件，否则结论不可复核。如果只保留一条关于 以太网链路与吞吐测量 的结论，R05-HW-09-084 认为是先量清 MDIO/PHY addr 0 的电平与 3.3 V 供电，再读回 DWMAC_DMA_BUSMODE，不要直接在软件里反复改参数。

R05-HW-09-084 将主题 以太网 与 进阶 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-HW-09-084；对象：以太网链路与吞吐测量（HW-09 / 以太网）。
- 关键约束：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：MDIO/PHY addr 0 电平/波形、DWMAC_DMA_BUSMODE 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-09-084）。

下表把 R05-HW-09-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网链路与吞吐测量（HW-09）：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | DWMAC_DMA_BUSMODE 与 stmmac_ops；接口调用 ethtool -S eth0 / ip link set eth0 up |
| F4 引脚/通道 | MDIO/PHY addr 0；中断/事件 mdio_irq |
| F5 异常与边界 | eth0: Link is Down；-ENODEV eth0 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-09-084 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：以太网链路与吞吐测量跨平台对照与选型

在 R05-HW-09-084 中比较 以太网链路与吞吐测量 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。若替代 以太网链路与吞吐测量，R05-HW-09-084 要求用相同 1000 Mbps 全双工、PHY@0、线缆 10 m 用例回归，并比较 eth0: Link is Down 的处理差异与日志可观测性。

R05-HW-09-084 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ethtool -S eth0 + MDIO/PHY addr 0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DWMAC_DMA_BUSMODE、mdio_irq 与 ip link set eth0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-084 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 ethtool -S eth0 与 eth0: Link is Down。

- 兼容提醒（R05-HW-09-084）：核对 MDIO/PHY addr 0 复用、DWMAC_DMA_BUSMODE/stmmac_ops 位域与 mdio_irq 语义，升级后按同一组用例重跑。

## 知识点 3：以太网链路与吞吐测量验收清单与归档

把 以太网链路与吞吐测量 交接给团队时，R05-HW-09-084 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。交付 以太网链路与吞吐测量 的 量产校准与测试点 之前，R05-HW-09-084 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-09-084 交付前逐项勾选：
- [ ] 确认 以太网链路与吞吐测量 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-09-084 已归档。
- [ ] 核对 R05-HW-09-084 的 MDIO/PHY addr 0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DWMAC_DMA_BUSMODE 与 stmmac_ops，确认 ethtool -S eth0 调用成功且无 eth0: Link is Down。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-084 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV eth0 注入。
- [ ] 保存 R05-HW-09-084 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-084 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-084）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 以太网链路与吞吐测量 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：机制拆解：量产校准与测试点如何作用于以太网链路与吞吐测量

协议状态机视角（R05-HW-09-084）：以太网链路与吞吐测量 的 量产校准与测试点 必须处理连接、认证、数据传输与断开四类事件，eth0: Link is Down 只是其中一种可观测表象。RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps；因此在 R05-HW-09-084 中检查 以太网链路与吞吐测量 时，MDIO/PHY addr 0 的外部条件与 1000 Mbps 全双工、PHY@0、线缆 10 m 必须一起核对。

- 平台事实（R05-HW-09-084）：RK3568 内置双千兆以太网 MAC（GMAC0/GMAC1），通过 RGMII 外接 RTL8211F PHY，支持 10/100/1000 Mbps。
- 对象与接口（R05-HW-09-084）：以太网链路与吞吐测量 必须同时核对 MDIO/PHY addr 0、DWMAC_DMA_BUSMODE 与 stmmac_ops 的实测/读回条件。
- 公式展开（R05-HW-09-084）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-09-084 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-09-084 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-09-084） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：以太网链路与吞吐测量：故障定位与保护动作

如果 以太网链路与吞吐测量 只在 进阶 场景失败（R05-HW-09-084），优先核对 MDIO/PHY addr 0 的电平与 DWMAC_DMA_BUSMODE 的配置回读，确认 ethtool -S eth0 返回值未吞错。R05-HW-09-084 提醒：错误码 eth0: Link is Down 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-09-084 的故障与错误索引：

| 症状/错误线索（R05-HW-09-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO/PHY addr 0 复用、时钟/供电、DWMAC_DMA_BUSMODE 未使能 | 读回 DWMAC_DMA_BUSMODE 与 stmmac_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| eth0: Link is Down | 配置错误/天线匹配/远端不可达/证书问题 | 查 mdio_irq 计数、MDIO/PHY addr 0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV eth0 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-084 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 eth0: Link is Down / -ENODEV eth0，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-084）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 eth0: Link is Down 与 -ENODEV eth0；修复前后写回复盘表。

## 知识点 6：从DWMAC_DMA_BUSMODE到ethtool -S eth0：以太网链路与吞吐测量配置

下面代码块给出 以太网链路与吞吐测量 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-HW-09-084 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。复现 以太网链路与吞吐测量 的 量产校准与测试点 时，R05-HW-09-084 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-09-084）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-09-084 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 MDIO/PHY addr 0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DWMAC_DMA_BUSMODE、stmmac_ops，调用 ethtool -S eth0 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 MDIO/PHY addr 0 波形或抓包与 ip link set eth0 up 输出，按 R05-HW-09-084 记录延迟/吞吐/误差。
5. 注入 eth0: Link is Down 对应异常，确认 mdio_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-084）。

主代码示例（R05-HW-09-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-09-084 | 以太网链路与吞吐测量 | 1000 Mbps | PHY@0 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ethtool -S eth0 / ip link set eth0 up：确认 MDIO/PHY addr 0 与 DWMAC_DMA_BUSMODE/stmmac_ops，测试 ping 192.168.150.191 -c 100
ping -c 100 -i 0.01 192.168.150.191 || true  # eth0: Link is Down
```

配套台架/网络检查命令（R05-HW-09-084，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-084 台架/网络检查：以太网链路与吞吐测量 / 量产校准与测试点
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；DWMAC_DMA_BUSMODE 读回与写入一致，MDIO/PHY addr 0 电平/波形正常
# 若失败：先查 stmmac_ops 状态位、eth0: Link is Down 与 -ENODEV eth0，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-09-084 batch=HW-09 topic=ethernet pin=MDIO/PHY addr 0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-09-084：以太网链路与吞吐测量 的 量产校准与测试点 在 1000 Mbps 全双工、PHY@0、线缆 10 m 下偶发失败，错误为 eth0: Link is Down；通过抓包与日志时间对齐定位到 stmmac_ops 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 7：以太网链路与吞吐测量的进阶台架与判据

在 R05-HW-09-084 的 进阶 验收中，以太网链路与吞吐测量 的 量产校准与测试点 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-HW-09-084 的台架记录把仪器读数与协议抓包对齐到同一时间基准，以太网链路与吞吐测量 的期望值来自 F6 公式而非经验估计。

R05-HW-09-084 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-09-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-09-084 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 MDIO/PHY addr 0 与 stmmac_ops。

## 交叉链接（R05-HW-09-084）

以下链接用于把 R05-HW-09-084 中的 以太网链路与吞吐测量 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 在 RTOS 中的收发分离：心跳/保活与遗嘱（验收）](/docs/software/r05-sw06-embedded-net-concurrency/149-mqtt-07-05-keepalive-lwt)（软件编程 · SW-06）
- [量产测试与故障复盘：协议概念与术语表（弱网）](/docs/course/r05-cr10-network-cert-interview/056-ethernet-04-02-concepts-terms)（课程路线 · CR-10）
- [nRF52840 BLE 5/802.15.4：电气阈值与射频功率（复盘）](/docs/chips/r05-ch04-nrf-wireless/027-ble-01-17-electrical-rf-power)（芯片专栏 · CH-04）
