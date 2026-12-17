---
category: software
description: 功耗与吞吐同测方法的重连退避与超时预算：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-064）。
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
title: 功耗与吞吐同测方法：重连退避与超时预算
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 功耗与吞吐同测方法：重连退避与超时预算

> 先看结论：功耗与吞吐同测方法 在 基础 场景下做 重连退避与超时预算，关键不是单次 ping 或读数，而是 IP_ARP_HDR、RMII_REF_CLK 与 DMA_RX_IRQ 三者同时可复现（R05-SW-07-064）。

## 知识点 1：边界先行：功耗与吞吐同测方法与重连退避与超时预算

R05-SW-07-064 把 功耗与吞吐同测方法 的 重连退避与超时预算 当作端到端链路问题处理：从 RMII_REF_CLK 物理层到 eth_poll_rx() 应用层逐段留证，任何单点假设都要被测量推翻。R05-SW-07-064 的经验是：功耗与吞吐同测方法 的 重连退避与超时预算 在 基础 模式最容易被忽略的是 ETH_DMA_TXDESC 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-07-064 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-064；对象：功耗与吞吐同测方法（SW-07 / 以太网）。
- 关键约束：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RMII_REF_CLK 电平/波形、IP_ARP_HDR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-07-064）。

下表把 R05-SW-07-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 功耗与吞吐同测方法（SW-07）：源表/电流探头测平均电流与峰值，iperf 并行打流，记录吞吐/功耗比（Mbps/mA），对比 DTIM 与睡眠策略 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | IP_ARP_HDR 与 ETH_DMA_TXDESC；接口调用 eth_send_frame() / eth_poll_rx() |
| F4 引脚/通道 | RMII_REF_CLK；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | PHY_ERR_MDIO；ETH_ERR_NO_LINK |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-07-064 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：功耗与吞吐同测方法的重连退避与超时预算

若 功耗与吞吐同测方法 的 重连退避与超时预算 涉及安全配置，R05-SW-07-064 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。为避免把配置错误误判为硬件故障，R05-SW-07-064 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 RMII_REF_CLK 的电平/波形。

可复现步骤（R05-SW-07-064）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-07-064 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IP_ARP_HDR、ETH_DMA_TXDESC，调用 eth_send_frame() 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 RMII_REF_CLK 波形或抓包与 eth_poll_rx() 输出，按 R05-SW-07-064 记录延迟/吞吐/误差。
5. 注入 PHY_ERR_MDIO 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-064）。

主代码示例（R05-SW-07-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-07-064 | 功耗与吞吐同测方法 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：eth_send_frame() 初始化 MAC/PHY，eth_poll_rx() 建立链路，读取 IP_ARP_HDR/ETH_DMA_TXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_send_frame()；失败记录 PHY_ERR_MDIO */
    /* 4) 链路建立后校验 192.168.182.30 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=c cid=R05-SW-07-064 obj=功耗与吞吐同测方法 api=eth_send_frame() reg=IP_ARP_HDR pin=RMII_REF_CLK */
