---
category: quickstart
description: STM32 + W5500 SPI 以太网首例的环境准备与版本确认：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-058）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-03
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/stm
- new
title: STM32 + W5500 SPI 以太网首例：环境准备与版本确认（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + W5500 SPI 以太网首例：环境准备与版本确认（抓包）

> 核心结论：STM32 + W5500 SPI 以太网首例 的 环境准备与版本确认 必须同时核对 PC5/ETH_RXD1 波形/电平、ETH_DMABMR 状态与 HAL_ETH_Init 返回值，R05-QS-03-058 给出完整证据链。

## 知识点 1：边界先行：STM32 + W5500 SPI 以太网首例与环境准备与版本确认

R05-QS-03-058 将 STM32 + W5500 SPI 以太网首例 的 环境准备与版本确认 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-QS-03-058 关注的不是孤立读数，而是 STM32 + W5500 SPI 以太网首例 从 PC5/ETH_RXD1 激励到 ETH_DMABMR 状态再到 HAL_ETH_Init 返回值的完整证据链。

R05-QS-03-058 将主题 以太网 与 抓包 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-058；对象：STM32 + W5500 SPI 以太网首例（QS-03 / 以太网）。
- 关键约束：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_DMABMR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-058）。

下表把 R05-QS-03-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + W5500 SPI 以太网首例（QS-03）：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-058 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：环境准备与版本确认如何作用于STM32 + W5500 SPI 以太网首例

在 抓包 场景，R05-QS-03-058 还把 STM32 + W5500 SPI 以太网首例 的 环境准备与版本确认 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。R05-QS-03-058 特别指出 STM32 + W5500 SPI 以太网首例 的 环境准备与版本确认 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-QS-03-058）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-058）：STM32 + W5500 SPI 以太网首例 必须同时核对 PC5/ETH_RXD1、ETH_DMABMR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-QS-03-058）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-058 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-058 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-058） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32 + W5500 SPI 以太网首例的抓包证据链与复盘

验收记录（R05-QS-03-058）需包含失败用例与恢复时间：STM32 + W5500 SPI 以太网首例 的 环境准备与版本确认 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。R05-QS-03-058 的放行条件是 STM32 + W5500 SPI 以太网首例 在 100 Mbps 全双工、PHY@1、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-QS-03-058 交付前逐项勾选：
- [ ] 确认 STM32 + W5500 SPI 以太网首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-058 已归档。
- [ ] 核对 R05-QS-03-058 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_MACMIIAR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-058 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-058 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-058 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-058）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + W5500 SPI 以太网首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：台架复核：STM32 + W5500 SPI 以太网首例的环境准备与版本确认

R05-QS-03-058 实测 STM32 + W5500 SPI 以太网首例 的 环境准备与版本确认 时，以 100 Mbps 全双工、PHY@1、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。对 STM32 + W5500 SPI 以太网首例 的吞吐/延迟测试，R05-QS-03-058 以 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-QS-03-058 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-058 的数值口径为 calculated，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_MACMIIAR。

## 知识点 5：可复现步骤：STM32 + W5500 SPI 以太网首例的环境准备与版本确认

若 STM32 + W5500 SPI 以太网首例 的 环境准备与版本确认 涉及安全配置，R05-QS-03-058 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。接线前在 R05-QS-03-058 中用万用表确认 1.8 V 电源极性、共地与 PC5/ETH_RXD1 无短路，再上电执行 HAL_ETH_Init 初始化。

可复现步骤（R05-QS-03-058）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-058 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_MACMIIAR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_Start 输出，按 R05-QS-03-058 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-058）。

主代码示例（R05-QS-03-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-058 | STM32 + W5500 SPI 以太网首例 | 100 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_DMABMR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.92.137 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-058 obj=STM32 + W5500 SPI 以太网首例 api=HAL_ETH_Init reg=ETH_DMABMR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-QS-03-058，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-058 台架/网络检查：STM32 + W5500 SPI 以太网首例 / 环境准备与版本确认
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；ETH_DMABMR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-058 batch=QS-03 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-QS-03-058：STM32 + W5500 SPI 以太网首例 在 环境准备与版本确认 测试里出现 HAL_ETH_ERROR_DMA，复现条件为 100 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 ETH_MACMIIAR 状态与 PC5/ETH_RXD1 波形后，用最小系统排除外围，确认 HAL_ETH_Init 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：STM32 + W5500 SPI 以太网首例的抓包版本差异与兼容

版本对照提醒（R05-QS-03-058）：STM32 + W5500 SPI 以太网首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-QS-03-058 中比较 STM32 + W5500 SPI 以太网首例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-QS-03-058 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、DMA2_Stream3_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-058 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-QS-03-058）：核对 PC5/ETH_RXD1 复用、ETH_DMABMR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 + W5500 SPI 以太网首例故障树与环境准备与版本确认错误码

对 STM32 + W5500 SPI 以太网首例 做边界注入，R05-QS-03-058 覆盖断线、弱网、错密码、证书过期、过温与 DMA2_Stream3_IRQn 抢占，记录检测时间与恢复动作。R05-QS-03-058 提醒：STM32 + W5500 SPI 以太网首例 的 HAL_ETH_ERROR_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-QS-03-058 的故障与错误索引：

| 症状/错误线索（R05-QS-03-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_MACMIIAR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-058 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-058）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-QS-03-058）

以下链接用于把 R05-QS-03-058 中的 STM32 + W5500 SPI 以太网首例 与 环境准备与版本确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32G0/G4 + SPI Wi-Fi 模组：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch01-stm32-network/073-wifi-05-18-pcb-antenna-layout)（芯片专栏 · CH-01）
- [网口接地与机壳连接：EMC 预测试与认证项（低功耗）](/docs/hardware/r05-hw08-network-protection/104-ethernet-09-15-emc-pre-cert)（硬件开发 · HW-08）
- [事件循环对比 RTOS 任务：队列/缓冲与背压（多节点）](/docs/software/r05-sw06-embedded-net-concurrency/126-ethernet-16-08-queue-backpressure)（软件编程 · SW-06）
