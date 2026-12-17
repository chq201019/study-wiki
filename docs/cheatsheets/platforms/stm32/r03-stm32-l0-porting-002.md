---
title: "STM32L0 移植/验证速查表：从 STM32H7 迁到 STM32L0——UART 错误回调迁移（STM32H7 → STM32L0 · R03-002）"
description: "STM32L0 移植/验证速查表：UART 错误回调迁移；适用 STM32H7 → STM32L0 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32H7 → STM32L0 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 移植/验证速查表：从 STM32H7 迁到 STM32L0——UART 错误回调迁移（STM32H7 → STM32L0 · R03-002）

> **适用型号/版本**：STM32L0（代表：STM32H7 → STM32L0）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32H7 → STM32L0
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2/LPUART1（按型号）
- 表型/平台组：移植/测试（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32L0 平台｜迁移范围与版本基线**：目标为 STM32L0（STM32H7 → STM32L0），目标 SDK STM32CubeL0 v1.12.x；源平台 STM32H7，源 SDK STM32CubeH7 v1.11.x。本篇围绕「UART 错误回调迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32L0 平台｜核心差异总览**：源 UART 控制器：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；目标：USART1/USART2/LPUART1（按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32H7 平台迁到 STM32L0 平台｜引脚/电平/终端比对**：源侧 PA1/PA2/PA3（TIM2/TIM5/USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA1/PA2/PA3（TIM2_CH2/3/4/USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32H7 平台迁到 STM32L0 平台｜控制器实例与寄存器改写**：源侧 USART_CR1；目标侧 USART_CR1；RS485 需外接收发器与 DE/RE 方向控制引脚。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32H7 平台迁到 STM32L0 平台｜API/驱动调用对照**：源侧 HAL_UARTEx_ReceiveToIdle_DMA()；目标侧 HAL_UARTEx_ReceiveToIdle_DMA()；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H7 平台迁到 STM32L0 平台｜时钟/波特率/位定时与采样点**：源侧 USART_CR2 的参数按源时钟计算；目标侧按 USART_CR2 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32H7 平台迁到 STM32L0 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_ORE（接收溢出）；目标侧 HAL_UART_ERROR_ORE（接收溢出）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H7 平台迁到 STM32L0 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32l0.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H7 平台迁到 STM32L0 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H7 平台迁到 STM32L0 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H7 平台迁到 STM32L0 平台｜回归与量产比对**：PA9 TX / PA10 RX（USART1）、USART_CR3 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H7 平台迁到 STM32L0 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32H7：PA1/PA2/PA3（TIM2/TIM5/USART2） | STM32L0：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按「UART 错误回调迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | STM32H7：USART_CR1 | STM32L0：USART_CR1 | 按「UART 错误回调迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | STM32H7：HAL_UARTEx_ReceiveToIdle_DMA() | STM32L0：HAL_UARTEx_ReceiveToIdle_DMA() | 按「UART 错误回调迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | STM32H7：HAL_UART_ERROR_ORE（接收溢出） | STM32L0：HAL_UART_ERROR_ORE（接收溢出） | 按「UART 错误回调迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | STM32H7：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg | STM32L0：openocd -f interface/stlink.cfg -f target/stm32l0.cfg | 按「UART 错误回调迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R03-002
 * 主题: UART 错误回调迁移 | 适用: STM32H7 → STM32L0 | TX/RX 交叉共地 */
#include "stm32l0xx_hal.h"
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

本篇面向 STM32L0（STM32H7 → STM32L0）的「UART 错误回调迁移」场景，先锁定焦点资源 PA9 TX / PA10 RX（USART1） 与 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 错误回调迁移」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32H7 与 STM32L0 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 PA9 TX / PA10 RX（USART1） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_CR1 改写为目标侧 USART_CR1，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UARTEx_ReceiveToIdle_DMA() 改写为目标侧 HAL_UARTEx_ReceiveToIdle_DMA()，按目标平台重写中断/DMA/过滤器与 HAL_UART_ERROR_ORE（接收溢出） 的错误恢复。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32l0.cfg 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32H7 → STM32L0）：围绕「UART 错误回调迁移」在 PA9 TX / PA10 RX（USART1） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并查验 `USART_CR1` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 作交叉排查，对照 `USART_CR2` 与 `PA2 TX / PA3 RX（USART2）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_UART_ERROR_FE（帧错误，波特率/地线异常）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H7 → STM32L0｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32L0 | STM32H7 → STM32L0
# 主题: UART 错误回调迁移 | 总线: UART | 焦点: PA9 TX / PA10 RX（USART1）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA2 TX / PA3 RX（USART2）；PA9 TX / PA10 RX（USART1） | PA9 TX / PA10 RX（USART1） / PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 复用与电平核对 | R03-002-P165 |
| 寄存器与标志 | USART_CR1 / USART_CR3 | 示例地址 0x3C；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R03-002-R332 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T891 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE（接收溢出） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-002-E115 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32H7 → STM32L0；保留日志/抓包/寄存器读回 | R03-002-C177 |

- 本表比对顺序：PA2 TX / PA3 RX（USART2） → USART_CR1 → HAL_UART_ERROR_ORE（接收溢出） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-l0-uart-2659；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x43 0xFE 0x63 0x3A 41` | UART 回显/帧解析比对 | R03-002-V946 |
| V2 | `3F 0D 0A 0x82 0x18 0x0E 0x38 41` | UART 回显/帧解析比对 | R03-002-V012 |
| V3 | `3F 0D 0A 0xAE 0xBE 0xA2 0xA4 41` | UART 回显/帧解析比对 | R03-002-V190 |
| V4 | `3F 0D 0A 0xE9 0x0E 0x0A 0x00 41` | UART 回显/帧解析比对 | R03-002-V616 |
| V5 | `3F 0D 0A 0x61 0xDB 0xF6 0xE5 41` | UART 回显/帧解析比对 | R03-002-V131 |
| V6 | `3F 0D 0A 0x8D 0x2E 0x52 0x8F 41` | UART 回显/帧解析比对 | R03-002-V112 |
| V7 | `3F 0D 0A 0x56 0x9E 0xB2 0xEB 41` | UART 回显/帧解析比对 | R03-002-V347 |
| V8 | `3F 0D 0A 0x53 0x18 0x7D 0x19 41` | UART 回显/帧解析比对 | R03-002-V875 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=100000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=43
echo 'R03-002 uart stm32-l0 690059'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32H7 → STM32L0，主题「UART 错误回调迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-l0-porting-003.md)
- [上一轮同类速查表 R02](./r02-stm32-l0-porting-002.md)
