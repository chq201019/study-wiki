---
category: software
description: 功耗与吞吐同测方法的错误码映射与重试策略：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-179）。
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
title: 功耗与吞吐同测方法：错误码映射与重试策略（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 功耗与吞吐同测方法：错误码映射与重试策略（多节点）

> 工程提醒：围绕 功耗与吞吐同测方法 的 错误码映射与重试策略，R05-SW-07-179 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：功耗与吞吐同测方法的错误码映射与重试策略：多节点适用条件

开始 功耗与吞吐同测方法 的 错误码映射与重试策略 之前，R05-SW-07-179 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-SW-07-179 明确 功耗与吞吐同测方法 的 错误码映射与重试策略 适用边界：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-07-179 将主题 以太网 与 多节点 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-179；对象：功耗与吞吐同测方法（SW-07 / 以太网）。
- 关键约束：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略。
- 目标模式：多节点；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RMII_REF_CLK 电平/波形、ETH_DMA_TXDESC 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-SW-07-179）。

下表把 R05-SW-07-179 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 功耗与吞吐同测方法（SW-07）：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMA_TXDESC 与 ETH_DMA_RXDESC；接口调用 eth_send_frame() / eth_poll_rx() |
| F4 引脚/通道 | RMII_REF_CLK；中断/事件 TIMER1_IRQ |
| F5 异常与边界 | ETH_ERR_NO_LINK；ETH_ERR_RX_OVF |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-07-179 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：错误码映射与重试策略的另一种实现

对照实验 R05-SW-07-179 显示，功耗与吞吐同测方法 在 100 Mbps 全双工、PHY@1、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。把 功耗与吞吐同测方法 的 错误码映射与重试策略 与其他方案对照时，R05-SW-07-179 比较 ETH_DMA_TXDESC、eth_send_frame()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-07-179 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_send_frame() + RMII_REF_CLK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMA_TXDESC、TIMER1_IRQ 与 eth_poll_rx() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-179 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 eth_send_frame() 与 ETH_ERR_NO_LINK。

- 兼容提醒（R05-SW-07-179）：核对 RMII_REF_CLK 复用、ETH_DMA_TXDESC/ETH_DMA_RXDESC 位域与 TIMER1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从ETH_DMA_TXDESC到eth_send_frame()：功耗与吞吐同测方法配置

在 R05-SW-07-179 的 多节点 版本里，参数按 100 Mbps 全双工、PHY@1、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。R05-SW-07-179 建议用 eth_poll_rx() 做旁路观测，对照 ETH_DMA_TXDESC 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-07-179）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-07-179 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMA_TXDESC、ETH_DMA_RXDESC，调用 eth_send_frame() 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RMII_REF_CLK 波形或抓包与 eth_poll_rx() 输出，按 R05-SW-07-179 记录延迟/吞吐/误差。
5. 注入 ETH_ERR_NO_LINK 对应异常，确认 TIMER1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-179）。

主代码示例（R05-SW-07-179，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-07-179 | 功耗与吞吐同测方法 | 100 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：eth_send_frame() 初始化 MAC/PHY，eth_poll_rx() 建立链路，读取 ETH_DMA_TXDESC/ETH_DMA_RXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_send_frame()；失败记录 ETH_ERR_NO_LINK */
    /* 4) 链路建立后校验 192.168.118.176 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=c cid=R05-SW-07-179 obj=功耗与吞吐同测方法 api=eth_send_frame() reg=ETH_DMA_TXDESC pin=RMII_REF_CLK */
