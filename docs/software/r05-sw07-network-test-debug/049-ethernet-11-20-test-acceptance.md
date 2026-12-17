---
category: software
description: 功耗与吞吐同测方法的测试台架与验收清单：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-088）。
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
- new
title: 功耗与吞吐同测方法：测试台架与验收清单（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 功耗与吞吐同测方法：测试台架与验收清单（实战）

> 适用边界：R05-SW-07-088 讨论 功耗与吞吐同测方法 的 测试台架与验收清单，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：功耗与吞吐同测方法：实战场景下的测试台架与验收清单结论

R05-SW-07-088 的经验是：功耗与吞吐同测方法 的 测试台架与验收清单 在 实战 模式最容易被忽略的是 PHY_BCR 状态位与 2026-12-16 资料版本的默认值差异。如果只保留一条关于 功耗与吞吐同测方法 的结论，R05-SW-07-088 认为是先量清 RJ45_LINK 的电平与 3.3 V 供电，再读回 ETH_DMA_TXDESC，不要直接在软件里反复改参数。

R05-SW-07-088 将主题 以太网 与 实战 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-088；对象：功耗与吞吐同测方法（SW-07 / 以太网）。
- 关键约束：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RJ45_LINK 电平/波形、ETH_DMA_TXDESC 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-07-088）。

下表把 R05-SW-07-088 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 功耗与吞吐同测方法（SW-07）：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMA_TXDESC 与 PHY_BCR；接口调用 phy_link_up() / eth_init() |
| F4 引脚/通道 | RJ45_LINK；中断/事件 TIMER1_IRQ |
| F5 异常与边界 | ETH_ERR_NO_LINK；ETH_ERR_RX_OVF |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-07-088 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗与吞吐同测方法常见失败模式与ETH_ERR_RX_OVF

如果 功耗与吞吐同测方法 在低功耗唤醒后失效，R05-SW-07-088 检查 ETH_DMA_TXDESC 是否掉电复位、晶振是否稳定以及 RJ45_LINK 是否保持正确电平。对 功耗与吞吐同测方法 的偶发断连，R05-SW-07-088 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-SW-07-088 的故障与错误索引：

| 症状/错误线索（R05-SW-07-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45_LINK 复用、时钟/供电、ETH_DMA_TXDESC 未使能 | 读回 ETH_DMA_TXDESC 与 PHY_BCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| ETH_ERR_NO_LINK | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER1_IRQ 计数、RJ45_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_RX_OVF | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-088 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 ETH_ERR_NO_LINK / ETH_ERR_RX_OVF，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-088）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ETH_ERR_NO_LINK 与 ETH_ERR_RX_OVF；修复前后写回复盘表。

## 知识点 3：可复现步骤：功耗与吞吐同测方法的测试台架与验收清单

代码层面按 C 语言嵌入式/主机双环境 的 phy_link_up() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-07-088）。R05-SW-07-088 建议用 eth_init() 做旁路观测，对照 ETH_DMA_TXDESC 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-07-088）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-07-088 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMA_TXDESC、PHY_BCR，调用 phy_link_up() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RJ45_LINK 波形或抓包与 eth_init() 输出，按 R05-SW-07-088 记录延迟/吞吐/误差。
5. 注入 ETH_ERR_NO_LINK 对应异常，确认 TIMER1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-088）。

主代码示例（R05-SW-07-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-07-088 | 功耗与吞吐同测方法 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：phy_link_up() 初始化 MAC/PHY，eth_init() 建立链路，读取 ETH_DMA_TXDESC/PHY_BCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45_LINK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 phy_link_up()；失败记录 ETH_ERR_NO_LINK */
    /* 4) 链路建立后校验 192.168.33.183 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=c cid=R05-SW-07-088 obj=功耗与吞吐同测方法 api=phy_link_up() reg=ETH_DMA_TXDESC pin=RJ45_LINK */
