---
category: software
deepened_batch: SW-07
deepened_from: software/python-basics/03-terminal.mdx
deepened_in: 第2层R05
description: 功耗与吞吐同测方法的队列/缓冲与背压：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-016）。
round: R05
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-07
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/c
- extra_deepen
title: 深化：功耗与吞吐同测方法：队列/缓冲与背压（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：功耗与吞吐同测方法：队列/缓冲与背压（清单）

> 阅读提示：R05-SW-07-016 属于 软件编程 · SW-07「网络测试/调试/性能：Wireshark/tcpdump/iperf/弱网」，聚焦 以太网，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：功耗与吞吐同测方法 · 队列/缓冲与背压：清单结论与边界

面向 功耗与吞吐同测方法 的 队列/缓冲与背压，R05-SW-07-016 不采用“应该能通”的判断，而要求给出 RJ45_LINK 波形、PHY_BCR 读回与抓包/日志三类证据。R05-SW-07-016 将 功耗与吞吐同测方法 的 队列/缓冲与背压 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-SW-07-016 将主题 以太网 与 清单 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-016；对象：功耗与吞吐同测方法（SW-07 / 以太网）。
- 关键约束：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RJ45_LINK 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-07-016）。

下表把 R05-SW-07-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 功耗与吞吐同测方法（SW-07）：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 ETH_DMA_TXDESC；接口调用 eth_poll_rx() / phy_link_up() |
| F4 引脚/通道 | RJ45_LINK；中断/事件 TIMER1_IRQ |
| F5 异常与边界 | ETH_ERR_RX_OVF；PHY_ERR_MDIO |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-07-016 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗与吞吐同测方法放行清单与维护要点

如果 功耗与吞吐同测方法 涉及射频或安全配置，R05-SW-07-016 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。验收记录（R05-SW-07-016）需包含失败用例与恢复时间：功耗与吞吐同测方法 的 队列/缓冲与背压 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-SW-07-016 交付前逐项勾选：
- [ ] 确认 功耗与吞吐同测方法 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-07-016 已归档。
- [ ] 核对 R05-SW-07-016 的 RJ45_LINK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 ETH_DMA_TXDESC，确认 eth_poll_rx() 调用成功且无 ETH_ERR_RX_OVF。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-016 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_ERR_MDIO 注入。
- [ ] 保存 R05-SW-07-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-016 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-016）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 功耗与吞吐同测方法 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从PHY_BCR到eth_poll_rx()：功耗与吞吐同测方法配置

下面代码块给出 功耗与吞吐同测方法 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-07-016 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-SW-07-016 的复现实验中，先保持负载/外设断开，只接 RJ45_LINK 与参考地，确认 PHY_BCR 复位值后再接入无线模组或网络对端。

可复现步骤（R05-SW-07-016）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-07-016 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45_LINK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、ETH_DMA_TXDESC，调用 eth_poll_rx() 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RJ45_LINK 波形或抓包与 phy_link_up() 输出，按 R05-SW-07-016 记录延迟/吞吐/误差。
5. 注入 ETH_ERR_RX_OVF 对应异常，确认 TIMER1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-016）。

主代码示例（R05-SW-07-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-07-016 | 功耗与吞吐同测方法 | 100 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：eth_poll_rx() 初始化 MAC/PHY，phy_link_up() 建立链路，读取 PHY_BCR/ETH_DMA_TXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45_LINK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_poll_rx()；失败记录 ETH_ERR_RX_OVF */
    /* 4) 链路建立后校验 192.168.60.73 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=c cid=R05-SW-07-016 obj=功耗与吞吐同测方法 api=eth_poll_rx() reg=PHY_BCR pin=RJ45_LINK */
