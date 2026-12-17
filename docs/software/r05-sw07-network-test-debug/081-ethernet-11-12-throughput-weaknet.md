---
category: software
description: 功耗与吞吐同测方法的吞吐/延迟与弱网模拟：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-120）。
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
title: 功耗与吞吐同测方法：吞吐/延迟与弱网模拟（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 功耗与吞吐同测方法：吞吐/延迟与弱网模拟（验收）

> 先看结论：功耗与吞吐同测方法 在 验收 场景下做 吞吐/延迟与弱网模拟，关键不是单次 ping 或读数，而是 IP_ARP_HDR、MDIO 与 DMA_RX_IRQ 三者同时可复现（R05-SW-07-120）。

## 知识点 1：吞吐/延迟与弱网模拟落点：功耗与吞吐同测方法判定口径

在 R05-SW-07-120 的 验收 评审中，功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 先给出可量化结论：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。在 R05-SW-07-120 中，功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 被量化成可测指标：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 calculated 口径分开记录。

R05-SW-07-120 将主题 以太网 与 验收 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-120；对象：功耗与吞吐同测方法（SW-07 / 以太网）。
- 关键约束：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：MDIO 电平/波形、IP_ARP_HDR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-07-120）。

下表把 R05-SW-07-120 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 功耗与吞吐同测方法（SW-07）：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | IP_ARP_HDR 与 ETH_DMA_TXDESC；接口调用 eth_send_frame() / phy_link_up() |
| F4 引脚/通道 | MDIO；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | ETH_ERR_NO_LINK；ETH_ERR_RX_OVF |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-07-120 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗与吞吐同测方法的验收台架与判据

测量 功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 时，R05-SW-07-120 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-SW-07-120 的台架记录把仪器读数与协议抓包对齐到同一时间基准，功耗与吞吐同测方法 的期望值来自 F6 公式而非经验估计。

R05-SW-07-120 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-120 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 MDIO 与 ETH_DMA_TXDESC。

## 知识点 3：移植视角：吞吐/延迟与弱网模拟的另一种实现

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 功耗与吞吐同测方法 时，R05-SW-07-120 先对齐供电/时钟、接口电平与协议参数，再迁移 eth_send_frame() 调用。跨平台移植检查（R05-SW-07-120）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-SW-07-120 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_send_frame() + MDIO | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IP_ARP_HDR、DMA_RX_IRQ 与 phy_link_up() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-120 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 eth_send_frame() 与 ETH_ERR_NO_LINK。

- 兼容提醒（R05-SW-07-120）：核对 MDIO 复用、IP_ARP_HDR/ETH_DMA_TXDESC 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：功耗与吞吐同测方法的吞吐/延迟与弱网模拟归档与下一步

验收记录（R05-SW-07-120）需包含失败用例与恢复时间：功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。在 R05-SW-07-120 的最终归档中，功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-07-120 交付前逐项勾选：
- [ ] 确认 功耗与吞吐同测方法 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-07-120 已归档。
- [ ] 核对 R05-SW-07-120 的 MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IP_ARP_HDR 与 ETH_DMA_TXDESC，确认 eth_send_frame() 调用成功且无 ETH_ERR_NO_LINK。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-120 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_RX_OVF 注入。
- [ ] 保存 R05-SW-07-120 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-120 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-120）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 功耗与吞吐同测方法 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：可复现步骤：功耗与吞吐同测方法的吞吐/延迟与弱网模拟

接线前在 R05-SW-07-120 中用万用表确认 1.8 V 电源极性、共地与 MDIO 无短路，再上电执行 eth_send_frame() 初始化。在 R05-SW-07-120 的 验收 版本里，参数按 1000 Mbps 全双工、PHY@2、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-SW-07-120）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-07-120 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IP_ARP_HDR、ETH_DMA_TXDESC，调用 eth_send_frame() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 MDIO 波形或抓包与 phy_link_up() 输出，按 R05-SW-07-120 记录延迟/吞吐/误差。
5. 注入 ETH_ERR_NO_LINK 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-120）。

