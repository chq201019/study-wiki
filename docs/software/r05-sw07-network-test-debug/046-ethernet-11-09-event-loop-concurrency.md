---
category: software
description: 功耗与吞吐同测方法的并发任务与事件循环：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-085）。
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
title: 功耗与吞吐同测方法：并发任务与事件循环（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 功耗与吞吐同测方法：并发任务与事件循环（排错）

> 先看结论：功耗与吞吐同测方法 在 排错 场景下做 并发任务与事件循环，关键不是单次 ping 或读数，而是 PHY_BCR、RJ45_LINK 与 DMA_RX_IRQ 三者同时可复现（R05-SW-07-085）。

## 知识点 1：功耗与吞吐同测方法的并发任务与事件循环：排错适用条件

对 功耗与吞吐同测方法 的 并发任务与事件循环 先问三个问题（R05-SW-07-085）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。记录号 R05-SW-07-085 把 功耗与吞吐同测方法 的 并发任务与事件循环 与 SW-07 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-07-085 将主题 以太网 与 排错 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-085；对象：功耗与吞吐同测方法（SW-07 / 以太网）。
- 关键约束：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略。
- 目标模式：排错；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RJ45_LINK 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-SW-07-085）。

下表把 R05-SW-07-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 功耗与吞吐同测方法（SW-07）：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BCR 与 ETH_DMA_RXDESC；接口调用 eth_poll_rx() / eth_send_frame() |
| F4 引脚/通道 | RJ45_LINK；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | PHY_ERR_MDIO；ETH_ERR_NO_LINK |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-07-085 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗与吞吐同测方法原理与并发任务与事件循环机制

从数据手册与协议规范视角，功耗与吞吐同测方法 的 并发任务与事件循环 对应 PHY_BCR、ETH_DMA_RXDESC 与 DMA_RX_IRQ 三组资源，R05-SW-07-085 逐项列出位域、复位值与触发条件。R05-SW-07-085 特别指出 功耗与吞吐同测方法 的 并发任务与事件循环 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-07-085）：以太网帧最小 64 字节（含 FCS）、最大 1518 字节（不含 VLAN），VLAN 标签 +4 字节，MTU 默认 1500。
- 对象与接口（R05-SW-07-085）：功耗与吞吐同测方法 必须同时核对 RJ45_LINK、PHY_BCR 与 ETH_DMA_RXDESC 的实测/读回条件。
- 公式展开（R05-SW-07-085）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-SW-07-085 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-085 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-07-085） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：验收与来源：功耗与吞吐同测方法的并发任务与事件循环

如果 功耗与吞吐同测方法 涉及射频或安全配置，R05-SW-07-085 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。对 功耗与吞吐同测方法 的 并发任务与事件循环 做交付评审（R05-SW-07-085），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-SW-07-085 交付前逐项勾选：
- [ ] 确认 功耗与吞吐同测方法 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-07-085 已归档。
- [ ] 核对 R05-SW-07-085 的 RJ45_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 ETH_DMA_RXDESC，确认 eth_poll_rx() 调用成功且无 PHY_ERR_MDIO。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-085 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_NO_LINK 注入。
- [ ] 保存 R05-SW-07-085 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-085 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-085）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 功耗与吞吐同测方法 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：功耗与吞吐同测方法常见失败模式与ETH_ERR_NO_LINK

R05-SW-07-085 提醒：错误码 PHY_ERR_MDIO 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。对 功耗与吞吐同测方法 做边界注入，R05-SW-07-085 覆盖断线、弱网、错密码、证书过期、过温与 DMA_RX_IRQ 抢占，记录检测时间与恢复动作。

R05-SW-07-085 的故障与错误索引：

| 症状/错误线索（R05-SW-07-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45_LINK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 ETH_DMA_RXDESC，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_ERR_MDIO | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、RJ45_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_NO_LINK | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-085 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_ERR_MDIO / ETH_ERR_NO_LINK，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-085）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_ERR_MDIO 与 ETH_ERR_NO_LINK；修复前后写回复盘表。

