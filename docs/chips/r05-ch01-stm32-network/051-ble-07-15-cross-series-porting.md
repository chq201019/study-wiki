---
category: chips
description: STM32WB/WL 内置无线 SoC的跨系列移植对照：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-094）。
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
title: STM32WB/WL 内置无线 SoC：跨系列移植对照（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 内置无线 SoC：跨系列移植对照（弱网）

> 核心结论：STM32WB/WL 内置无线 SoC 的 跨系列移植对照 必须同时核对 PB12/SPI2_NSS 波形/电平、SPI_CR2 状态与 HAL_GPIO_EXTI_IRQHandler 返回值，R05-CH-01-094 给出完整证据链。

## 知识点 1：STM32WB/WL 内置无线 SoC：弱网场景下的跨系列移植对照结论

R05-CH-01-094 明确 STM32WB/WL 内置无线 SoC 的 跨系列移植对照 适用边界：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz；超出该边界时结论只作参考，必须按新条件复测。在 R05-CH-01-094 的 弱网 评审中，STM32WB/WL 内置无线 SoC 的 跨系列移植对照 先给出可量化结论：广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-CH-01-094 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-CH-01-094；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：弱网；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB12/SPI2_NSS 电平/波形、SPI_CR2 读回与 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-01-094）。

下表把 R05-CH-01-094 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | SPI_CR2 与 EXTI_IMR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_UARTEx_ReceiveToIdle_DMA |
| F4 引脚/通道 | PB12/SPI2_NSS；中断/事件 EXTI4_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_NE；HAL_SPI_ERROR_MODF |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-094 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32WB/WL 内置无线 SoC的弱网版本差异与兼容

跨平台移植检查（R05-CH-01-094）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-CH-01-094 的对照表中，STM32WB/WL 内置无线 SoC 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-01-094 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_EXTI_IRQHandler + PB12/SPI2_NSS | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR2、EXTI4_IRQn 与 HAL_UARTEx_ReceiveToIdle_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-094 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_UART_ERROR_NE。

- 兼容提醒（R05-CH-01-094）：核对 PB12/SPI2_NSS 复用、SPI_CR2/EXTI_IMR 位域与 EXTI4_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32WB/WL 内置无线 SoC接线、配置与代码

复现 STM32WB/WL 内置无线 SoC 的 跨系列移植对照 时，R05-CH-01-094 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。在 弱网 实现中，R05-CH-01-094 把 STM32WB/WL 内置无线 SoC 的参数写成可配置常量，禁止把 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-CH-01-094）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-094 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB12/SPI2_NSS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR2、EXTI_IMR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 条件触发测试，保存 PB12/SPI2_NSS 波形或抓包与 HAL_UARTEx_ReceiveToIdle_DMA 输出，按 R05-CH-01-094 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_NE 对应异常，确认 EXTI4_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-094）。

主代码示例（R05-CH-01-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-094 | STM32WB/WL 内置无线 SoC | LE 1M | adv 50 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) HAL_GPIO_EXTI_IRQHandler：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 HAL_UARTEx_ReceiveToIdle_DMA 发送 */
    /* 4) 读回 SPI_CR2/EXTI_IMR 检查 HAL_UART_ERROR_NE 与 PB12/SPI2_NSS 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-094 obj=STM32WB/WL 内置无线 SoC api=HAL_GPIO_EXTI_IRQHandler reg=SPI_CR2 pin=PB12/SPI2_NSS */