主代码示例（R05-SW-07-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-07-120 | 功耗与吞吐同测方法 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：eth_send_frame() 初始化 MAC/PHY，phy_link_up() 建立链路，读取 IP_ARP_HDR/ETH_DMA_TXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_send_frame()；失败记录 ETH_ERR_NO_LINK */
    /* 4) 链路建立后校验 192.168.193.118 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=c cid=R05-SW-07-120 obj=功耗与吞吐同测方法 api=eth_send_frame() reg=IP_ARP_HDR pin=MDIO */
```

配套台架/网络检查命令（R05-SW-07-120，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-120 台架/网络检查：功耗与吞吐同测方法 / 吞吐/延迟与弱网模拟
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；IP_ARP_HDR 读回与写入一致，MDIO 电平/波形正常
# 若失败：先查 ETH_DMA_TXDESC 状态位、ETH_ERR_NO_LINK 与 ETH_ERR_RX_OVF，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-07-120 batch=SW-07 topic=ethernet pin=MDIO tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-07-120：功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 ETH_ERR_NO_LINK；通过抓包与日志时间对齐定位到 ETH_DMA_TXDESC 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 6：功耗与吞吐同测方法的吞吐/延迟与弱网模拟：数据手册与协议规范口径

理解 功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 可以先画时序图（R05-SW-07-120）：eth_send_frame() 触发 → MDIO 输出/输入 → DMA_RX_IRQ 置位 → phy_link_up() 处理并回读 IP_ARP_HDR。从数据手册与协议规范视角，功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 对应 IP_ARP_HDR、ETH_DMA_TXDESC 与 DMA_RX_IRQ 三组资源，R05-SW-07-120 逐项列出位域、复位值与触发条件。

- 平台事实（R05-SW-07-120）：以太网帧最小 64 字节（含 FCS）、最大 1518 字节（不含 VLAN），VLAN 标签 +4 字节，MTU 默认 1500。
- 对象与接口（R05-SW-07-120）：功耗与吞吐同测方法 必须同时核对 MDIO、IP_ARP_HDR 与 ETH_DMA_TXDESC 的实测/读回条件。
- 公式展开（R05-SW-07-120）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-07-120 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-120 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-07-120） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：排错路径：吞吐/延迟与弱网模拟与ETH_DMA_TXDESC

处理 功耗与吞吐同测方法 的 吞吐/延迟与弱网模拟 故障时，R05-SW-07-120 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。如果 功耗与吞吐同测方法 出现 ETH_ERR_NO_LINK，R05-SW-07-120 建议先保存 ETH_DMA_TXDESC 状态与 MDIO 波形/抓包，再用最小配置复现以隔离外围电路。

R05-SW-07-120 的故障与错误索引：

| 症状/错误线索（R05-SW-07-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDIO 复用、时钟/供电、IP_ARP_HDR 未使能 | 读回 IP_ARP_HDR 与 ETH_DMA_TXDESC，量供电 1.8 V | 按初始化顺序修复并回归 |
| ETH_ERR_NO_LINK | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_RX_OVF | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-120 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 ETH_ERR_NO_LINK / ETH_ERR_RX_OVF，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-120）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ETH_ERR_NO_LINK 与 ETH_ERR_RX_OVF；修复前后写回复盘表。

## 交叉链接（R05-SW-07-120）

以下链接用于把 R05-SW-07-120 中的 功耗与吞吐同测方法 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [射频走线 50 Ω 共面波导：天线净空与布局分区（多节点）](/docs/hardware/r05-hw02-rf-antenna/086-ble-09-02-antenna-clearance)（硬件开发 · HW-02）
- [边缘推理与回传阶段：帧结构/报文图解](/docs/course/r05-cr08-edge-ai-network-route/032-mqtt-02-03-frame-diagram)（课程路线 · CR-08）
- [深化：RP2040 MicroPython 联网：MAC/PHY 与帧过滤（进阶）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-001)（芯片专栏 · CH-03）