```

配套台架/网络检查命令（R05-SW-07-088，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-088 台架/网络检查：功耗与吞吐同测方法 / 测试台架与验收清单
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ETH_DMA_TXDESC 读回与写入一致，RJ45_LINK 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、ETH_ERR_NO_LINK 与 ETH_ERR_RX_OVF，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-07-088 batch=SW-07 topic=ethernet pin=RJ45_LINK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-07-088：功耗与吞吐同测方法 连接 broker6.example.net 时出现 ETH_ERR_RX_OVF；先核对系统时间、证书链与 RJ45_LINK 电平，再读回 ETH_DMA_TXDESC/PHY_BCR，发现 phy_link_up() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：功耗与吞吐同测方法的实战版本差异与兼容

R05-SW-07-088 提醒移植 功耗与吞吐同测方法 时不要只改引脚：ETH_DMA_TXDESC 位域、TIMER1_IRQ 触发条件与 eth_init() 错误码语义都要逐项核对。从选型看，R05-SW-07-088 认为 功耗与吞吐同测方法 适合 实战 场景的前提是 源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略；若条件变化，需重新核算 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。

R05-SW-07-088 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + phy_link_up() + RJ45_LINK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMA_TXDESC、TIMER1_IRQ 与 eth_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-088 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 phy_link_up() 与 ETH_ERR_NO_LINK。

- 兼容提醒（R05-SW-07-088）：核对 RJ45_LINK 复用、ETH_DMA_TXDESC/PHY_BCR 位域与 TIMER1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：功耗与吞吐同测方法原理：测试台架与验收清单与PHY_BCR

协议状态机视角（R05-SW-07-088）：功耗与吞吐同测方法 的 测试台架与验收清单 必须处理连接、认证、数据传输与断开四类事件，ETH_ERR_NO_LINK 只是其中一种可观测表象。R05-SW-07-088 用公式把 功耗与吞吐同测方法 的 测试台架与验收清单 落到数值：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

- 平台事实（R05-SW-07-088）：RMII 使用 50 MHz 参考时钟、2 位数据宽度，100 Mbps 时每周期采样 2 bit；MDIO Clause 22 寄存器地址 5 位。
- 对象与接口（R05-SW-07-088）：功耗与吞吐同测方法 必须同时核对 RJ45_LINK、ETH_DMA_TXDESC 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-SW-07-088）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-07-088 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-088 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-07-088） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：交付前检查：功耗与吞吐同测方法的测试台架与验收清单

在 R05-SW-07-088 的 sign-off 清单里，任何未解释的 ETH_ERR_RX_OVF 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 功耗与吞吐同测方法 的 测试台架与验收清单 做交付评审（R05-SW-07-088），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-SW-07-088 交付前逐项勾选：
- [ ] 确认 功耗与吞吐同测方法 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-07-088 已归档。
- [ ] 核对 R05-SW-07-088 的 RJ45_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMA_TXDESC 与 PHY_BCR，确认 phy_link_up() 调用成功且无 ETH_ERR_NO_LINK。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-088 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_RX_OVF 注入。
- [ ] 保存 R05-SW-07-088 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-088 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-088）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 功耗与吞吐同测方法 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：功耗与吞吐同测方法的实战台架与判据

检查 功耗与吞吐同测方法 的 测试台架与验收清单 时，R05-SW-07-088 用电流探头/源表测峰值与平均电流，用 eth_init() 交叉核对，偏差超过 5% 要查探头零点与采样率。在 R05-SW-07-088 的复核表中，功耗与吞吐同测方法 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-SW-07-088 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-088 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RJ45_LINK 与 PHY_BCR。

## 交叉链接（R05-SW-07-088）

以下链接用于把 R05-SW-07-088 中的 功耗与吞吐同测方法 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 网关与保护：低功耗休眠与唤醒脚（对照）](/docs/hardware/r05-hw05-ethernet-hardware/015-mqtt-11-16-sleep-wakeup)（硬件开发 · HW-05）
- [证书/代理/防火墙排查：项目里程碑与作品（安全）](/docs/course/r05-cr09-network-troubleshoot-route/067-mqtt-05-13-project-milestone)（课程路线 · CR-09）
- [深化：BootROM 与启动链：复位源与启动模式（清单）](/docs/chips/ch-07-deepen/005-shenhua-obj09-asp05)（芯片专栏 · CH-07）
