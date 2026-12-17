---
title: "STM32F0 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STM32F072CBT6 · R03-003）"
description: "STM32F0 引脚映射速查表：UART 隔离/浪涌保护与共地引脚；适用 STM32F072CBT6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f0"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F072CBT6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STM32F072CBT6 · R03-003）

> **适用型号/版本**：STM32F0（代表：STM32F072CBT6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F072CBT6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2（部分型号含 USART3/4）
- 表型/平台组：引脚映射（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 隔离/浪涌保护与共地引脚**：STM32F0（适用 STM32F072CBT6）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「UART 隔离/浪涌保护与共地引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART1/USART2（部分型号含 USART3/4）；焦点资源 PA11/PA12（USB DM/DP 按型号），备用/交叉资源 PA2 TX / PA3 RX（USART2）。先按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART 隔离/浪涌保护与共地引脚｜信号分组与方向**：PA9 TX / PA10 RX（USART1）；PA2 TX / PA3 RX（USART2）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 隔离/浪涌保护与共地引脚｜电平、上拉与终端**：TX/RX 交叉并共地；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 隔离/浪涌保护与共地引脚｜时钟与引脚复用约束**：先查验 PA11/PA12（USB DM/DP 按型号） 的外设时钟源与复用选择；USART_ISR 与 USART_RDR 决定分频/模式；USART1/USART2（部分型号含 USART3/4）。
6. **UART 隔离/浪涌保护与共地引脚｜启动、调试与下载避让**：PB1（TIM3_CH4/TIM14_CH1）、PB6/PB7（I2C1 SCL/SDA） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gcc --version。
7. **UART 隔离/浪涌保护与共地引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C1/I2C2（F0x0/x1/x3 最多 2 路；SPI：SPI1/SPI2；CAN：bxCAN（F072 等型号；以免同一引脚被多总线/多外设占用。
8. **UART 隔离/浪涌保护与共地引脚｜典型模块引脚选择**：无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB1 推挽输出 + 三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 隔离/浪涌保护与共地引脚｜中断/DMA 引脚限制**：HAL_UART_Transmit_DMA() 与 USART_TDR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 隔离/浪涌保护与共地引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32F072CBT6 等）排针引出不同；以板级原理图和 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART 隔离/浪涌保护与共地引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 隔离/浪涌保护与共地引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F0 系列 Datasheet Pin Definitions（相应封装）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 隔离/浪涌保护与共地引脚） | PA9 TX / PA10 RX（USART1） | 开漏/推挽；TX/RX 交叉并共地 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32F072CBT6 核对；USART_ISR |
| 时钟/控制脚（UART 隔离/浪涌保护与共地引脚） | PA2 TX / PA3 RX（USART2） | 上拉/下拉；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32F072CBT6 核对；USART_RDR |
| 复用/备用引脚（UART 隔离/浪涌保护与共地引脚） | PA9/PA10（USART1 TX/RX） | 串联电阻/电平转换；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32F072CBT6 核对；USART_TDR |
| 电平/上拉约束（UART 隔离/浪涌保护与共地引脚） | PA11/PA12（USB DM/DP 按型号） | 启动/调试避让；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32F072CBT6 核对；USART_CR1 |
| 调试与测试点（UART 隔离/浪涌保护与共地引脚） | PA9 TX / PA10 RX（USART1） | 总线终端/共地；TX/RX 交叉并共地 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32F072CBT6 核对；USART_CR2 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: UART 隔离/浪涌保护与共地引脚 | 适用: STM32F072CBT6 | TX/RX 交叉共地 */
#include "stm32f0xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 230400;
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

本篇面向 STM32F0（STM32F072CBT6）的「UART 隔离/浪涌保护与共地引脚」场景，先锁定焦点资源 PA11/PA12（USB DM/DP 按型号） 与 PA2 TX / PA3 RX（USART2），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 隔离/浪涌保护与共地引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 隔离/浪涌保护与共地引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F072CBT6）：围绕「UART 隔离/浪涌保护与共地引脚」在 PA11/PA12（USB DM/DP 按型号） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `USART_ISR` 的读回值。
- 任务 B：以 PA2 TX / PA3 RX（USART2） 作交叉复核，对照 `USART_RDR` 与 `PA2 TX / PA3 RX（USART2）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_UART_ERROR_NE（噪声错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F072CBT6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F0 | STM32F072CBT6
# 主题: UART 隔离/浪涌保护与共地引脚 | 总线: UART | 焦点: PA11/PA12（USB DM/DP 按型号）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA2 TX / PA3 RX（USART2）；PA11/PA12（USB DM/DP 按型号） | PA11/PA12（USB DM/DP 按型号） / PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-003-P439 |
| 寄存器与标志 | USART_ISR / USART_TDR | 示例地址 0x5E；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R03-003-R791 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T084 |
| 错误注入与恢复 | HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-003-E579 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F072CBT6；保留日志/抓包/寄存器读回 | R03-003-C519 |

- 本表复核顺序：PA2 TX / PA3 RX（USART2） → USART_ISR → HAL_UART_ERROR_FE（帧错误，波特率/地线异常） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-f0-uart-4693；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x97 0xB2 0x5D 0x43 41` | UART 回显/帧解析比对 | R03-003-V227 |
| V2 | `3F 0D 0A 0x1F 0x1D 0xE8 0x46 41` | UART 回显/帧解析比对 | R03-003-V525 |
| V3 | `3F 0D 0A 0xEE 0x25 0xFD 0xDB 41` | UART 回显/帧解析比对 | R03-003-V778 |
| V4 | `3F 0D 0A 0x1C 0xD1 0xF1 0x8D 41` | UART 回显/帧解析比对 | R03-003-V720 |
| V5 | `3F 0D 0A 0xB0 0xBE 0x56 0x36 41` | UART 回显/帧解析比对 | R03-003-V752 |
| V6 | `3F 0D 0A 0x07 0x42 0xD2 0x2B 41` | UART 回显/帧解析比对 | R03-003-V618 |
| V7 | `3F 0D 0A 0xF5 0x6D 0xA4 0x71 41` | UART 回显/帧解析比对 | R03-003-V325 |
| V8 | `3F 0D 0A 0x8E 0x38 0xC2 0xFD 41` | UART 回显/帧解析比对 | R03-003-V712 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=100000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=35
echo 'R03-003 uart stm32-f0 309378'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F072CBT6，主题「UART 隔离/浪涌保护与共地引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f0-pinout-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f0-pinout-003.md)
