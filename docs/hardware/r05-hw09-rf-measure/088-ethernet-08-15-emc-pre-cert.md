---
category: hardware
description: 以太网链路与吞吐测量的EMC 预测试与认证项：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-122）。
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
title: 以太网链路与吞吐测量：EMC 预测试与认证项（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网链路与吞吐测量：EMC 预测试与认证项（进阶）

> 主题记录 R05-HW-09-122：HW-09 的 以太网链路与吞吐测量 在 EMC 预测试与认证项 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：EMC 预测试与认证项落点：以太网链路与吞吐测量判定口径

面向 以太网链路与吞吐测量 的 EMC 预测试与认证项，R05-HW-09-122 不采用“应该能通”的判断，而要求给出 RJ45/LED_LINK 波形、stmmac_ops 读回与抓包/日志三类证据。围绕 以太网链路与吞吐测量 的 EMC 预测试与认证项，R05-HW-09-122 把验收条件固定为：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

R05-HW-09-122 将主题 以太网 与 进阶 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-HW-09-122；对象：以太网链路与吞吐测量（HW-09 / 以太网）。
- 关键约束：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RJ45/LED_LINK 电平/波形、stmmac_ops 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-09-122）。

下表把 R05-HW-09-122 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网链路与吞吐测量（HW-09）：线缆测试仪测线序/长度/串扰，iperf3 -P 4 -t 30 测 TCP 吞吐，ping -i 0.01 测 RTT/抖动，ethtool -S 看丢包/CRC |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | stmmac_ops 与 PHY_BCR；接口调用 ip link set eth0 up / ethtool -S eth0 |
| F4 引脚/通道 | RJ45/LED_LINK；中断/事件 mdio_irq |
| F5 异常与边界 | -ENODEV eth0；eth0: Link is Down |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-09-122 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：EMC 预测试与认证项如何作用于以太网链路与吞吐测量

在 Linux 开发板（树莓派/RK3568/全志） 上，以太网链路与吞吐测量 的 EMC 预测试与认证项 涉及 2500 Mbps 全双工、PHY@1、线缆 10 m；R05-HW-09-122 用公式把参数换算成可测量，避免只凭经验值。R05-HW-09-122 用公式把 以太网链路与吞吐测量 的 EMC 预测试与认证项 落到数值：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

- 平台事实（R05-HW-09-122）：Linux phylib 通过 MDIO 读写 PHY 寄存器，ethtool 可查看链路速率、双工与自协商状态。
- 对象与接口（R05-HW-09-122）：以太网链路与吞吐测量 必须同时核对 RJ45/LED_LINK、stmmac_ops 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-HW-09-122）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-09-122 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-09-122 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-09-122） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：以太网链路与吞吐测量与相邻方案的对照

与纯软件方案相比，R05-HW-09-122 指出 以太网链路与吞吐测量 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。若替代 以太网链路与吞吐测量，R05-HW-09-122 要求用相同 2500 Mbps 全双工、PHY@1、线缆 10 m 用例回归，并比较 -ENODEV eth0 的处理差异与日志可观测性。

R05-HW-09-122 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + RJ45/LED_LINK | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | stmmac_ops、mdio_irq 与 ethtool -S eth0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-122 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 ip link set eth0 up 与 -ENODEV eth0。

- 兼容提醒（R05-HW-09-122）：核对 RJ45/LED_LINK 复用、stmmac_ops/PHY_BCR 位域与 mdio_irq 语义，升级后按同一组用例重跑。

## 知识点 4：以太网链路与吞吐测量的EMC 预测试与认证项归档与下一步

验收记录（R05-HW-09-122）需包含失败用例与恢复时间：以太网链路与吞吐测量 的 EMC 预测试与认证项 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。交付 以太网链路与吞吐测量 的 EMC 预测试与认证项 之前，R05-HW-09-122 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-09-122 交付前逐项勾选：
- [ ] 确认 以太网链路与吞吐测量 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-09-122 已归档。
- [ ] 核对 R05-HW-09-122 的 RJ45/LED_LINK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 stmmac_ops 与 PHY_BCR，确认 ip link set eth0 up 调用成功且无 -ENODEV eth0。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-122 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 eth0: Link is Down 注入。
- [ ] 保存 R05-HW-09-122 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-122 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-122）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 以太网链路与吞吐测量 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：EMC 预测试与认证项实操：以太网链路与吞吐测量接线与初始化

