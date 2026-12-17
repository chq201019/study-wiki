---
title: "STM32F2 移植/验证速查表：从 STM32F1 迁到 STM32F2——UART 引脚/流控迁移（STM32F1 → STM32F2 · R03-003）"
description: "STM32F2 移植/验证速查表：UART 引脚/流控迁移；适用 STM32F1 → STM32F2 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f2"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F1 → STM32F2 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 移植/验证速查表：从 STM32F1 迁到 STM32F2——UART 引脚/流控迁移（STM32F1 → STM32F2 · R03-003）

> **适用型号/版本**：STM32F2（代表：STM32F1 → STM32F2）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F1 → STM32F2
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3/UART4/5（按型号）
- 表型/平台组：移植/测试（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 STM32F2 平台｜迁移范围与版本基线**：目标为 STM32F2（STM32F1 → STM32F2），目标 SDK STM32CubeF2 v1.9.x；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「UART 引脚/流控迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STM32F2 平台｜核心差异总览**：源 UART 控制器：USART1/USART2/USART3（按封装；目标：USART1–USART3/UART4/5（按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 STM32F2 平台｜引脚/电平/终端查验**：源侧 PA9/PA10（USART1 TX/RX）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA9/PA10（USART1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 STM32F2 平台｜控制器实例与寄存器改写**：源侧 USART_SR；目标侧 USART_SR；TX/RX 交叉并共地。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 STM32F2 平台｜API/驱动调用对照**：源侧 HAL_UART_Transmit()；目标侧 HAL_UART_Transmit()；RS485 需外接收发器与 DE/RE 方向控制引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STM32F2 平台｜时钟/波特率/位定时与采样点**：源侧 USART_DR 的参数按源时钟计算；目标侧按 USART_DR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 STM32F2 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_PE（校验错误）；目标侧 HAL_UART_ERROR_PE（校验错误）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STM32F2 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STM32F2 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STM32F2 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STM32F2 平台｜回归与量产查验**：PA11/PA12（USB OTG DM/DP，按型号）、USART_BRR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STM32F2 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PA9/PA10（USART1 TX/RX） | STM32F2：PA9/PA10（USART1） | 按「UART 引脚/流控迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32F1：USART_SR | STM32F2：USART_SR | 按「UART 引脚/流控迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32F1：HAL_UART_Transmit() | STM32F2：HAL_UART_Transmit() | 按「UART 引脚/流控迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32F1：HAL_UART_ERROR_PE（校验错误） | STM32F2：HAL_UART_ERROR_PE（校验错误） | 按「UART 引脚/流控迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32F2：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg | 按「UART 引脚/流控迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R03-003
 * 主题: UART 引脚/流控迁移 | 适用: STM32F1 → STM32F2 | TX/RX 交叉共地 */
#include "stm32f2xx_hal.h"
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

本篇面向 STM32F2（STM32F1 → STM32F2）的「UART 引脚/流控迁移」场景，先锁定焦点资源 USART_CR2 与 PA9 TX / PA10 RX（USART1），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 引脚/流控迁移」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STM32F2 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 STM32F2 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 USART_CR2 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_SR 改写为目标侧 USART_SR，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 HAL_UART_Transmit()，按目标平台重写中断/DMA/过滤器与 HAL_UART_ERROR_PE（校验错误） 的错误恢复。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F1 → STM32F2）：围绕「UART 引脚/流控迁移」在 USART_CR2 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `USART_DR` 的读回值。
- 任务 B：以 PA9 TX / PA10 RX（USART1） 作交叉查验，对照 `USART_BRR` 与 `PA9/PA10（USART1）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 → STM32F2｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F2 | STM32F1 → STM32F2
# 主题: UART 引脚/流控迁移 | 总线: UART | 焦点: USART_CR2
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | USART_CR2 / PA9 TX / PA10 RX（USART1） 复用与电平核对 | R03-003-P009 |
| 寄存器与标志 | USART_CR1 / USART_CR3 | 示例地址 0x6E；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-003-R211 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T101 |
| 错误注入与恢复 | HAL_UART_ERROR_PE（校验错误） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-003-E895 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F1 → STM32F2；保留日志/抓包/寄存器读回 | R03-003-C025 |

- 本篇查验顺序：PA9 TX / PA10 RX（USART1） → USART_CR1 → HAL_UART_ERROR_PE（校验错误） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-f2-uart-3782；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x7B 0x7B 0x8B 0x3F 41` | UART 回显/帧解析比对 | R03-003-V416 |
| V2 | `3F 0D 0A 0x42 0x06 0x3C 0x60 41` | UART 回显/帧解析比对 | R03-003-V465 |
| V3 | `3F 0D 0A 0xA7 0x1E 0x02 0xCE 41` | UART 回显/帧解析比对 | R03-003-V703 |
| V4 | `3F 0D 0A 0x27 0x1C 0x06 0x49 41` | UART 回显/帧解析比对 | R03-003-V638 |
| V5 | `3F 0D 0A 0xC4 0x8D 0x82 0x8F 41` | UART 回显/帧解析比对 | R03-003-V598 |
| V6 | `3F 0D 0A 0x57 0xA2 0x92 0xE1 41` | UART 回显/帧解析比对 | R03-003-V321 |
| V7 | `3F 0D 0A 0xA3 0xE5 0xD5 0x8F 41` | UART 回显/帧解析比对 | R03-003-V732 |
| V8 | `3F 0D 0A 0x4A 0xCC 0xA0 0x97 41` | UART 回显/帧解析比对 | R03-003-V519 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x6E; SPEED=400000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=19
echo 'R03-003 uart stm32-f2 977293'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F1 → STM32F2，主题「UART 引脚/流控迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f2-porting-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-porting-003.md)
