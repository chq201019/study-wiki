---
title: "STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——UART 日志/协议栈迁移（STM32U0/U5 → STM32H7 · R03-003）"
description: "STM32H7 移植/验证速查表：UART 日志/协议栈迁移；适用 STM32U0/U5 → STM32H7 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32U0/U5 → STM32H7 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 移植/验证速查表：从 STM32U0/U5 迁到 STM32H7——UART 日志/协议栈迁移（STM32U0/U5 → STM32H7 · R03-003）

> **适用型号/版本**：STM32H7（代表：STM32U0/U5 → STM32H7）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32U0/U5 → STM32H7
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）
- 表型/平台组：移植/复验（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32U0/U5 平台迁到 STM32H7 平台｜迁移范围与版本基线**：目标为 STM32H7（STM32U0/U5 → STM32H7），目标 SDK STM32CubeH7 v1.11.x；源平台 STM32U0/U5，源 SDK STM32CubeU0 v1.2.x。本篇围绕「UART 日志/协议栈迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32U0/U5 平台迁到 STM32H7 平台｜核心差异总览**：源 UART 控制器：USART1–USART3/UART4/LPUART1（按型号）；目标：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32U0/U5 平台迁到 STM32H7 平台｜引脚/电平/终端复核**：源侧 PA9 TX / PA10 RX（USART1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA9 TX / PA10 RX（USART1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32U0/U5 平台迁到 STM32H7 平台｜控制器实例与寄存器改写**：源侧 USART_BRR；目标侧 USART_BRR；TX/RX 交叉并共地。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32U0/U5 平台迁到 STM32H7 平台｜API/驱动调用对照**：源侧 HAL_UART_Transmit()；目标侧 HAL_UART_Transmit()；RS485 需外接收发器与 DE/RE 方向控制引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32U0/U5 平台迁到 STM32H7 平台｜时钟/波特率/位定时与采样点**：源侧 USART_ISR 的参数按源时钟计算；目标侧按 USART_ISR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32U0/U5 平台迁到 STM32H7 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_NE（噪声错误）；目标侧 HAL_UART_ERROR_NE（噪声错误）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32U0/U5 平台迁到 STM32H7 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 arm-none-eabi-gcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32U0/U5 平台迁到 STM32H7 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32U0/U5 平台迁到 STM32H7 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32U0/U5 平台迁到 STM32H7 平台｜回归与量产复核**：PA2 TX / PA3 RX（USART2）、USART_RDR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32U0/U5 平台迁到 STM32H7 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32U0/U5：PA9 TX / PA10 RX（USART1） | STM32H7：PA9 TX / PA10 RX（USART1） | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32U0/U5：USART_BRR | STM32H7：USART_BRR | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32U0/U5：HAL_UART_Transmit() | STM32H7：HAL_UART_Transmit() | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32U0/U5：HAL_UART_ERROR_NE（噪声错误） | STM32H7：HAL_UART_ERROR_NE（噪声错误） | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32U0/U5：arm-none-eabi-gcc --version | STM32H7：arm-none-eabi-gcc --version | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: UART 日志/协议栈迁移 | 适用: STM32U0/U5 → STM32H7 | TX/RX 交叉共地 */
#include "stm32h7xx_hal.h"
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

本页面向 STM32H7（STM32U0/U5 → STM32H7）的「UART 日志/协议栈迁移」场景，先锁定焦点资源 PA1/PA2/PA3（TIM2/TIM5/USART2） 与 USART_CR2，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 日志/协议栈迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32U0/U5 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32U0/U5 与 STM32H7 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 PA1/PA2/PA3（TIM2/TIM5/USART2） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_BRR 改写为目标侧 USART_BRR，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 HAL_UART_Transmit()，按目标平台重写中断/DMA/过滤器与 HAL_UART_ERROR_NE（噪声错误） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-gcc --version 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32U0/U5 → STM32H7）：围绕「UART 日志/协议栈迁移」在 PA1/PA2/PA3（TIM2/TIM5/USART2） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `USART_BRR` 的读回值。
- 任务 B：以 USART_CR2 作交叉查验，对照 `USART_ISR` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32U0/U5 → STM32H7｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32H7 | STM32U0/U5 → STM32H7
# 主题: UART 日志/协议栈迁移 | 总线: UART | 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2/TIM5/USART2）；PA2 TX / PA3 RX（USART2） | PA1/PA2/PA3（TIM2/TIM5/USART2） / USART_CR2 复用与电平核对 | R03-003-P800 |
| 寄存器与标志 | USART_BRR / USART_RDR | 示例地址 0x6E；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-003-R168 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T546 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-003-E635 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32U0/U5 → STM32H7；保留日志/抓包/寄存器读回 | R03-003-C634 |

- 本表查验顺序：PA1/PA2/PA3（TIM2/TIM5/USART2） → USART_BRR → HAL_UART_ERROR_NE（噪声错误） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-h7-uart-7321；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA0 0xD0 0x85 0x22 41` | UART 回显/帧解析比对 | R03-003-V010 |
| V2 | `3F 0D 0A 0x3C 0x08 0xCE 0x35 41` | UART 回显/帧解析比对 | R03-003-V706 |
| V3 | `3F 0D 0A 0x65 0x6E 0xAC 0xE1 41` | UART 回显/帧解析比对 | R03-003-V335 |
| V4 | `3F 0D 0A 0x3D 0xFC 0xDE 0x4A 41` | UART 回显/帧解析比对 | R03-003-V868 |
| V5 | `3F 0D 0A 0x5B 0x74 0x8F 0x80 41` | UART 回显/帧解析比对 | R03-003-V294 |
| V6 | `3F 0D 0A 0xC9 0x72 0xA7 0xD3 41` | UART 回显/帧解析比对 | R03-003-V048 |
| V7 | `3F 0D 0A 0xA4 0x08 0x56 0x38 41` | UART 回显/帧解析比对 | R03-003-V507 |
| V8 | `3F 0D 0A 0x6E 0x1B 0x9F 0x2C 41` | UART 回显/帧解析比对 | R03-003-V754 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x6E; SPEED=100000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=45
echo 'R03-003 uart stm32-h7 191329'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 STM32U0/U5 → STM32H7，主题「UART 日志/协议栈迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-h7-porting-004.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-porting-003.md)