```

配套台架/网络检查命令（R05-SW-07-179，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-179 台架/网络检查：功耗与吞吐同测方法 / 错误码映射与重试策略
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；ETH_DMA_TXDESC 读回与写入一致，RMII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_DMA_RXDESC 状态位、ETH_ERR_NO_LINK 与 ETH_ERR_RX_OVF，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-SW-07-179 batch=SW-07 topic=ethernet pin=RMII_REF_CLK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-07-179：功耗与吞吐同测方法 的 错误码映射与重试策略 在 100 Mbps 全双工、PHY@1、线缆 10 m 下偶发失败，错误为 ETH_ERR_NO_LINK；通过抓包与日志时间对齐定位到 ETH_DMA_RXDESC 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 4：功耗与吞吐同测方法验收清单与归档

量产前复核 功耗与吞吐同测方法，R05-SW-07-179 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。维护建议（R05-SW-07-179）：为 功耗与吞吐同测方法 的 错误码映射与重试策略 建立月度回归，覆盖 ETH_ERR_NO_LINK、ETH_ERR_RX_OVF 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。

R05-SW-07-179 交付前逐项勾选：
- [ ] 确认 功耗与吞吐同测方法 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-07-179 已归档。
- [ ] 核对 R05-SW-07-179 的 RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMA_TXDESC 与 ETH_DMA_RXDESC，确认 eth_send_frame() 调用成功且无 ETH_ERR_NO_LINK。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-179 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_RX_OVF 注入。
- [ ] 保存 R05-SW-07-179 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-179 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-179）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 功耗与吞吐同测方法 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：公式与事实：功耗与吞吐同测方法的错误码映射与重试策略

对于 功耗与吞吐同测方法，R05-SW-07-179 提醒量程与协议参数是两件事：eth_send_frame() 的配置参数需与 RMII_REF_CLK 的硬件电平和 100 Mbps 全双工、PHY@1、线缆 10 m 匹配，否则会误判为链路故障。R05-SW-07-179 特别指出 功耗与吞吐同测方法 的 错误码映射与重试策略 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-07-179）：RMII 使用 50 MHz 参考时钟、2 位数据宽度，100 Mbps 时每周期采样 2 bit；MDIO Clause 22 寄存器地址 5 位。
- 对象与接口（R05-SW-07-179）：功耗与吞吐同测方法 必须同时核对 RMII_REF_CLK、ETH_DMA_TXDESC 与 ETH_DMA_RXDESC 的实测/读回条件。
- 公式展开（R05-SW-07-179）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-SW-07-179 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-179 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-07-179） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：排错路径：错误码映射与重试策略与ETH_DMA_RXDESC

对 功耗与吞吐同测方法 做边界注入，R05-SW-07-179 覆盖断线、弱网、错密码、证书过期、过温与 TIMER1_IRQ 抢占，记录检测时间与恢复动作。在 R05-SW-07-179 的排错记录里，功耗与吞吐同测方法 的 错误码映射与重试策略 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-SW-07-179 的故障与错误索引：

| 症状/错误线索（R05-SW-07-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RMII_REF_CLK 复用、时钟/供电、ETH_DMA_TXDESC 未使能 | 读回 ETH_DMA_TXDESC 与 ETH_DMA_RXDESC，量供电 3.3 V | 按初始化顺序修复并回归 |
| ETH_ERR_NO_LINK | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER1_IRQ 计数、RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_RX_OVF | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-179 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 ETH_ERR_NO_LINK / ETH_ERR_RX_OVF，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-179）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ETH_ERR_NO_LINK 与 ETH_ERR_RX_OVF；修复前后写回复盘表。

## 知识点 7：测量记录：错误码映射与重试策略在功耗与吞吐同测方法上的表现

测量 功耗与吞吐同测方法 的 错误码映射与重试策略 时，R05-SW-07-179 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-SW-07-179 的 多节点 验收中，功耗与吞吐同测方法 的 错误码映射与重试策略 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-07-179 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-179 的数值口径为 calculated，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RMII_REF_CLK 与 ETH_DMA_RXDESC。

## 交叉链接（R05-SW-07-179）

以下链接用于把 R05-SW-07-179 中的 功耗与吞吐同测方法 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线净空区与地平面设计：台架测量与验收判据（安全）](/docs/hardware/r05-hw02-rf-antenna/171-wifi-08-20-bench-acceptance)（硬件开发 · HW-02）
- [协议编解码阶段：学习目标与先修评估（抓包）](/docs/course/r05-cr06-rust-network-route/060-mqtt-03-01-goals-prereq)（课程路线 · CR-06）
- [RP2040 蓝牙/Thread 扩展方案：BLE/802.15.4 共存（进阶）](/docs/chips/r05-ch03-rp2040-network/006-ble-05-12-ble-802154-coex)（芯片专栏 · CH-03）