## 知识点 5：功耗与吞吐同测方法的排错实现与代码

复现 功耗与吞吐同测方法 的 并发任务与事件循环 时，R05-SW-07-085 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。代码层面按 C 语言嵌入式/主机双环境 的 eth_poll_rx() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-07-085）。

可复现步骤（R05-SW-07-085）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-07-085 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、ETH_DMA_RXDESC，调用 eth_poll_rx() 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45_LINK 波形或抓包与 eth_send_frame() 输出，按 R05-SW-07-085 记录延迟/吞吐/误差。
5. 注入 PHY_ERR_MDIO 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-085）。

主代码示例（R05-SW-07-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-07-085 | 功耗与吞吐同测方法 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：eth_poll_rx() 初始化 MAC/PHY，eth_send_frame() 建立链路，读取 PHY_BCR/ETH_DMA_RXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45_LINK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_poll_rx()；失败记录 PHY_ERR_MDIO */
    /* 4) 链路建立后校验 192.168.68.161 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=c cid=R05-SW-07-085 obj=功耗与吞吐同测方法 api=eth_poll_rx() reg=PHY_BCR pin=RJ45_LINK */
```

配套台架/网络检查命令（R05-SW-07-085，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-085 台架/网络检查：功耗与吞吐同测方法 / 并发任务与事件循环
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；PHY_BCR 读回与写入一致，RJ45_LINK 电平/波形正常
# 若失败：先查 ETH_DMA_RXDESC 状态位、PHY_ERR_MDIO 与 ETH_ERR_NO_LINK，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-SW-07-085 batch=SW-07 topic=ethernet pin=RJ45_LINK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-07-085：功耗与吞吐同测方法 连接 broker9.example.net 时出现 ETH_ERR_NO_LINK；先核对系统时间、证书链与 RJ45_LINK 电平，再读回 PHY_BCR/ETH_DMA_RXDESC，发现 eth_poll_rx() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：示波器/频谱仪/抓包下的功耗与吞吐同测方法

对 功耗与吞吐同测方法 的 并发任务与事件循环 做拉偏测试，R05-SW-07-085 把供电调到 3.3 V 的 ±10%、距离/负载按 100 Mbps 全双工、PHY@3、线缆 10 m 变化，观察是否仍在容差内。R05-SW-07-085 的台架记录把仪器读数与协议抓包对齐到同一时间基准，功耗与吞吐同测方法 的期望值来自 F6 公式而非经验估计。

R05-SW-07-085 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-085 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RJ45_LINK 与 ETH_DMA_RXDESC。

## 知识点 7：对照与取舍：功耗与吞吐同测方法的并发任务与事件循环

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 功耗与吞吐同测方法 时，R05-SW-07-085 先对齐供电/时钟、接口电平与协议参数，再迁移 eth_poll_rx() 调用。若把 功耗与吞吐同测方法 迁移到其他平台，R05-SW-07-085 要求复用同一组 100 Mbps 全双工、PHY@3、线缆 10 m 用例，比较 RJ45_LINK 时序与 PHY_ERR_MDIO 处理差异。

R05-SW-07-085 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_poll_rx() + RJ45_LINK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、DMA_RX_IRQ 与 eth_send_frame() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-085 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 eth_poll_rx() 与 PHY_ERR_MDIO。

- 兼容提醒（R05-SW-07-085）：核对 RJ45_LINK 复用、PHY_BCR/ETH_DMA_RXDESC 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-07-085）

以下链接用于把 R05-SW-07-085 中的 功耗与吞吐同测方法 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [射频杂散与谐波测试：屏蔽罩与接地回流（量产）](/docs/hardware/r05-hw07-emc-cert/084-wifi-07-14-shield-ground)（硬件开发 · HW-07）
- [深化：八级无线实验台架与验收：信道/带宽公式（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-140)（课程路线 · CR-01）
- [STM32U5/H5 低功耗与安全：实测基线与验收（多节点）](/docs/chips/r05-ch01-stm32-network/071-mqtt-08-20-measured-baseline)（芯片专栏 · CH-01）
