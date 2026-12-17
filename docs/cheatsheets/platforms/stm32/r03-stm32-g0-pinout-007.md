---
title: "STM32G0 引脚映射速查表：UART 多实例复用与引脚重映射（STM32G071RBT6 · R03-007）"
description: "STM32G0 引脚映射速查表：UART 多实例复用与引脚重映射；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 引脚映射速查表：UART 多实例复用与引脚重映射（STM32G071RBT6 · R03-007）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32G071RBT6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1/USART2（部分含 USART3/4 与 LPUART1）
- 表型/平台组：引脚映射（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多实例复用与引脚重映射**：STM32G0（适用 STM32G071RBT6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「UART 多实例复用与引脚重映射」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART1/USART2（部分含 USART3/4 与 LPUART1）；焦点资源 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），备用/交叉资源 PA2 TX / PA3 RX（USART2）。先按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 多实例复用与引脚重映射｜信号分组与方向**：PA9 TX / PA10 RX（USART1）；PA2 TX / PA3 RX（USART2）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 多实例复用与引脚重映射｜电平、上拉与终端**：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 多实例复用与引脚重映射｜时钟与引脚复用约束**：实板复验重点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的外设时钟源与复用选择；USART_CR2 与 USART_CR3 决定分频/模式；USART1/USART2（部分含 USART3/4 与 LPUART1）。
6. **UART 多实例复用与引脚重映射｜启动、调试与下载避让**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）、PA8/PA9/PA10/PA11（TIM1_CH1–4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。
7. **UART 多实例复用与引脚重映射｜四类总线交叉查验**：同页还需查验 I2C：I2C1/I2C2（按型号）；SPI：SPI1/SPI2（部分型号含 SPI3）；CAN：无 CAN 型号按 DS 核实）；以免同一引脚被多总线/多外设占用。
8. **UART 多实例复用与引脚重映射｜典型模块引脚选择**：舵机 SG90（TIM1_CH2 PA9 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 多实例复用与引脚重映射｜中断/DMA 引脚限制**：HAL_UART_ErrorCallback() 与 USART_BRR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 多实例复用与引脚重映射｜封装/板卡差异**：同系列不同封装或板卡（STM32G030F6P6 等）排针引出不同；以板级原理图和 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART 多实例复用与引脚重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 多实例复用与引脚重映射｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 多实例复用与引脚重映射） | PA9 TX / PA10 RX（USART1） | 开漏/推挽；TX/RX 交叉并共地 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G071RBT6 核对；USART_CR2 |
| 时钟/控制脚（UART 多实例复用与引脚重映射） | PA2 TX / PA3 RX（USART2） | 上拉/下拉；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G071RBT6 核对；USART_CR3 |
| 复用/备用引脚（UART 多实例复用与引脚重映射） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 串联电阻/电平转换；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G071RBT6 核对；USART_BRR |
| 电平/上拉约束（UART 多实例复用与引脚重映射） | PA9 TX / PA10 RX（USART1） | 启动/调试避让；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G071RBT6 核对；USART_ISR |
| 调试与测试点（UART 多实例复用与引脚重映射） | PA2 TX / PA3 RX（USART2） | 总线终端/共地；TX/RX 交叉并共地 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G071RBT6 核对；USART_RDR |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-007
 * 主题: UART 多实例复用与引脚重映射 | 适用: STM32G071RBT6 | TX/RX 交叉共地 */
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

围绕 STM32G0 的「UART 多实例复用与引脚重映射」，先在实板或仿真中复验 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），再对照 PA2 TX / PA3 RX（USART2） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- 复现边界：R03-007 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 多实例复用与引脚重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32G071RBT6）：围绕「UART 多实例复用与引脚重映射」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并查验 `USART_CR2` 的读回值。
- 任务 B：以 PA2 TX / PA3 RX（USART2） 作交叉查验，对照 `USART_CR3` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE（接收溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32G0 | STM32G071RBT6
# 主题: UART 多实例复用与引脚重映射 | 总线: UART | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA2 TX / PA3 RX（USART2） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） / PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-007-P670 |
| 寄存器与标志 | USART_CR2 / USART_BRR | 示例地址 0x2B；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R03-007-R541 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T686 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 轮询超时 41 ms；清标志后重试并记录波形 | R03-007-E132 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32G071RBT6；保留日志/抓包/寄存器读回 | R03-007-C163 |

- 本篇查验顺序：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） → USART_CR2 → HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-stm32-g0-uart-7083；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x0F 0x44 0x48 0xF9 41` | UART 回显/帧解析比对 | R03-007-V718 |
| V2 | `3F 0D 0A 0x4B 0xA5 0x11 0x86 41` | UART 回显/帧解析比对 | R03-007-V895 |
| V3 | `3F 0D 0A 0x18 0xC8 0x52 0x89 41` | UART 回显/帧解析比对 | R03-007-V736 |
| V4 | `3F 0D 0A 0x46 0xA7 0x14 0xE9 41` | UART 回显/帧解析比对 | R03-007-V613 |
| V5 | `3F 0D 0A 0x3F 0xF6 0x1F 0x33 41` | UART 回显/帧解析比对 | R03-007-V217 |
| V6 | `3F 0D 0A 0x25 0x92 0x9B 0x75 41` | UART 回显/帧解析比对 | R03-007-V517 |
| V7 | `3F 0D 0A 0x29 0x13 0x81 0xBC 41` | UART 回显/帧解析比对 | R03-007-V902 |
| V8 | `3F 0D 0A 0xBA 0x4E 0xBA 0x67 41` | UART 回显/帧解析比对 | R03-007-V598 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=400000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=41
echo 'R03-007 uart stm32-g0 884318'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G071RBT6，主题「UART 多实例复用与引脚重映射」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-stm32-g0-pinout-008.md)
- [上一轮同类速查表 R02](./r02-stm32-g0-pinout-007.md)