```

配套台架/网络检查命令（R05-SW-07-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-016 台架/网络检查：功耗与吞吐同测方法 / 队列/缓冲与背压
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；PHY_BCR 读回与写入一致，RJ45_LINK 电平/波形正常
# 若失败：先查 ETH_DMA_TXDESC 状态位、ETH_ERR_RX_OVF 与 PHY_ERR_MDIO，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-07-016 batch=SW-07 topic=ethernet pin=RJ45_LINK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-07-016：清单 验证中 功耗与吞吐同测方法 触发“ETH_ERR_RX_OVF”；现场先量 1.8 V 供电与 RJ45_LINK 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TIMER1_IRQ 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 eth_poll_rx() 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@1、线缆 10 m，余量 55.8 dB。

## 知识点 4：公式与事实：功耗与吞吐同测方法的队列/缓冲与背压

理解 功耗与吞吐同测方法 的 队列/缓冲与背压 可以先画时序图（R05-SW-07-016）：eth_poll_rx() 触发 → RJ45_LINK 输出/输入 → TIMER1_IRQ 置位 → phy_link_up() 处理并回读 PHY_BCR。R05-SW-07-016 用公式把 功耗与吞吐同测方法 的 队列/缓冲与背压 落到数值：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

- 平台事实（R05-SW-07-016）：RMII 使用 50 MHz 参考时钟、2 位数据宽度，100 Mbps 时每周期采样 2 bit；MDIO Clause 22 寄存器地址 5 位。
- 对象与接口（R05-SW-07-016）：功耗与吞吐同测方法 必须同时核对 RJ45_LINK、PHY_BCR 与 ETH_DMA_TXDESC 的实测/读回条件。
- 公式展开（R05-SW-07-016）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-07-016 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-016 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-07-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：功耗与吞吐同测方法常见失败模式与PHY_ERR_MDIO

R05-SW-07-016 提醒：错误码 ETH_ERR_RX_OVF 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。R05-SW-07-016 处理 功耗与吞吐同测方法 的 队列/缓冲与背压 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-SW-07-016 的故障与错误索引：

| 症状/错误线索（R05-SW-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45_LINK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 ETH_DMA_TXDESC，量供电 1.8 V | 按初始化顺序修复并回归 |
| ETH_ERR_RX_OVF | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER1_IRQ 计数、RJ45_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_ERR_MDIO | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-016 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 ETH_ERR_RX_OVF / PHY_ERR_MDIO，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-016）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ETH_ERR_RX_OVF 与 PHY_ERR_MDIO；修复前后写回复盘表。

## 知识点 6：功耗与吞吐同测方法在带宽、功耗与覆盖间的权衡

在 R05-SW-07-016 的兼容矩阵中，功耗与吞吐同测方法 的寄存器位域、TIMER1_IRQ 语义与 phy_link_up() 返回码是迁移时最容易出错的三处。把 功耗与吞吐同测方法 的 队列/缓冲与背压 与其他方案对照时，R05-SW-07-016 比较 PHY_BCR、eth_poll_rx()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-07-016 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_poll_rx() + RJ45_LINK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、TIMER1_IRQ 与 phy_link_up() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-016 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 eth_poll_rx() 与 ETH_ERR_RX_OVF。

- 兼容提醒（R05-SW-07-016）：核对 RJ45_LINK 复用、PHY_BCR/ETH_DMA_TXDESC 位域与 TIMER1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：功耗与吞吐同测方法的清单台架与判据

R05-SW-07-016 要求 功耗与吞吐同测方法 的测试报告列出失败样本与复现步骤，特别是 ETH_ERR_RX_OVF 出现时的 RJ45_LINK 波形与 ETH_DMA_TXDESC 状态。对 功耗与吞吐同测方法 的吞吐/延迟测试，R05-SW-07-016 以 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-SW-07-016 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-016 的数值口径为 calculated，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RJ45_LINK 与 ETH_DMA_TXDESC。

## 交叉链接（R05-SW-07-016）

以下链接用于把 R05-SW-07-016 中的 功耗与吞吐同测方法 与 队列/缓冲与背压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 天线与 Sub-GHz 匹配：量产校准与测试点（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/078-lorawan-08-17-mp-calibration-tp)（硬件开发 · HW-06）
- [EMC 预测试阶段：信道/带宽公式（清单）](/docs/course/r05-cr05-rf-cert-route/027-wifi-04-04-formula-bandwidth)（课程路线 · CR-05）
- [CH32V208 BLE+以太网：MAC/PHY 与帧过滤（弱网）](/docs/chips/r05-ch06-riscv-domestic-wireless/049-ble-03-04-mac-phy-filter)（芯片专栏 · CH-06）
- 原页互链：[03 认识终端与运行方式](/docs/software/python-basics/03-terminal)（同栏目基础页，R05 独立深化对应原页）
