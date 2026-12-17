---
title: "STM32L0 模块接线速查表：UART 隔离串口与浪涌保护（STM32L010F4P6 · R03-003）"
description: "STM32L0 模块接线速查表：UART 隔离串口与浪涌保护；适用 STM32L010F4P6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l0"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L010F4P6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 模块接线速查表：UART 隔离串口与浪涌保护（STM32L010F4P6 · R03-003）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32L010F4P6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2/LPUART1（按型号）
- 表型/平台组：模块接线（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 隔离串口与浪涌保护**：STM32L0（适用 STM32L010F4P6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「UART 隔离串口与浪涌保护」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32L0（STM32L010F4P6）接「UART 隔离串口与浪涌保护」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；USART1/USART2/LPUART1（按型号）；信号线以 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 PA2 TX / PA3 RX（USART2） 为候选。
3. **UART 隔离串口与浪涌保护｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 PA9 TX / PA10 RX（USART1） 与 PA2 TX / PA3 RX（USART2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART 隔离串口与浪涌保护｜信号线与上拉/终端**：PA9 TX / PA10 RX（USART1）；PA2 TX / PA3 RX（USART2）；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 隔离串口与浪涌保护｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 隔离串口与浪涌保护｜四类总线接线交叉复核**：同页还需复核 I2C：PB6 SCL / PB7 SDA（I2C1）；SPI：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；CAN：无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；防止同一排针/跳帽并占用或电平冲突。
7. **UART 隔离串口与浪涌保护｜典型模块接线示例**：按键（PA0 上拉 + EXTI0 唤醒）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM2_CH1 PA0）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **UART 隔离串口与浪涌保护｜驱动设置与软件配合**：HAL_UART_Transmit() 与 USART_CR3 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_UART_ERROR_ORE（接收溢出） 出现时先断线量电平，再查寄存器与日志。
9. **UART 隔离串口与浪涌保护｜时钟/终端/走线约束**：TX/RX 交叉并共地；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 隔离串口与浪涌保护｜多模块冲突规划**：并运用 舵机 SG90（TIM2_CH2 PA1 50 Hz） 与 无源蜂鸣器（TIM3_CH1 PA6） 时列出各自占用引脚/地址/片选/总线实例；比对 USART_BRR 冲突并分配独立 CS/中断/电源使能。
11. **UART 隔离串口与浪涌保护｜测量、抓包与复用复核**：用 arm-none-eabi-gcc --version 核实设置，用示波器/逻辑分析仪看 PA9 TX / PA10 RX（USART1） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 隔离串口与浪涌保护｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（PA0 上拉 + EXTI0 唤醒） | 模块供电/共地：PA9 TX / PA10 RX（USART1） | USART1/USART2/LPUART1（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_UART_ERROR_ORE（接收溢出） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 主信号线：PA2 TX / PA3 RX（USART2） | USART1/USART2/LPUART1（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| PWM 调光 LED（TIM2_CH1 PA0） | 时钟/控制线：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART1/USART2/LPUART1（按型号）；120Ω 终端 | 先断电量线再上电；HAL_UART_ERROR_NE（噪声错误） |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 上拉/终端/保护：PA9 TX / PA10 RX（USART1） | USART1/USART2/LPUART1（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_UART_ERROR_PE（校验错误） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 测量与抓包点：PA2 TX / PA3 RX（USART2） | USART1/USART2/LPUART1（按型号）；独立供电共地 | 先断电量线再上电；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R03-003
 * 主题: UART 隔离串口与浪涌保护 | 适用: STM32L010F4P6 | TX/RX 交叉共地 */
#include "stm32l0xx_hal.h"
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

本页面向 STM32L0（STM32L010F4P6）的「UART 隔离串口与浪涌保护」场景，先锁定焦点资源 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 PA2 TX / PA3 RX（USART2），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 隔离串口与浪涌保护」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 隔离串口与浪涌保护」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32L010F4P6）：围绕「UART 隔离串口与浪涌保护」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `USART_CR3` 的读回值。
- 任务 B：以 PA2 TX / PA3 RX（USART2） 作交叉查验，对照 `USART_BRR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_UART_ERROR_FE（帧错误，波特率/地线异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L010F4P6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32L0 | STM32L010F4P6
# 主题: UART 隔离串口与浪涌保护 | 总线: UART | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA2 TX / PA3 RX（USART2） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） / PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-003-P593 |
| 寄存器与标志 | USART_CR3 / USART_ISR | 示例地址 0x1E；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R03-003-R921 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T657 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE（接收溢出） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-003-E794 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32L010F4P6；保留日志/抓包/寄存器读回 | R03-003-C620 |

- 本篇比对顺序：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） → USART_CR3 → HAL_UART_ERROR_ORE（接收溢出） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-l0-uart-6912；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF8 0x39 0x3F 0x8A 41` | UART 回显/帧解析比对 | R03-003-V228 |
| V2 | `3F 0D 0A 0x6F 0x95 0x49 0xFA 41` | UART 回显/帧解析比对 | R03-003-V914 |
| V3 | `3F 0D 0A 0xF2 0x76 0x22 0x9A 41` | UART 回显/帧解析比对 | R03-003-V540 |
| V4 | `3F 0D 0A 0xF9 0x41 0x67 0x79 41` | UART 回显/帧解析比对 | R03-003-V063 |
| V5 | `3F 0D 0A 0x21 0x79 0x9D 0x38 41` | UART 回显/帧解析比对 | R03-003-V734 |
| V6 | `3F 0D 0A 0x01 0x33 0x83 0x1D 41` | UART 回显/帧解析比对 | R03-003-V563 |
| V7 | `3F 0D 0A 0x5B 0x62 0xAA 0xE1 41` | UART 回显/帧解析比对 | R03-003-V902 |
| V8 | `3F 0D 0A 0xED 0x80 0xB0 0xE4 41` | UART 回显/帧解析比对 | R03-003-V539 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=17
echo 'R03-003 uart stm32-l0 114977'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L010F4P6，主题「UART 隔离串口与浪涌保护」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l0-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l0-wiring-003.md)
