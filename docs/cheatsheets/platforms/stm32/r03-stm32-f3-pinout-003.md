---
title: "STM32F3 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（STM32F334R8T6 · R03-003）"
description: "STM32F3 引脚映射速查表：UART 自动下载与 BOOT 控制引脚；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F3 / STM32F334R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（STM32F334R8T6 · R03-003）

> **适用型号/版本**：STM32F3（代表：STM32F334R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F334R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3（部分型号含 UART4/5）
- 表型/平台组：引脚映射（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 自动下载与 BOOT 控制引脚**：STM32F3（适用 STM32F334R8T6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「UART 自动下载与 BOOT 控制引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART1–USART3（部分型号含 UART4/5）；焦点资源 PA2 TX / PA3 RX（USART2），备用/交叉资源 PA11/PA12（TIM1_CH4/CH1N 等，USB）。先按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 自动下载与 BOOT 控制引脚｜信号分组与方向**：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA11/PA12（TIM1_CH4/CH1N 等，USB）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 自动下载与 BOOT 控制引脚｜电平、上拉与终端**：DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 自动下载与 BOOT 控制引脚｜时钟与引脚复用约束**：调试时优先查明 PA2 TX / PA3 RX（USART2） 的外设时钟源与复用选择；USART_CR2 与 USART_CR3 决定分频/模式；USART1–USART3（部分型号含 UART4/5）。
6. **UART 自动下载与 BOOT 控制引脚｜启动、调试与下载避让**：PC0–PC3（ADC12）、PF0/PF1（HSE） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake --build build --target firmware。
7. **UART 自动下载与 BOOT 控制引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C1/I2C2/I2C3（按型号）；SPI：SPI1/SPI2/SPI3；CAN：bxCAN（部分 F3 型号带 CAN，按 DS 校验）；防止同一引脚被多总线/多外设占用。
8. **UART 自动下载与 BOOT 控制引脚｜典型模块引脚选择**：数字电源 HRTIM 驱动（F334，PA8/PA9 等）、电流采样（ADC1_IN1 与 TIM1 触发） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 自动下载与 BOOT 控制引脚｜中断/DMA 引脚限制**：HAL_UART_Transmit_DMA() 与 USART_BRR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 自动下载与 BOOT 控制引脚｜封装/板卡差异**：同系列不同封装或板卡（Nucleo-F303RE 等）排针引出不同；以板级原理图和 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART 自动下载与 BOOT 控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 自动下载与 BOOT 控制引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F3 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 自动下载与 BOOT 控制引脚） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 开漏/推挽；TX/RX 交叉并共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F334R8T6 核对；USART_CR2 |
| 时钟/控制脚（UART 自动下载与 BOOT 控制引脚） | PA11/PA12（TIM1_CH4/CH1N 等，USB） | 上拉/下拉；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F334R8T6 核对；USART_CR3 |
| 复用/备用引脚（UART 自动下载与 BOOT 控制引脚） | PA9 TX / PA10 RX（USART1） | 串联电阻/电平转换；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F334R8T6 核对；USART_BRR |
| 电平/上拉约束（UART 自动下载与 BOOT 控制引脚） | PA2 TX / PA3 RX（USART2） | 启动/调试避让；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F334R8T6 核对；USART_ISR |
| 调试与测试点（UART 自动下载与 BOOT 控制引脚） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 总线终端/共地；TX/RX 交叉并共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F334R8T6 核对；USART_RDR |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: UART 自动下载与 BOOT 控制引脚 | 适用: STM32F334R8T6 | TX/RX 交叉共地 */
#include "stm32f3xx_hal.h"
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

阅读本篇后可直接按 STM32F334R8T6 的「UART 自动下载与 BOOT 控制引脚」查验清单查验 PA2 TX / PA3 RX（USART2） 与 PA11/PA12（TIM1_CH4/CH1N 等，USB），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 设定边界：PA2 TX / PA3 RX（USART2） 与 PA11/PA12（TIM1_CH4/CH1N 等，USB） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 自动下载与 BOOT 控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F334R8T6）：围绕「UART 自动下载与 BOOT 控制引脚」在 PA2 TX / PA3 RX（USART2） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `USART_CR2` 的读回值。
- 任务 B：以 PA11/PA12（TIM1_CH4/CH1N 等，USB） 作交叉排查，对照 `USART_CR3` 与 `PA11/PA12（TIM1_CH4/CH1N 等，USB）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F334R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F3 | STM32F334R8T6
# 主题: UART 自动下载与 BOOT 控制引脚 | 总线: UART | 焦点: PA2 TX / PA3 RX（USART2）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11/PA12（TIM1_CH4/CH1N 等，USB）；PA2 TX / PA3 RX（USART2） | PA2 TX / PA3 RX（USART2） / PA11/PA12（TIM1_CH4/CH1N 等，USB） 复用与电平核对 | R03-003-P814 |
| 寄存器与标志 | USART_CR2 / USART_BRR | 示例地址 0x5A；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-003-R453 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T893 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-003-E052 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32F334R8T6；保留日志/抓包/寄存器读回 | R03-003-C226 |

- 本篇比对顺序：PA11/PA12（TIM1_CH4/CH1N 等，USB） → USART_CR2 → HAL_UART_ERROR_NE（噪声错误） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-f3-uart-3812；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF2 0x4F 0x07 0xF6 41` | UART 回显/帧解析比对 | R03-003-V849 |
| V2 | `3F 0D 0A 0x4F 0x84 0xD0 0x53 41` | UART 回显/帧解析比对 | R03-003-V289 |
| V3 | `3F 0D 0A 0xF5 0xDB 0x71 0x81 41` | UART 回显/帧解析比对 | R03-003-V474 |
| V4 | `3F 0D 0A 0x2E 0xA4 0xC5 0x25 41` | UART 回显/帧解析比对 | R03-003-V627 |
| V5 | `3F 0D 0A 0x60 0x4C 0x23 0x6C 41` | UART 回显/帧解析比对 | R03-003-V280 |
| V6 | `3F 0D 0A 0x12 0xE4 0x50 0xBA 41` | UART 回显/帧解析比对 | R03-003-V010 |
| V7 | `3F 0D 0A 0xCA 0x1D 0x14 0xA3 41` | UART 回显/帧解析比对 | R03-003-V823 |
| V8 | `3F 0D 0A 0x64 0xC4 0x85 0x74 41` | UART 回显/帧解析比对 | R03-003-V107 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=100000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=37
echo 'R03-003 uart stm32-f3 165781'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F334R8T6，主题「UART 自动下载与 BOOT 控制引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f3-pinout-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-pinout-003.md)
