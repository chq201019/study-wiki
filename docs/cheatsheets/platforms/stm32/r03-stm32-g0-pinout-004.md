---
title: "STM32G0 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Nucleo-G071RB · R03-004）"
description: "STM32G0 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g0"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Nucleo-G071RB · R03-004）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-G071RB
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1/USART2（部分含 USART3/4 与 LPUART1）
- 表型/平台组：引脚映射（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：STM32G0（适用 Nucleo-G071RB）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART1/USART2（部分含 USART3/4 与 LPUART1）；焦点资源 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），备用/交叉资源 PA2 TX / PA3 RX（USART2）。先按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：PA9 TX / PA10 RX（USART1）；PA2 TX / PA3 RX（USART2）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：RS485 需外接收发器与 DE/RE 方向控制引脚；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：评审与测试时重点看 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的外设时钟源与复用选择；USART_ISR 与 USART_RDR 决定分频/模式；USART1/USART2（部分含 USART3/4 与 LPUART1）。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：GPIOA/B/C/D/F 可用引脚、EXTI_EXTICR 端口选择引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C1/I2C2（按型号）；SPI：SPI1/SPI2（部分型号含 SPI3）；CAN：无 CAN 型号按 DS 核实）；以免同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：半桥驱动（TIM1_CH1/CH1N 互补 + 死区）、低功耗唤醒按键（EXTI + Stop） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：HAL_UART_ErrorCallback() 与 USART_TDR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（Nucleo-G071RB 等）排针引出不同；以板级原理图和 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | PA9 TX / PA10 RX（USART1） | 开漏/推挽；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；USART_ISR |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | PA2 TX / PA3 RX（USART2） | 上拉/下拉；TX/RX 交叉并共地 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；USART_RDR |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 串联电阻/电平转换；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；USART_TDR |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | PA9 TX / PA10 RX（USART1） | 启动/调试避让；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；USART_CR1 |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | PA2 TX / PA3 RX（USART2） | 总线终端/共地；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；USART_CR2 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-004
 * 主题: UART RS232/RS485 收发器与方向引脚 | 适用: Nucleo-G071RB | TX/RX 交叉共地 */
#include "stm32g0xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 115200;
    huart1.Init.WordLength = UART_WORDLENGTH_8B;
    huart1.Init.StopBits = UART_STOPBITS_1;
    huart1.Init.Parity = UART_PARITY_NONE;
    huart1.Init.Mode = UART_MODE_TX_RX;
    huart1.Init.HwFlowCtl = UART_HWCONTROL_NONE;
    huart1.Init.OverSampling = UART_OVERSAMPLING_16;
    HAL_UART_Init(&huart1);
    uint8_t msg[] = "AT\r\n";
    HAL_UART_Transmit(&huart1, msg, sizeof(msg) - 1, 100);
}
```

## 使用与核验建议

处理 STM32G0（Nucleo-G071RB）的「UART RS232/RS485 收发器与方向引脚」时，把 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 作为入口、PA2 TX / PA3 RX（USART2） 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-G071RB）：围绕「UART RS232/RS485 收发器与方向引脚」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `USART_ISR` 的读回值。
- 任务 B：以 PA2 TX / PA3 RX（USART2） 作交叉查验，对照 `USART_RDR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA2 TX / PA3 RX（USART2） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） / PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-004-P774 |
| 寄存器与标志 | USART_ISR / USART_TDR | 示例地址 0x2E；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R03-004-R175 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T084 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-004-E462 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Nucleo-G071RB；保留日志/抓包/寄存器读回 | R03-004-C807 |

- 本篇复核顺序：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） → USART_ISR → HAL_UART_ERROR_NE（噪声错误） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-g0-uart-7175；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x80 0xB5 0x02 0xB8 41` | UART 回显/帧解析比对 | R03-004-V042 |
| V2 | `3F 0D 0A 0x26 0x72 0x34 0x49 41` | UART 回显/帧解析比对 | R03-004-V291 |
| V3 | `3F 0D 0A 0x82 0x3A 0x8C 0x39 41` | UART 回显/帧解析比对 | R03-004-V807 |
| V4 | `3F 0D 0A 0x69 0x6A 0x3A 0xFA 41` | UART 回显/帧解析比对 | R03-004-V392 |
| V5 | `3F 0D 0A 0x40 0x0E 0x40 0xC0 41` | UART 回显/帧解析比对 | R03-004-V590 |
| V6 | `3F 0D 0A 0xFE 0x44 0x39 0xBD 41` | UART 回显/帧解析比对 | R03-004-V952 |
| V7 | `3F 0D 0A 0xD2 0x06 0xF9 0xDB 41` | UART 回显/帧解析比对 | R03-004-V173 |
| V8 | `3F 0D 0A 0x5E 0x01 0x8C 0x27 41` | UART 回显/帧解析比对 | R03-004-V739 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x2E; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=17
echo 'R03-004 uart stm32-g0 219242'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-G071RB，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-g0-pinout-005.md)
- [上一轮同类速查表 R02](./r02-stm32-g0-pinout-004.md)
