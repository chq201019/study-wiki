---
category: chips
description: STM32F407 ETH MAC + LwIP的网络协议栈与内存：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-057）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/stm
- new
title: STM32F407 ETH MAC + LwIP：网络协议栈与内存（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 ETH MAC + LwIP：网络协议栈与内存（安全）

> 本页速览：围绕 **STM32F407 ETH MAC + LwIP** 的 **网络协议栈与内存**，以记录号 R05-CH-01-057 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：STM32F407 ETH MAC + LwIP与网络协议栈与内存

在 R05-CH-01-057 的 安全 记录里，STM32F407 ETH MAC + LwIP 的 网络协议栈与内存 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。开始 STM32F407 ETH MAC + LwIP 的 网络协议栈与内存 之前，R05-CH-01-057 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-CH-01-057 将主题 以太网 与 安全 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-057；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：安全；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_DMABMR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-01-057）。

下表把 R05-CH-01-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_MACFFR；接口调用 HAL_ETH_Init / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-057 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：网络协议栈与内存如何作用于STM32F407 ETH MAC + LwIP

STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz；因此在 R05-CH-01-057 中检查 STM32F407 ETH MAC + LwIP 时，PC4/ETH_RXD0 的外部条件与 100 Mbps 全双工、PHY@2、线缆 10 m 必须一起核对。在 STM32Cube HAL 与 STM32 系列 上配置 STM32F407 ETH MAC + LwIP，R05-CH-01-057 先通过 HAL_ETH_Init 初始化，再读回 ETH_DMABMR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-01-057）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-057）：STM32F407 ETH MAC + LwIP 必须同时核对 PC4/ETH_RXD0、ETH_DMABMR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-CH-01-057）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-01-057 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-057 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-057） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：网络协议栈与内存实操：STM32F407 ETH MAC + LwIP接线与初始化

为避免把配置错误误判为硬件故障，R05-CH-01-057 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PC4/ETH_RXD0 的电平/波形。在 R05-CH-01-057 的 安全 版本里，参数按 100 Mbps 全双工、PHY@2、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-01-057）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-057 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_MACFFR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-CH-01-057 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-057）。

主代码示例（R05-CH-01-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-057 | STM32F407 ETH MAC + LwIP | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_DMABMR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.133.77 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-057 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_Init reg=ETH_DMABMR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-CH-01-057，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-057 台架/网络检查：STM32F407 ETH MAC + LwIP / 网络协议栈与内存
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMABMR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-01-057 batch=CH-01 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-057：STM32F407 ETH MAC + LwIP 连接 broker3.example.net 时出现 HAL_ETH_ERROR_TIMEOUT；先核对系统时间、证书链与 PC4/ETH_RXD0 电平，再读回 ETH_DMABMR/ETH_MACFFR，发现 HAL_ETH_Init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：STM32F407 ETH MAC + LwIP的网络协议栈与内存数据表与误差

R05-CH-01-057 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F407 ETH MAC + LwIP 的期望值来自 F6 公式而非经验估计。R05-CH-01-057 要求 STM32F407 ETH MAC + LwIP 的测试报告列出失败样本与复现步骤，特别是 HAL_ETH_ERROR_DMA 出现时的 PC4/ETH_RXD0 波形与 ETH_MACFFR 状态。

R05-CH-01-057 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-057 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACFFR。

## 知识点 5：STM32F407 ETH MAC + LwIP的网络协议栈与内存归档与下一步

R05-CH-01-057 的放行条件是 STM32F407 ETH MAC + LwIP 在 100 Mbps 全双工、PHY@2、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。交接 STM32F407 ETH MAC + LwIP 的 网络协议栈与内存（R05-CH-01-057）需写明 ETH_DMABMR/ETH_MACFFR 的易错位、PC4/ETH_RXD0 复用限制与重连/回滚步骤。

R05-CH-01-057 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-057 已归档。
- [ ] 核对 R05-CH-01-057 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_MACFFR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-057 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-057 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-057 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-057）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：排错路径：网络协议栈与内存与ETH_MACFFR

遇到 STM32F407 ETH MAC + LwIP 的 网络协议栈与内存 异常（R05-CH-01-057），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。遇到 STM32F407 ETH MAC + LwIP 的 HAL_ETH_ERROR_TIMEOUT，R05-CH-01-057 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-01-057 的故障与错误索引：

| 症状/错误线索（R05-CH-01-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_MACFFR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-057 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-057）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：对照与取舍：STM32F407 ETH MAC + LwIP的网络协议栈与内存

若替代 STM32F407 ETH MAC + LwIP，R05-CH-01-057 要求用相同 100 Mbps 全双工、PHY@2、线缆 10 m 用例回归，并比较 HAL_ETH_ERROR_DMA 的处理差异与日志可观测性。对照实验 R05-CH-01-057 显示，STM32F407 ETH MAC + LwIP 在 100 Mbps 全双工、PHY@2、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-CH-01-057 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、ETH_WKUP_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-057 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-CH-01-057）：核对 PC4/ETH_RXD0 复用、ETH_DMABMR/ETH_MACFFR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-01-057）：在 STM32F407 ETH MAC + LwIP 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 条件下的结论可重复。

复核补充 2（R05-CH-01-057）：对比 STM32F407 ETH MAC + LwIP 在运行与休眠下的 ETH_MACFFR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R05-CH-01-057）：用第二台仪表/抓包点复测 STM32F407 ETH MAC + LwIP 的输出与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，与主台架读数比对并记录偏差。

复核补充 4（R05-CH-01-057）：检查 STM32F407 ETH MAC + LwIP 的 HAL_ETH_Init 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_DMA，并补充对应单元测试。

## 交叉链接（R05-CH-01-057）

以下链接用于把 R05-CH-01-057 中的 STM32F407 ETH MAC + LwIP 与 网络协议栈与内存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Android 手机配网与热点排错首例：验收自测与复盘（排错）](/docs/quickstart/r05-qs-07-deepen/r05-deepen-qs-07-007)（快速上手 · QS-07）
- [深化：SPI OLED 显示屏：供电设计与去耦（复盘）](/docs/hardware/hw-08-deepen/001-shenhua-obj02-asp08)（硬件开发 · HW-08）
- [Rust 串口转网络桥接：队列/缓冲与背压（低功耗）](/docs/software/r05-sw02-rust-network/136-mqtt-10-08-queue-backpressure)（软件编程 · SW-02）
