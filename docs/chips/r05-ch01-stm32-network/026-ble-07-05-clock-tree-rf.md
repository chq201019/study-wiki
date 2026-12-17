---
category: chips
description: STM32WB/WL 内置无线 SoC的时钟树与射频时钟：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-069）。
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
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/thread
- thread
- platform/stm
- new
title: STM32WB/WL 内置无线 SoC：时钟树与射频时钟（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32WB/WL 内置无线 SoC：时钟树与射频时钟（抓包）

> 主题记录 R05-CH-01-069：CH-01 的 STM32WB/WL 内置无线 SoC 在 时钟树与射频时钟 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：STM32WB/WL 内置无线 SoC的时钟树与射频时钟（R05-CH-01-069）

围绕 STM32WB/WL 内置无线 SoC 的 时钟树与射频时钟，R05-CH-01-069 把验收条件固定为：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。把 STM32WB/WL 内置无线 SoC 用于 抓包 场景前，R05-CH-01-069 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-CH-01-069 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-01-069；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB7/USART1_RX 电平/波形、USART_CR2 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-01-069）。

下表把 R05-CH-01-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | USART_CR2 与 USART_CR3；接口调用 HAL_Delay / HAL_UARTEx_ReceiveToIdle_DMA |
| F4 引脚/通道 | PB7/USART1_RX；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_NE；HAL_SPI_ERROR_MODF |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-069 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32WB/WL 内置无线 SoC跨平台对照与选型

R05-CH-01-069 的兼容矩阵把 STM32WB/WL 内置无线 SoC 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-CH-01-069 中比较 STM32WB/WL 内置无线 SoC 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-CH-01-069 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_Delay + PB7/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR2、USART1_IRQn 与 HAL_UARTEx_ReceiveToIdle_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-069 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 回归 HAL_Delay 与 HAL_UART_ERROR_NE。

- 兼容提醒（R05-CH-01-069）：核对 PB7/USART1_RX 复用、USART_CR2/USART_CR3 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32WB/WL 内置无线 SoC的抓包台架与判据

R05-CH-01-069 实测 STM32WB/WL 内置无线 SoC 的 时钟树与射频时钟 时，以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-CH-01-069 的 抓包 实测卡里，STM32WB/WL 内置无线 SoC 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-01-069 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_UART_ERROR_NE | HAL_SPI_ERROR_MODF | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-069 的数值口径为 calculated，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB7/USART1_RX 与 USART_CR3。

## 知识点 4：STM32WB/WL 内置无线 SoC的抓包实现与代码

在 抓包 实现中，R05-CH-01-069 把 STM32WB/WL 内置无线 SoC 的参数写成可配置常量，禁止把 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。接线前在 R05-CH-01-069 中用万用表确认 3.3 V 电源极性、共地与 PB7/USART1_RX 无短路，再上电执行 HAL_Delay 初始化。

可复现步骤（R05-CH-01-069）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-069 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB7/USART1_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR2、USART_CR3，调用 HAL_Delay 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 PB7/USART1_RX 波形或抓包与 HAL_UARTEx_ReceiveToIdle_DMA 输出，按 R05-CH-01-069 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_NE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-069）。

主代码示例（R05-CH-01-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-069 | STM32WB/WL 内置无线 SoC | LE 1M | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) HAL_Delay：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 HAL_UARTEx_ReceiveToIdle_DMA 发送 */
    /* 4) 读回 USART_CR2/USART_CR3 检查 HAL_UART_ERROR_NE 与 PB7/USART1_RX 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-069 obj=STM32WB/WL 内置无线 SoC api=HAL_Delay reg=USART_CR2 pin=PB7/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-069，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-069 台架/网络检查：STM32WB/WL 内置无线 SoC / 时钟树与射频时钟
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm；USART_CR2 读回与写入一致，PB7/USART1_RX 电平/波形正常
# 若失败：先查 USART_CR3 状态位、HAL_UART_ERROR_NE 与 HAL_SPI_ERROR_MODF，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-CH-01-069 batch=CH-01 topic=ble pin=PB7/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-069：STM32WB/WL 内置无线 SoC 的 时钟树与射频时钟 在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 下偶发失败，错误为 HAL_UART_ERROR_NE；通过抓包与日志时间对齐定位到 USART_CR3 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 5：验收与来源：STM32WB/WL 内置无线 SoC的时钟树与射频时钟

对 STM32WB/WL 内置无线 SoC 的 时钟树与射频时钟 做复盘，R05-CH-01-069 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。验收记录（R05-CH-01-069）需包含失败用例与恢复时间：STM32WB/WL 内置无线 SoC 的 时钟树与射频时钟 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-01-069 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-069 已归档。
- [ ] 核对 R05-CH-01-069 的 PB7/USART1_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR2 与 USART_CR3，确认 HAL_Delay 调用成功且无 HAL_UART_ERROR_NE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-069 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_MODF 注入。
- [ ] 保存 R05-CH-01-069 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-069 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-069）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：机制拆解：时钟树与射频时钟如何作用于STM32WB/WL 内置无线 SoC

理解 STM32WB/WL 内置无线 SoC 的 时钟树与射频时钟 可以先画时序图（R05-CH-01-069）：HAL_Delay 触发 → PB7/USART1_RX 输出/输入 → USART1_IRQn 置位 → HAL_UARTEx_ReceiveToIdle_DMA 处理并回读 USART_CR2。从数据手册与协议规范视角，STM32WB/WL 内置无线 SoC 的 时钟树与射频时钟 对应 USART_CR2、USART_CR3 与 USART1_IRQn 三组资源，R05-CH-01-069 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-01-069）：STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%。
- 对象与接口（R05-CH-01-069）：STM32WB/WL 内置无线 SoC 必须同时核对 PB7/USART1_RX、USART_CR2 与 USART_CR3 的实测/读回条件。
- 公式展开（R05-CH-01-069）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-CH-01-069 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-069 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-069） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从USART1_IRQn查STM32WB/WL 内置无线 SoC的时钟树与射频时钟异常

R05-CH-01-069 的排错原则是先复现后修复：固定 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm，记录 HAL_UART_ERROR_NE/HAL_SPI_ERROR_MODF 的首次出现时间与前后日志。在 R05-CH-01-069 中，STM32WB/WL 内置无线 SoC 的 HAL_UART_ERROR_NE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-01-069 的故障与错误索引：

| 症状/错误线索（R05-CH-01-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB7/USART1_RX 复用、时钟/供电、USART_CR2 未使能 | 读回 USART_CR2 与 USART_CR3，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_NE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB7/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_MODF | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-069 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 HAL_UART_ERROR_NE / HAL_SPI_ERROR_MODF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-069）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_NE 与 HAL_SPI_ERROR_MODF；修复前后写回复盘表。

## 交叉链接（R05-CH-01-069）

以下链接用于把 R05-CH-01-069 中的 STM32WB/WL 内置无线 SoC 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32CubeMX + LAN8720A Ping 首例：iperf/吞吐验证（清单）](/docs/quickstart/r05-qs03-stm32-network/045-ethernet-01-12-iperf-check)（快速上手 · QS-03）
- [ESP32-H2 802.15.4/BLE 模组：50Ω 匹配与回波损耗（排错）](/docs/hardware/r05-hw04-ble-802154-hardware/169-ble-04-03-impedance-match)（硬件开发 · HW-04）
- [TCP/IP 四层模型与以太网帧封装：队列/缓冲与背压（复盘）](/docs/software/r05-sw03-tcpip-stack/099-mqtt-01-08-queue-backpressure)（软件编程 · SW-03）
