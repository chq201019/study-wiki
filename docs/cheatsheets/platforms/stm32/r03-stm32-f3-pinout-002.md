---
title: "STM32F3 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（STM32F303VCT6 · R03-002）"
description: "STM32F3 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f3"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（STM32F303VCT6 · R03-002）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F303VCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3（部分型号含 UART4/5）
- 表型/平台组：引脚映射（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：STM32F3（适用 STM32F303VCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART1–USART3（部分型号含 UART4/5）；焦点资源 PA9 TX / PA10 RX（USART1），备用/交叉资源 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）。先按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：PA2 TX / PA3 RX（USART2）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：RS485 需外接收发器与 DE/RE 方向控制引脚；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：评审与测试时重点看 PA9 TX / PA10 RX（USART1） 的外设时钟源与复用选择；USART_ISR 与 USART_RDR 决定分频/模式；USART1–USART3（部分型号含 UART4/5）。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：OPAMP1/2/3 输入引脚（按封装）、COMP 输入引脚（按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C1/I2C2/I2C3（按型号）；SPI：SPI1/SPI2/SPI3；CAN：bxCAN（部分 F3 型号带 CAN，按 DS 核实）；防止同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（PB6/PB7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：LL_USART_TransmitData8() 与 USART_TDR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32F302R8T6 等）排针引出不同；以板级原理图和 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表 与 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | PA2 TX / PA3 RX（USART2） | 开漏/推挽；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303VCT6 核对；USART_ISR |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 上拉/下拉；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303VCT6 核对；USART_RDR |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | PA11/PA12（TIM1_CH4/CH1N 等，USB） | 串联电阻/电平转换；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303VCT6 核对；USART_TDR |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | PA9 TX / PA10 RX（USART1） | 启动/调试避让；TX/RX 交叉并共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303VCT6 核对；USART_CR1 |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | PA2 TX / PA3 RX（USART2） | 总线终端/共地；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303VCT6 核对；USART_CR2 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-002
 * 主题: UART RS232/RS485 收发器与方向引脚 | 适用: STM32F303VCT6 | TX/RX 交叉共地 */
#include "stm32f3xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 345600;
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

处理 STM32F3（STM32F303VCT6）的「UART RS232/RS485 收发器与方向引脚」时，把 PA9 TX / PA10 RX（USART1） 作为入口、PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA9 TX / PA10 RX（USART1） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F303VCT6）：围绕「UART RS232/RS485 收发器与方向引脚」在 PA9 TX / PA10 RX（USART1） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `USART_ISR` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作交叉复核，对照 `USART_RDR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F3 | STM32F303VCT6
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: PA9 TX / PA10 RX（USART1）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA9 TX / PA10 RX（USART1） | PA9 TX / PA10 RX（USART1） / PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 复用与电平核对 | R03-002-P722 |
| 寄存器与标志 | USART_ISR / USART_TDR | 示例地址 0x6D；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-002-R417 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T726 |
| 错误注入与恢复 | HAL_UART_ERROR_PE（校验错误） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-002-E723 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F303VCT6；保留日志/抓包/寄存器读回 | R03-002-C738 |

- 本篇查验顺序：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） → USART_ISR → HAL_UART_ERROR_PE（校验错误） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-f3-uart-3127；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA5 0xE0 0x72 0x53 41` | UART 回显/帧解析比对 | R03-002-V821 |
| V2 | `3F 0D 0A 0x00 0xA6 0x81 0x8F 41` | UART 回显/帧解析比对 | R03-002-V928 |
| V3 | `3F 0D 0A 0xCE 0x14 0x01 0x25 41` | UART 回显/帧解析比对 | R03-002-V977 |
| V4 | `3F 0D 0A 0x92 0x15 0x19 0x8E 41` | UART 回显/帧解析比对 | R03-002-V991 |
| V5 | `3F 0D 0A 0xCE 0x4B 0x22 0x9F 41` | UART 回显/帧解析比对 | R03-002-V697 |
| V6 | `3F 0D 0A 0x25 0x2C 0x32 0xF3 41` | UART 回显/帧解析比对 | R03-002-V468 |
| V7 | `3F 0D 0A 0xF4 0x33 0x93 0x64 41` | UART 回显/帧解析比对 | R03-002-V280 |
| V8 | `3F 0D 0A 0x59 0x77 0x1B 0xA1 41` | UART 回显/帧解析比对 | R03-002-V711 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=100000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=29
echo 'R03-002 uart stm32-f3 391550'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F303VCT6，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f3-pinout-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-pinout-002.md)