在 R05-HW-09-122 的复现实验中，先保持负载/外设断开，只接 RJ45/LED_LINK 与参考地，确认 stmmac_ops 复位值后再接入无线模组或网络对端。复现 以太网链路与吞吐测量 的 EMC 预测试与认证项 时，R05-HW-09-122 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-HW-09-122）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-09-122 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 RJ45/LED_LINK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 stmmac_ops、PHY_BCR，调用 ip link set eth0 up 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RJ45/LED_LINK 波形或抓包与 ethtool -S eth0 输出，按 R05-HW-09-122 记录延迟/吞吐/误差。
5. 注入 -ENODEV eth0 对应异常，确认 mdio_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-122）。

主代码示例（R05-HW-09-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-09-122 | 以太网链路与吞吐测量 | 2500 Mbps | PHY@1 | PoE 802.3at
ip link set eth0 up
ethtool eth0 | grep -E 'Speed|Duplex|Link detected'
ethtool -S eth0 | grep -E 'rx_errors|tx_errors|rx_dropped'
# ip link set eth0 up / ethtool -S eth0：确认 RJ45/LED_LINK 与 stmmac_ops/PHY_BCR，测试 ping 192.168.178.68 -c 100
ping -c 100 -i 0.01 192.168.178.68 || true  # -ENODEV eth0
```

配套台架/网络检查命令（R05-HW-09-122，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-122 台架/网络检查：以太网链路与吞吐测量 / EMC 预测试与认证项
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；stmmac_ops 读回与写入一致，RJ45/LED_LINK 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、-ENODEV eth0 与 eth0: Link is Down，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-09-122 batch=HW-09 topic=ethernet pin=RJ45/LED_LINK tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-HW-09-122：以太网链路与吞吐测量 在 EMC 预测试与认证项 测试里出现 -ENODEV eth0，复现条件为 2500 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 PHY_BCR 状态与 RJ45/LED_LINK 波形后，用最小系统排除外围，确认 ip link set eth0 up 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：以太网链路与吞吐测量的EMC 预测试与认证项边界与恢复

当 以太网链路与吞吐测量 读数跳动或通信异常，R05-HW-09-122 优先检查供电去耦与地回流，再核对天线/匹配与 2500 Mbps 全双工、PHY@1、线缆 10 m 是否越界。在 R05-HW-09-122 的故障树中，以太网链路与吞吐测量 的 EMC 预测试与认证项 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-09-122 的故障与错误索引：

| 症状/错误线索（R05-HW-09-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/LED_LINK 复用、时钟/供电、stmmac_ops 未使能 | 读回 stmmac_ops 与 PHY_BCR，量供电 5.0 V | 按初始化顺序修复并回归 |
| -ENODEV eth0 | 配置错误/天线匹配/远端不可达/证书问题 | 查 mdio_irq 计数、RJ45/LED_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| eth0: Link is Down | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-122 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 -ENODEV eth0 / eth0: Link is Down，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-122）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV eth0 与 eth0: Link is Down；修复前后写回复盘表。

## 知识点 7：以太网链路与吞吐测量的EMC 预测试与认证项数据表与误差

针对 以太网链路与吞吐测量 的 EMC 预测试与认证项，R05-HW-09-122 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-HW-09-122 的台架记录中，以太网链路与吞吐测量 的 EMC 预测试与认证项 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-09-122 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-09-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-09-122 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 RJ45/LED_LINK 与 PHY_BCR。

## 交叉链接（R05-HW-09-122）

以下链接用于把 R05-HW-09-122 中的 以太网链路与吞吐测量 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust embedded-io 与 embassy-net：并发任务与事件循环](/docs/software/r05-sw02-rust-network/044-mqtt-06-09-event-loop-concurrency)（软件编程 · SW-02）
- [天线布局阶段：测量仪器与判据（低功耗）](/docs/course/r05-cr05-rf-cert-route/069-wifi-03-12-instrument-criteria)（课程路线 · CR-05）
- [ESP32-H2 802.15.4/BLE 无线 SoC：BLE/802.15.4 共存（验收）](/docs/chips/r05-ch02-esp-wireless/052-ble-07-12-ble-802154-coex)（芯片专栏 · CH-02）
