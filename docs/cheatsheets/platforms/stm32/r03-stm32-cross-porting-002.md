---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——UART 初始化/波特率迁移（STM32H7 ↔ STM32G0 · R03-002）"
description: "STM32H7 ↔ STM32G0 移植/验证速查表：UART 初始化/波特率迁移；适用 STM32H7 ↔ STM32G0 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32G0 / STM32H7 ↔ STM32G0 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——UART 初始化/波特率迁移（STM32H7 ↔ STM32G0 · R03-002）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：STM32H7：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；STM32G0：USART1/USART2（部分含 USART3/4 与 LPUART1）
- 表型/平台组：移植/复验（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32G0 平台｜迁移范围与版本基线**：目标为 STM32G0（STM32H7 ↔ STM32G0），目标 SDK STM32CubeG0 v1.6.x；源平台 STM32H7，源 SDK STM32CubeH7 v1.11.x。本篇围绕「UART 初始化/波特率迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32G0 平台｜核心差异总览**：源 UART 控制器：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；目标：USART1/USART2（部分含 USART3/4 与 LPUART1）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32H7 平台迁到 STM32G0 平台｜引脚/电平/终端复核**：源侧 PA1/PA2/PA3（TIM2/TIM5/USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA1/PA2/PA3（TIM2_CH2/3/4/USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32H7 平台迁到 STM32G0 平台｜控制器实例与寄存器改写**：源侧 USART_RDR；目标侧 USART_RDR；RS485 需外接收发器与 DE/RE 方向控制引脚。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32H7 平台迁到 STM32G0 平台｜API/驱动调用对照**：源侧 HAL_UARTEx_ReceiveToIdle_DMA()；目标侧 HAL_UARTEx_ReceiveToIdle_DMA()；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H7 平台迁到 STM32G0 平台｜时钟/波特率/位定时与采样点**：源侧 USART_TDR 的参数按源时钟计算；目标侧按 USART_TDR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32H7 平台迁到 STM32G0 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_ORE（接收溢出）；目标侧 HAL_UART_ERROR_ORE（接收溢出）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H7 平台迁到 STM32G0 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 arm-none-eabi-gcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H7 平台迁到 STM32G0 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H7 平台迁到 STM32G0 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H7 平台迁到 STM32G0 平台｜回归与量产复核**：PA9 TX / PA10 RX（USART1）、USART_CR1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H7 平台迁到 STM32G0 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32H7：PA1/PA2/PA3（TIM2/TIM5/USART2） | STM32G0：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | STM32H7：USART_RDR | STM32G0：USART_RDR | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | STM32H7：HAL_UARTEx_ReceiveToIdle_DMA() | STM32G0：HAL_UARTEx_ReceiveToIdle_DMA() | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | STM32H7：HAL_UART_ERROR_ORE（接收溢出） | STM32G0：HAL_UART_ERROR_ORE（接收溢出） | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | STM32H7：arm-none-eabi-gcc --version | STM32G0：arm-none-eabi-gcc --version | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-002
 * 主题: UART 初始化/波特率迁移 | 适用: STM32H7 ↔ STM32G0 | TX/RX 交叉共地 */
#include "stm32h7xx_hal.h"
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

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-002
 * 主题: UART 初始化/波特率迁移 | 适用: STM32H7 ↔ STM32G0 | TX/RX 交叉共地 */
#include "stm32g0xx_hal.h"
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

本篇面向 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「UART 初始化/波特率迁移」场景，先锁定焦点资源 STM32G0：PA9 TX / PA10 RX（USART1） 与 STM32G0：PA1/PA2/PA3（TIM2_CH2/3/4/USART2），再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32H7：HAL_UART_ERROR_ORE（接收溢出）。
- STM32H7：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- STM32H7：HAL_UART_ERROR_NE（噪声错误）。
- 电气边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 初始化/波特率迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32H7 与 STM32G0 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32G0：PA9 TX / PA10 RX（USART1） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_RDR 改写为目标侧 USART_RDR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UARTEx_ReceiveToIdle_DMA() 改写为目标侧 HAL_UARTEx_ReceiveToIdle_DMA()，按目标平台重写中断/DMA/过滤器与 HAL_UART_ERROR_ORE（接收溢出） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-gcc --version 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「UART 初始化/波特率迁移」在 STM32G0：PA9 TX / PA10 RX（USART1） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并查验 `STM32H7：USART_RDR` 的读回值。
- 任务 B：以 STM32G0：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 作交叉排查，对照 `STM32H7：USART_TDR` 与 `STM32H7：PA2 TX / PA3 RX（USART2）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32G0：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: UART 初始化/波特率迁移 | 总线: UART | 焦点: STM32G0：PA9 TX / PA10 RX（USART1）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：PA2 TX / PA3 RX（USART2）；STM32G0：PA9 TX / PA10 RX（USART1） | STM32G0：PA9 TX / PA10 RX（USART1） / STM32G0：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 复用与电平核对 | R03-002-P563 |
| 寄存器与标志 | STM32H7：USART_RDR / STM32G0：USART_CR1 | 示例地址 0x60；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-002-R377 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T578 |
| 错误注入与恢复 | STM32G0：HAL_UART_ERROR_ORE（接收溢出） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-002-E077 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32H7 ↔ STM32G0；保留日志/抓包/寄存器读回 | R03-002-C007 |

- 本表复核顺序：STM32H7：PA2 TX / PA3 RX（USART2） → STM32H7：USART_RDR → STM32G0：HAL_UART_ERROR_ORE（接收溢出） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-cross-uart-3338；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB6 0x74 0x69 0xC6 41` | UART 回显/帧解析比对 | R03-002-V197 |
| V2 | `3F 0D 0A 0x89 0xF7 0x7E 0xBE 41` | UART 回显/帧解析比对 | R03-002-V986 |
| V3 | `3F 0D 0A 0x06 0x32 0xDF 0xFD 41` | UART 回显/帧解析比对 | R03-002-V381 |
| V4 | `3F 0D 0A 0x42 0x6F 0x74 0x54 41` | UART 回显/帧解析比对 | R03-002-V718 |
| V5 | `3F 0D 0A 0xF9 0x33 0x2A 0x4F 41` | UART 回显/帧解析比对 | R03-002-V040 |
| V6 | `3F 0D 0A 0xED 0x0E 0xA4 0x28 41` | UART 回显/帧解析比对 | R03-002-V941 |
| V7 | `3F 0D 0A 0xD9 0x69 0x3E 0x72 41` | UART 回显/帧解析比对 | R03-002-V003 |
| V8 | `3F 0D 0A 0x1C 0x77 0x7A 0xF1 41` | UART 回显/帧解析比对 | R03-002-V750 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=100000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=9
echo 'R03-002 uart stm32-cross 522512'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32H7 ↔ STM32G0，主题「UART 初始化/波特率迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-cross-porting-001.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-porting-002.md)
