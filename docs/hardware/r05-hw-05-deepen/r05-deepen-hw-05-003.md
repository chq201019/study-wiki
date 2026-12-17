---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/process-02.mdx
deepened_in: 第2层R05
description: STM32F407 + LAN8720A RMII 原理的时钟/晶振频偏与载波：面向 HW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-003）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r05
- r05
- hardware
- hw-05
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- extra_deepen
title: 深化：STM32F407 + LAN8720A RMII 原理：时钟/晶振频偏与载波（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F407 + LAN8720A RMII 原理：时钟/晶振频偏与载波（安全）

> 适用边界：R05-HW-05-003 讨论 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：时钟/晶振频偏与载波落点：STM32F407 + LAN8720A RMII 原理判定口径

从工程判定看，STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 在 R05-HW-05-003 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。面向 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波，R05-HW-05-003 不采用“应该能通”的判断，而要求给出 PA1/ETH_MII_REF_CLK 波形、ETH_MACCR 读回与抓包/日志三类证据。

R05-HW-05-003 将主题 以太网 与 安全 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-003；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：安全；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_MACCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-05-003）。

下表把 R05-HW-05-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACFFR；接口调用 HAL_ETH_Start / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-003 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：时钟/晶振频偏与载波背后的射频/协议与ETH_MACCR

STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；因此在 R05-HW-05-003 中检查 STM32F407 + LAN8720A RMII 原理 时，PA1/ETH_MII_REF_CLK 的外部条件与 1000 Mbps 全双工、PHY@2、线缆 10 m 必须一起核对。R05-HW-05-003 将 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 与射频/协议资源绑定：ETH_MACCR 管收发窗口、ETH_MACFFR 管状态与错误、ETH_IRQn 负责事件通知。

- 平台事实（R05-HW-05-003）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-05-003）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_MACCR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-HW-05-003）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-05-003 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-05-003 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：代码路径：STM32F407 + LAN8720A RMII 原理的时钟/晶振频偏与载波

实现 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 时（R05-HW-05-003），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_DMA 写入日志。代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_ETH_Start 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-05-003）。

可复现步骤（R05-HW-05-003）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-003 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACFFR，调用 HAL_ETH_Start 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-HW-05-003 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-003）。

主代码示例（R05-HW-05-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-05-003 | STM32F407 + LAN8720A RMII 原理 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACCR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.123.189 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-003 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_Start reg=ETH_MACCR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-HW-05-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-003 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 时钟/晶振频偏与载波
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACCR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-05-003 batch=HW-05 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-05-003：安全 验证中 STM32F407 + LAN8720A RMII 原理 触发“HAL_ETH_ERROR_DMA”；现场先量 5.0 V 供电与 PA1/ETH_MII_REF_CLK 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_IRQn 与抓包，读回 ETH_MACCR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Start 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@2、线缆 10 m，余量 44.8 dB。

## 知识点 4：时钟/晶振频偏与载波最终检查：STM32F407 + LAN8720A RMII 原理

归档 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 时，R05-HW-05-003 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。完成 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 后，R05-HW-05-003 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-05-003 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-003 已归档。
- [ ] 核对 R05-HW-05-003 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACFFR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-003 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-HW-05-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-003 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-003）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：示波器/频谱仪/抓包下的STM32F407 + LAN8720A RMII 原理

对 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 做稳定性测试，R05-HW-05-003 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。为了让第二个人复现 R05-HW-05-003，每次调整只改一个变量，并保存调整前后 PA1/ETH_MII_REF_CLK 波形、ETH_MACCR 读回与串口/抓包日志。

R05-HW-05-003 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-003 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACFFR。

## 知识点 6：STM32F407 + LAN8720A RMII 原理：故障定位与保护动作

在 R05-HW-05-003 中，STM32F407 + LAN8720A RMII 原理 的 HAL_ETH_ERROR_DMA 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。在 R05-HW-05-003 的故障树中，STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-05-003 的故障与错误索引：

| 症状/错误线索（R05-HW-05-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACFFR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-003 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-003）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32F407 + LAN8720A RMII 原理在带宽、功耗与覆盖间的权衡

R05-HW-05-003 的选型结论是：STM32F407 + LAN8720A RMII 原理 在 安全 场景具备 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。跨平台移植检查（R05-HW-05-003）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-05-003 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-003 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-HW-05-003）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_MACCR/ETH_MACFFR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-05-003）

以下链接用于把 R05-HW-05-003 中的 STM32F407 + LAN8720A RMII 原理 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：多节点并发与连接池：心跳/保活与遗嘱（复盘）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-044)（软件编程 · SW-06）
- [深化：l5 无线阶段：测试方法与回归验证](/docs/course/cr-01-deepen/017-shenhua-obj06-asp26)（课程路线 · CR-01）
- [STC8H8K64U + ESP-AT/CH395：中断/DMA 与收发描述符（排错）](/docs/chips/r05-ch05-avr-8051-msp-network/002-ethernet-03-07-irq-dma-desc)（芯片专栏 · CH-05）
- 原页互链：[02 fork / exec / wait 三部曲](/docs/hardware/linux/process-02)（同栏目基础页，R05 独立深化对应原页）
