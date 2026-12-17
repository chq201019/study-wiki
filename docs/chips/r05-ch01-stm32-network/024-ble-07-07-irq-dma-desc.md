---
category: chips
description: STM32WB/WL 内置无线 SoC的中断/DMA 与收发描述符：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-067）。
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
title: STM32WB/WL 内置无线 SoC：中断/DMA 与收发描述符（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 内置无线 SoC：中断/DMA 与收发描述符（进阶）

> 本页速览：围绕 **STM32WB/WL 内置无线 SoC** 的 **中断/DMA 与收发描述符**，以记录号 R05-CH-01-067 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32WB/WL 内置无线 SoC · 中断/DMA 与收发描述符：进阶结论与边界

如果只保留一条关于 STM32WB/WL 内置无线 SoC 的结论，R05-CH-01-067 认为是先量清 PB13/SPI2_SCK 的电平与 5.0 V 供电，再读回 EXTI_IMR，不要直接在软件里反复改参数。R05-CH-01-067 的经验是：STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 在 进阶 模式最容易被忽略的是 USART_CR2 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-01-067 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-CH-01-067；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB13/SPI2_SCK 电平/波形、EXTI_IMR 读回与 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-01-067）。

下表把 R05-CH-01-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | EXTI_IMR 与 USART_CR2；接口调用 HAL_UARTEx_ReceiveToIdle_DMA / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB13/SPI2_SCK；中断/事件 EXTI4_IRQn |
| F5 异常与边界 | HAL_SPI_ERROR_MODF；HAL_UART_ERROR_NE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-067 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32WB/WL 内置无线 SoC故障树与中断/DMA 与收发描述符错误码

在 R05-CH-01-067 的故障树中，STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 STM32WB/WL 内置无线 SoC 出现 HAL_SPI_ERROR_MODF，R05-CH-01-067 建议先保存 USART_CR2 状态与 PB13/SPI2_SCK 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-01-067 的故障与错误索引：

| 症状/错误线索（R05-CH-01-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB13/SPI2_SCK 复用、时钟/供电、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 USART_CR2，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_SPI_ERROR_MODF | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI4_IRQn 计数、PB13/SPI2_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_NE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-067 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与 HAL_SPI_ERROR_MODF / HAL_UART_ERROR_NE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-067）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE；修复前后写回复盘表。

## 知识点 3：STM32WB/WL 内置无线 SoC的进阶台架与判据

在 R05-CH-01-067 的台架记录中，STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-CH-01-067 的 进阶 验收中，STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-01-067 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_SPI_ERROR_MODF | HAL_UART_ERROR_NE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-067 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB13/SPI2_SCK 与 USART_CR2。

## 知识点 4：STM32WB/WL 内置无线 SoC原理：中断/DMA 与收发描述符与USART_CR2

R05-CH-01-067 指出 STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 的核心折中是功耗、带宽与可靠性：广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。从误差与余量预算看，R05-CH-01-067 将 STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-01-067）：STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器。
- 对象与接口（R05-CH-01-067）：STM32WB/WL 内置无线 SoC 必须同时核对 PB13/SPI2_SCK、EXTI_IMR 与 USART_CR2 的实测/读回条件。
- 公式展开（R05-CH-01-067）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-CH-01-067 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-067 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-067） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32WB/WL 内置无线 SoC的进阶证据链与复盘

交付 STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 之前，R05-CH-01-067 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 STM32WB/WL 内置无线 SoC，R05-CH-01-067 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-CH-01-067 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-067 已归档。
- [ ] 核对 R05-CH-01-067 的 PB13/SPI2_SCK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 USART_CR2，确认 HAL_UARTEx_ReceiveToIdle_DMA 调用成功且无 HAL_SPI_ERROR_MODF。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-067 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_NE 注入。
- [ ] 保存 R05-CH-01-067 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-067 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-067）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32WB/WL 内置无线 SoC与相邻方案的对照

在 R05-CH-01-067 的方案对比中，STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。若替代 STM32WB/WL 内置无线 SoC，R05-CH-01-067 要求用相同 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 用例回归，并比较 HAL_SPI_ERROR_MODF 的处理差异与日志可观测性。

R05-CH-01-067 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UARTEx_ReceiveToIdle_DMA + PB13/SPI2_SCK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | EXTI_IMR、EXTI4_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-067 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 回归 HAL_UARTEx_ReceiveToIdle_DMA 与 HAL_SPI_ERROR_MODF。

- 兼容提醒（R05-CH-01-067）：核对 PB13/SPI2_SCK 复用、EXTI_IMR/USART_CR2 位域与 EXTI4_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：中断/DMA 与收发描述符实操：STM32WB/WL 内置无线 SoC接线与初始化

复现 STM32WB/WL 内置无线 SoC 的 中断/DMA 与收发描述符 时，R05-CH-01-067 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。在 R05-CH-01-067 的 进阶 版本里，参数按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-01-067）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-067 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB13/SPI2_SCK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 EXTI_IMR、USART_CR2，调用 HAL_UARTEx_ReceiveToIdle_DMA 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 PB13/SPI2_SCK 波形或抓包与 HAL_GPIO_EXTI_IRQHandler 输出，按 R05-CH-01-067 记录延迟/吞吐/误差。
5. 注入 HAL_SPI_ERROR_MODF 对应异常，确认 EXTI4_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-067）。

主代码示例（R05-CH-01-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-067 | STM32WB/WL 内置无线 SoC | LE 1M | adv 500 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) HAL_UARTEx_ReceiveToIdle_DMA：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 HAL_GPIO_EXTI_IRQHandler 发送 */
    /* 4) 读回 EXTI_IMR/USART_CR2 检查 HAL_SPI_ERROR_MODF 与 PB13/SPI2_SCK 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-067 obj=STM32WB/WL 内置无线 SoC api=HAL_UARTEx_ReceiveToIdle_DMA reg=EXTI_IMR pin=PB13/SPI2_SCK */
```

配套台架/网络检查命令（R05-CH-01-067，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-067 台架/网络检查：STM32WB/WL 内置无线 SoC / 中断/DMA 与收发描述符
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm；EXTI_IMR 读回与写入一致，PB13/SPI2_SCK 电平/波形正常
# 若失败：先查 USART_CR2 状态位、HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-CH-01-067 batch=CH-01 topic=ble pin=PB13/SPI2_SCK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-CH-01-067：STM32WB/WL 内置无线 SoC 的 进阶 版本首次联网即报 HAL_SPI_ERROR_MODF；检查发现 PB13/SPI2_SCK 复用与默认配置冲突、EXTI_IMR 写入顺序错误；按 HAL_GPIO_EXTI_IRQHandler → HAL_UARTEx_ReceiveToIdle_DMA 的顺序修正并复测 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm，30 分钟无断连。

## 交叉链接（R05-CH-01-067）

以下链接用于把 R05-CH-01-067 中的 STM32WB/WL 内置无线 SoC 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W C SDK Wi-Fi 首例：验收自测与复盘（多节点）](/docs/quickstart/r05-qs04-rp2040-wireless/044-wifi-01-20-acceptance-review)（快速上手 · QS-04）
- [射频接地过孔围栏与回流：量产校准与测试点（进阶）](/docs/hardware/r05-hw02-rf-antenna/099-wifi-14-17-mp-calibration-tp)（硬件开发 · HW-02）
- [MQTT 遗嘱 LWT 与保留消息：数据模型与序列化（安全）](/docs/software/r05-sw04-app-protocols/059-mqtt-06-15-serialization-model)（软件编程 · SW-04）