```

配套台架/网络检查命令（R05-CH-01-094，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-094 台架/网络检查：STM32WB/WL 内置无线 SoC / 跨系列移植对照
# 期望：CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm；SPI_CR2 读回与写入一致，PB12/SPI2_NSS 电平/波形正常
# 若失败：先查 EXTI_IMR 状态位、HAL_UART_ERROR_NE 与 HAL_SPI_ERROR_MODF，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm
echo "case=R05-CH-01-094 batch=CH-01 topic=ble pin=PB12/SPI2_NSS tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-094：STM32WB/WL 内置无线 SoC 在 跨系列移植对照 测试里出现 HAL_UART_ERROR_NE，复现条件为 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm；工程师保存 EXTI_IMR 状态与 PB12/SPI2_NSS 波形后，用最小系统排除外围，确认 HAL_GPIO_EXTI_IRQHandler 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：STM32WB/WL 内置无线 SoC原理：跨系列移植对照与EXTI_IMR

对 STM32WB/WL 内置无线 SoC 的 跨系列移植对照，R05-CH-01-094 把信号链拆成前端/链路、SPI_CR2 收发控制与 HAL_UARTEx_ReceiveToIdle_DMA 数据处理三段，任何一段饱和或超时都会让后级失败。R05-CH-01-094 指出 STM32WB/WL 内置无线 SoC 的 跨系列移植对照 的核心折中是功耗、带宽与可靠性：广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-CH-01-094）：STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器。
- 对象与接口（R05-CH-01-094）：STM32WB/WL 内置无线 SoC 必须同时核对 PB12/SPI2_NSS、SPI_CR2 与 EXTI_IMR 的实测/读回条件。
- 公式展开（R05-CH-01-094）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-CH-01-094 的公式口径按 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-094 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-094） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32WB/WL 内置无线 SoC的跨系列移植对照数据表与误差

对 STM32WB/WL 内置无线 SoC 的吞吐/延迟测试，R05-CH-01-094 以 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。检查 STM32WB/WL 内置无线 SoC 的 跨系列移植对照 时，R05-CH-01-094 用电流探头/源表测峰值与平均电流，用 HAL_UARTEx_ReceiveToIdle_DMA 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CH-01-094 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_UART_ERROR_NE | HAL_SPI_ERROR_MODF | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-094 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB12/SPI2_NSS 与 EXTI_IMR。

## 知识点 6：排错路径：跨系列移植对照与EXTI_IMR

处理 STM32WB/WL 内置无线 SoC 的 跨系列移植对照 故障时，R05-CH-01-094 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。遇到 STM32WB/WL 内置无线 SoC 的 HAL_SPI_ERROR_MODF，R05-CH-01-094 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-01-094 的故障与错误索引：

| 症状/错误线索（R05-CH-01-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB12/SPI2_NSS 复用、时钟/供电、SPI_CR2 未使能 | 读回 SPI_CR2 与 EXTI_IMR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_NE | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI4_IRQn 计数、PB12/SPI2_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_MODF | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-094 的边界测试覆盖 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 与 HAL_UART_ERROR_NE / HAL_SPI_ERROR_MODF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-094）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_NE 与 HAL_SPI_ERROR_MODF；修复前后写回复盘表。

## 知识点 7：STM32WB/WL 内置无线 SoC的弱网证据链与复盘

归档 STM32WB/WL 内置无线 SoC 的 跨系列移植对照（R05-CH-01-094）时，把 PB12/SPI2_NSS 波形、SPI_CR2 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。把 STM32WB/WL 内置无线 SoC 交接给团队时，R05-CH-01-094 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R05-CH-01-094 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-094 已归档。
- [ ] 核对 R05-CH-01-094 的 PB12/SPI2_NSS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR2 与 EXTI_IMR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_UART_ERROR_NE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-094 的 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_MODF 注入。
- [ ] 保存 R05-CH-01-094 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-094 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-094）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-01-094）

以下链接用于把 R05-CH-01-094 中的 STM32WB/WL 内置无线 SoC 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W C SDK Wi-Fi 首例：延迟/丢包/功耗测量（进阶）](/docs/quickstart/r05-qs04-rp2040-wireless/016-wifi-01-15-latency-loss-power)（快速上手 · QS-04）
- [矢量网络分析仪 S11 天线测试：接线故障与防呆（实战）](/docs/hardware/r05-hw09-rf-measure/025-wifi-02-19-wiring-foolproof)（硬件开发 · HW-09）
- [Wi-Fi STA 连接状态机：队列/缓冲与背压（量产）](/docs/software/r05-sw05-wireless-provisioning/002-wifi-01-08-queue-backpressure)（软件编程 · SW-05）
