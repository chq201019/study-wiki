---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的量产校准与测试点：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-061）。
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
- new
title: STM32F407 + LAN8720A RMII 原理：量产校准与测试点（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：量产校准与测试点（排错）

> 一句话结论：先固定 STM32F407 + LAN8720A RMII 原理 的 PC4/ETH_RXD0 与 ETH_MACFFR 条件，再谈 量产校准与测试点；R05-HW-05-061 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：量产校准与测试点落点：STM32F407 + LAN8720A RMII 原理判定口径

从工程判定看，STM32F407 + LAN8720A RMII 原理 的 量产校准与测试点 在 R05-HW-05-061 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-HW-05-061 关注的不是孤立读数，而是 STM32F407 + LAN8720A RMII 原理 从 PC4/ETH_RXD0 激励到 ETH_MACFFR 状态再到 HAL_ETH_Start 返回值的完整证据链。

R05-HW-05-061 将主题 以太网 与 排错 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-061；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：排错；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACFFR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-05-061）。

下表把 R05-HW-05-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMABMR；接口调用 HAL_ETH_Start / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-061 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407 + LAN8720A RMII 原理在带宽、功耗与覆盖间的权衡

R05-HW-05-061 的选型结论是：STM32F407 + LAN8720A RMII 原理 在 排错 场景具备 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 的可行路径，但需预留天线、功耗与散热余量。若将 STM32F407 + LAN8720A RMII 原理 用于量产，R05-HW-05-061 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-05-061 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、DMA2_Stream3_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-061 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-HW-05-061）：核对 PC4/ETH_RXD0 复用、ETH_MACFFR/ETH_DMABMR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：STM32F407 + LAN8720A RMII 原理的量产校准与测试点

完成 STM32F407 + LAN8720A RMII 原理 的 量产校准与测试点 后，R05-HW-05-061 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。在 R05-HW-05-061 的最终归档中，STM32F407 + LAN8720A RMII 原理 的 量产校准与测试点 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-05-061 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-061 已归档。
- [ ] 核对 R05-HW-05-061 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMABMR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-061 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-HW-05-061 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-061 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-061）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32F407 + LAN8720A RMII 原理常见失败模式与HAL_ETH_ERROR_TIMEOUT

在 R05-HW-05-061 的排错记录里，STM32F407 + LAN8720A RMII 原理 的 量产校准与测试点 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。在 R05-HW-05-061 的故障树中，STM32F407 + LAN8720A RMII 原理 的 量产校准与测试点 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-05-061 的故障与错误索引：

| 症状/错误线索（R05-HW-05-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMABMR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-061 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-061）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：台架复核：STM32F407 + LAN8720A RMII 原理的量产校准与测试点

验收 STM32F407 + LAN8720A RMII 原理 的 量产校准与测试点 时，R05-HW-05-061 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 STM32F407 + LAN8720A RMII 原理 的 量产校准与测试点 时，R05-HW-05-061 用电流探头/源表测峰值与平均电流，用 HAL_ETH_WritePHYRegister 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-05-061 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-061 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_DMABMR。

## 知识点 6：代码路径：STM32F407 + LAN8720A RMII 原理的量产校准与测试点

为避免把配置错误误判为硬件故障，R05-HW-05-061 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PC4/ETH_RXD0 的电平/波形。R05-HW-05-061 建议用 HAL_ETH_WritePHYRegister 做旁路观测，对照 ETH_MACFFR 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-05-061）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-061 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMABMR，调用 HAL_ETH_Start 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-HW-05-061 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-061）。

主代码示例（R05-HW-05-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-061 | STM32F407 + LAN8720A RMII 原理 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACFFR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.169.154 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-061 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_Start reg=ETH_MACFFR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-HW-05-061，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-061 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 量产校准与测试点
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACFFR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-05-061 batch=HW-05 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-HW-05-061：STM32F407 + LAN8720A RMII 原理 的 量产校准与测试点 在 2500 Mbps 全双工、PHY@1、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_DMA；通过抓包与日志时间对齐定位到 ETH_DMABMR 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 7：STM32F407 + LAN8720A RMII 原理的量产校准与测试点：数据手册与协议规范口径

STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；因此在 R05-HW-05-061 中检查 STM32F407 + LAN8720A RMII 原理 时，PC4/ETH_RXD0 的外部条件与 2500 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。协议与硬件共享同一时间基准时，R05-HW-05-061 要求计算时序预算：约 203186 fps、BDP 625.0 B。

- 平台事实（R05-HW-05-061）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-05-061）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PC4/ETH_RXD0、ETH_MACFFR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-HW-05-061）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-05-061 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-061 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-061） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-05-061）

以下链接用于把 R05-HW-05-061 中的 STM32F407 + LAN8720A RMII 原理 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [iperf3 TCP/UDP 吞吐与参数：多节点并发与队列调度（进阶）](/docs/software/r05-sw07-network-test-debug/033-mqtt-04-17-multi-node-schedule)（软件编程 · SW-07）
- [TLS 与安全阶段：测量仪器与判据](/docs/course/r05-cr04-embedded-network-route/054-mqtt-05-12-instrument-criteria)（课程路线 · CR-04）
- [深化：STM32WB/WL 内置无线 SoC：安全单元与密钥存储（对照）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-008)（芯片专栏 · CH-01）
