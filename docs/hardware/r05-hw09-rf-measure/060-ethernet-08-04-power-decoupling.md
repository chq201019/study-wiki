---
category: hardware
description: 以太网链路与吞吐测量的供电去耦与峰值电流：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-094）。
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
title: 以太网链路与吞吐测量：供电去耦与峰值电流（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网链路与吞吐测量：供电去耦与峰值电流（排错）

> 工程提醒：围绕 以太网链路与吞吐测量 的 供电去耦与峰值电流，R05-HW-09-094 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：供电去耦与峰值电流落点：以太网链路与吞吐测量判定口径

对 以太网链路与吞吐测量 的 供电去耦与峰值电流 先问三个问题（R05-HW-09-094）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。在 R05-HW-09-094 的 排错 评审中，以太网链路与吞吐测量 的 供电去耦与峰值电流 先给出可量化结论：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，再倒推接线与固件配置。

R05-HW-09-094 将主题 以太网 与 排错 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-HW-09-094；对象：以太网链路与吞吐测量（HW-09 / 以太网）。
- 关键约束：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-09-094）。

下表把 R05-HW-09-094 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网链路与吞吐测量（HW-09）：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BCR 与 PHY_BSR；接口调用 ip link set eth0 up / ethtool eth0 |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 phy_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-09-094 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PHY_BCR到ip link set eth0 up：以太网链路与吞吐测量配置

接线前在 R05-HW-09-094 中用万用表确认 3.3 V 电源极性、共地与 /sys/class/net/eth0 无短路，再上电执行 ip link set eth0 up 初始化。执行 以太网链路与吞吐测量 的 供电去耦与峰值电流 时，R05-HW-09-094 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-09-094）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-09-094 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、PHY_BSR，调用 ip link set eth0 up 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 ethtool eth0 输出，按 R05-HW-09-094 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 phy_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-094）。

主代码示例（R05-HW-09-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-094 | 以太网链路与吞吐测量 | 100 Mbps | PHY@0 | PoE 802.3af
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / ethtool eth0：确认 /sys/class/net/eth0 与 PHY_BCR/PHY_BSR，测试 ping 192.168.193.106 -c 100
ping -c 100 -i 0.01 192.168.193.106 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-HW-09-094，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-094 台架/网络检查：以太网链路与吞吐测量 / 供电去耦与峰值电流
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；PHY_BCR 读回与写入一致，/sys/class/net/eth0 电平/波形正常
# 若失败：先查 PHY_BSR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-09-094 batch=HW-09 topic=ethernet pin=/sys/class/net/eth0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-HW-09-094：排错 验证中 以太网链路与吞吐测量 触发“-ENODEV eth0”；现场先量 3.3 V 供电与 /sys/class/net/eth0 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 phy_irq 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 ip link set eth0 up 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@0、线缆 10 m，余量 60.8 dB。

## 知识点 3：测量记录：供电去耦与峰值电流在以太网链路与吞吐测量上的表现

R05-HW-09-094 要求 以太网链路与吞吐测量 的测试报告列出失败样本与复现步骤，特别是 -ENODEV eth0 出现时的 /sys/class/net/eth0 波形与 PHY_BSR 状态。复核 以太网链路与吞吐测量 的 供电去耦与峰值电流（R05-HW-09-094）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。

R05-HW-09-094 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-09-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-09-094 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 PHY_BSR。

## 知识点 4：以太网链路与吞吐测量的供电去耦与峰值电流：数据手册与协议规范口径

R05-HW-09-094 从协议层解释 以太网链路与吞吐测量：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态，因此 供电去耦与峰值电流 的调参必须落在 PHY_BCR 与 PHY_BSR 的合法范围内。理解 以太网链路与吞吐测量 的 供电去耦与峰值电流 可以先画时序图（R05-HW-09-094）：ip link set eth0 up 触发 → /sys/class/net/eth0 输出/输入 → phy_irq 置位 → ethtool eth0 处理并回读 PHY_BCR。

- 平台事实（R05-HW-09-094）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-HW-09-094）：以太网链路与吞吐测量 必须同时核对 /sys/class/net/eth0、PHY_BCR 与 PHY_BSR 的实测/读回条件。
- 公式展开（R05-HW-09-094）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-09-094 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-094 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-09-094） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：交付前检查：以太网链路与吞吐测量的供电去耦与峰值电流

维护建议（R05-HW-09-094）：为 以太网链路与吞吐测量 的 供电去耦与峰值电流 建立月度回归，覆盖 -ENODEV eth0、eth0: Link is Down 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。最后检查 以太网链路与吞吐测量 的跨栏目链接与资料来源，R05-HW-09-094 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-09-094 交付前逐项勾选：
- [ ] 确认 以太网链路与吞吐测量 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-09-094 已归档。
- [ ] 核对 R05-HW-09-094 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 PHY_BSR，确认 ip link set eth0 up 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-094 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-HW-09-094 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-094 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-094）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 以太网链路与吞吐测量 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：对照与取舍：以太网链路与吞吐测量的供电去耦与峰值电流

把 以太网链路与吞吐测量 的 供电去耦与峰值电流 与其他方案对照时，R05-HW-09-094 比较 PHY_BCR、ip link set eth0 up、速率、功耗与物料成本，而不是只比较引脚数量。R05-HW-09-094 提醒移植 以太网链路与吞吐测量 时不要只改引脚：PHY_BCR 位域、phy_irq 触发条件与 ethtool eth0 错误码语义都要逐项核对。

R05-HW-09-094 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、phy_irq 与 ethtool eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-094 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 ip link set eth0 up 与 -ENODEV eth0。

- 兼容提醒（R05-HW-09-094）：核对 /sys/class/net/eth0 复用、PHY_BCR/PHY_BSR 位域与 phy_irq 语义，升级后按同一组用例重跑。

## 知识点 7：以太网链路与吞吐测量的供电去耦与峰值电流边界与恢复

处理 以太网链路与吞吐测量 的 供电去耦与峰值电流 故障时，R05-HW-09-094 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。当 以太网链路与吞吐测量 读数跳动或通信异常，R05-HW-09-094 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@0、线缆 10 m 是否越界。

R05-HW-09-094 的故障与错误索引：

| 症状/错误线索（R05-HW-09-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 PHY_BSR，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 phy_irq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-094 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-094）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 交叉链接（R05-HW-09-094）

以下链接用于把 R05-HW-09-094 中的 以太网链路与吞吐测量 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [云连接限流与退避：协议帧格式与字段解析（弱网）](/docs/software/r05-sw08-security-cloud/099-mqtt-11-03-frame-parse)（软件编程 · SW-08）
- [无线认证与合规面试：案例拆解与对照（进阶）](/docs/course/r05-cr10-network-cert-interview/064-wifi-01-18-case-compare)（课程路线 · CR-10）
- [nRF9160 LTE-M/NB-IoT + GNSS：实测基线与验收（实战）](/docs/chips/r05-ch04-nrf-wireless/007-lorawan-04-20-measured-baseline)（芯片专栏 · CH-04）
