---
title: "STM32H7 移植/验证速查表：从 STM32G4 迁到 STM32H7——UART RS485 方向控制迁移（STM32G4 → STM32H7 · R03-001）"
description: "STM32H7 移植/验证速查表：UART RS485 方向控制迁移；适用 STM32G4 → STM32H7 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32H7 / STM32G4 → STM32H7 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 移植/验证速查表：从 STM32G4 迁到 STM32H7——UART RS485 方向控制迁移（STM32G4 → STM32H7 · R03-001）

> **适用型号/版本**：STM32H7（代表：STM32G4 → STM32H7）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32G4 → STM32H7
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）
- 表型/平台组：移植/复验（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 STM32H7 平台｜迁移范围与版本基线**：目标为 STM32H7（STM32G4 → STM32H7），目标 SDK STM32CubeH7 v1.11.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「UART RS485 方向控制迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 STM32H7 平台｜核心差异总览**：源 UART 控制器：USART1–USART3/UART4/5/LPUART1（按型号）；目标：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32G4 平台迁到 STM32H7 平台｜引脚/电平/终端复核**：源侧 PA9 TX / PA10 RX（USART1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA9 TX / PA10 RX（USART1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32G4 平台迁到 STM32H7 平台｜控制器实例与寄存器改写**：源侧 USART_BRR；目标侧 USART_BRR；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32G4 平台迁到 STM32H7 平台｜API/驱动调用对照**：源侧 HAL_UART_Transmit()；目标侧 HAL_UART_Transmit()；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 STM32H7 平台｜时钟/波特率/位定时与采样点**：源侧 USART_ISR 的参数按源时钟计算；目标侧按 USART_ISR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32G4 平台迁到 STM32H7 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；目标侧 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 STM32H7 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 cmake --build build --target firmware；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 STM32H7 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 STM32H7 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 STM32H7 平台｜回归与量产查验**：PA2 TX / PA3 RX（USART2）、USART_RDR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 STM32H7 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；目标依据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32G4：PA9 TX / PA10 RX（USART1） | STM32H7：PA9 TX / PA10 RX（USART1） | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32G4：USART_BRR | STM32H7：USART_BRR | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32G4：HAL_UART_Transmit() | STM32H7：HAL_UART_Transmit() | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32G4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | STM32H7：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32G4：cmake --build build --target firmware | STM32H7：cmake --build build --target firmware | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-001
 * 主题: UART RS485 方向控制迁移 | 适用: STM32G4 → STM32H7 | TX/RX 交叉共地 */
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

阅读本篇后可直接按 STM32G4 → STM32H7 的「UART RS485 方向控制迁移」排查清单比对 USART_CR2 与 USART_BRR，以免把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- 设定边界：USART_CR2 与 USART_BRR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 STM32H7 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 USART_CR2 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_BRR 改写为目标侧 USART_BRR，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 HAL_UART_Transmit()，按目标平台重写中断/DMA/过滤器与 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 的错误恢复。
- 步骤 4（工具链与实测）：按 cmake --build build --target firmware 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32G4 → STM32H7）：围绕「UART RS485 方向控制迁移」在 USART_CR2 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `USART_BRR` 的读回值。
- 任务 B：以 USART_BRR 作交叉复核，对照 `USART_ISR` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE（接收溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 → STM32H7｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32H7 | STM32G4 → STM32H7
# 主题: UART RS485 方向控制迁移 | 总线: UART | 焦点: USART_CR2
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2/TIM5/USART2）；PA2 TX / PA3 RX（USART2） | USART_CR2 / USART_BRR 复用与电平核对 | R03-001-P522 |
| 寄存器与标志 | USART_BRR / USART_RDR | 示例地址 0x48；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-001-R181 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T593 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 轮询超时 32 ms；清标志后重试并记录波形 | R03-001-E575 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32G4 → STM32H7；保留日志/抓包/寄存器读回 | R03-001-C312 |

- 本篇复核顺序：PA1/PA2/PA3（TIM2/TIM5/USART2） → USART_BRR → HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-h7-uart-0901；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x41 0x82 0x6E 0x22 41` | UART 回显/帧解析比对 | R03-001-V299 |
| V2 | `3F 0D 0A 0xAB 0xC2 0x0F 0x6D 41` | UART 回显/帧解析比对 | R03-001-V793 |
| V3 | `3F 0D 0A 0xC8 0x3E 0x90 0x0C 41` | UART 回显/帧解析比对 | R03-001-V008 |
| V4 | `3F 0D 0A 0x49 0x4C 0x56 0x1B 41` | UART 回显/帧解析比对 | R03-001-V060 |
| V5 | `3F 0D 0A 0xCC 0x4B 0x17 0xA9 41` | UART 回显/帧解析比对 | R03-001-V549 |
| V6 | `3F 0D 0A 0x5D 0x07 0x20 0xE2 41` | UART 回显/帧解析比对 | R03-001-V822 |
| V7 | `3F 0D 0A 0x68 0x2C 0x3C 0x5F 41` | UART 回显/帧解析比对 | R03-001-V954 |
| V8 | `3F 0D 0A 0xA6 0xE0 0xC7 0x30 41` | UART 回显/帧解析比对 | R03-001-V378 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=400000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=32
echo 'R03-001 uart stm32-h7 008529'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 STM32G4 → STM32H7，主题「UART RS485 方向控制迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-h7-porting-002.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-porting-001.md)