```

配套台架/网络检查命令（R05-SW-07-064，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-064 台架/网络检查：功耗与吞吐同测方法 / 重连退避与超时预算
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；IP_ARP_HDR 读回与写入一致，RMII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_DMA_TXDESC 状态位、PHY_ERR_MDIO 与 ETH_ERR_NO_LINK，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-07-064 batch=SW-07 topic=ethernet pin=RMII_REF_CLK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-07-064：功耗与吞吐同测方法 在 重连退避与超时预算 测试里出现 PHY_ERR_MDIO，复现条件为 100 Mbps 全双工、PHY@2、线缆 10 m；工程师保存 ETH_DMA_TXDESC 状态与 RMII_REF_CLK 波形后，用最小系统排除外围，确认 eth_send_frame() 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：排错路径：重连退避与超时预算与ETH_DMA_TXDESC

对 功耗与吞吐同测方法 的偶发断连，R05-SW-07-064 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。R05-SW-07-064 的排错原则是先复现后修复：固定 100 Mbps 全双工、PHY@2、线缆 10 m，记录 PHY_ERR_MDIO/ETH_ERR_NO_LINK 的首次出现时间与前后日志。

R05-SW-07-064 的故障与错误索引：

| 症状/错误线索（R05-SW-07-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RMII_REF_CLK 复用、时钟/供电、IP_ARP_HDR 未使能 | 读回 IP_ARP_HDR 与 ETH_DMA_TXDESC，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_ERR_MDIO | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_NO_LINK | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-064 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 PHY_ERR_MDIO / ETH_ERR_NO_LINK，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-064）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_ERR_MDIO 与 ETH_ERR_NO_LINK；修复前后写回复盘表。

## 知识点 4：功耗与吞吐同测方法原理与重连退避与超时预算机制

对 功耗与吞吐同测方法 的 重连退避与超时预算，R05-SW-07-064 把信号链拆成前端/链路、IP_ARP_HDR 收发控制与 eth_poll_rx() 数据处理三段，任何一段饱和或超时都会让后级失败。R05-SW-07-064 指出 功耗与吞吐同测方法 的 重连退避与超时预算 的核心折中是功耗、带宽与可靠性：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。

- 平台事实（R05-SW-07-064）：以太网帧最小 64 字节（含 FCS）、最大 1518 字节（不含 VLAN），VLAN 标签 +4 字节，MTU 默认 1500。
- 对象与接口（R05-SW-07-064）：功耗与吞吐同测方法 必须同时核对 RMII_REF_CLK、IP_ARP_HDR 与 ETH_DMA_TXDESC 的实测/读回条件。
- 公式展开（R05-SW-07-064）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-07-064 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-064 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-07-064） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：功耗与吞吐同测方法验收清单与归档

在 R05-SW-07-064 的最终归档中，功耗与吞吐同测方法 的 重连退避与超时预算 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。验收 功耗与吞吐同测方法 时，R05-SW-07-064 至少检查 RMII_REF_CLK 电平/波形、IP_ARP_HDR 读回、DMA_RX_IRQ 计数、协议连接与日志/抓包五类证据。

R05-SW-07-064 交付前逐项勾选：
- [ ] 确认 功耗与吞吐同测方法 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-07-064 已归档。
- [ ] 核对 R05-SW-07-064 的 RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IP_ARP_HDR 与 ETH_DMA_TXDESC，确认 eth_send_frame() 调用成功且无 PHY_ERR_MDIO。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-064 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_NO_LINK 注入。
- [ ] 保存 R05-SW-07-064 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-064 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-064）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 功耗与吞吐同测方法 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：功耗与吞吐同测方法的基础版本差异与兼容

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 功耗与吞吐同测方法 时，R05-SW-07-064 先对齐供电/时钟、接口电平与协议参数，再迁移 eth_send_frame() 调用。在 R05-SW-07-064 的兼容矩阵中，功耗与吞吐同测方法 的寄存器位域、DMA_RX_IRQ 语义与 eth_poll_rx() 返回码是迁移时最容易出错的三处。

R05-SW-07-064 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_send_frame() + RMII_REF_CLK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IP_ARP_HDR、DMA_RX_IRQ 与 eth_poll_rx() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-064 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 eth_send_frame() 与 PHY_ERR_MDIO。

- 兼容提醒（R05-SW-07-064）：核对 RMII_REF_CLK 复用、IP_ARP_HDR/ETH_DMA_TXDESC 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：功耗与吞吐同测方法的重连退避与超时预算

对 功耗与吞吐同测方法 的 重连退避与超时预算 做稳定性测试，R05-SW-07-064 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。检查 功耗与吞吐同测方法 的 重连退避与超时预算 时，R05-SW-07-064 用电流探头/源表测峰值与平均电流，用 eth_poll_rx() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-07-064 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-064 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RMII_REF_CLK 与 ETH_DMA_TXDESC。

## 交叉链接（R05-SW-07-064）

以下链接用于把 R05-SW-07-064 中的 功耗与吞吐同测方法 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [辐射发射 RE 与暗室测量：接线故障与防呆（复盘）](/docs/hardware/r05-hw07-emc-cert/010-wifi-05-19-wiring-foolproof)（硬件开发 · HW-07）
- [深化：l3 Arduino 级联网实验：低功耗/距离测量（清单）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-138)（课程路线 · CR-01）
- [树莓派 CM4/CM5 与无线驱动：PCB 天线/净空约束（量产）](/docs/chips/r05-ch07-linux-soc-network/021-ethernet-05-18-pcb-antenna-layout)（芯片专栏 · CH-07）
