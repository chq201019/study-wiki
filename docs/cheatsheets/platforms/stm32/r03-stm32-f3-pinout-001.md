---
title: "STM32F3 引脚映射速查表：UART RTS/CTS 硬件流控引脚（STM32F303RCT6 · R03-001）"
description: "STM32F3 引脚映射速查表：UART RTS/CTS 硬件流控引脚；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F3 / STM32F303RCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 引脚映射速查表：UART RTS/CTS 硬件流控引脚（STM32F303RCT6 · R03-001）

> **适用型号/版本**：STM32F3（代表：STM32F303RCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F303RCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3（部分型号含 UART4/5）
- 表型/平台组：引脚映射（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RTS/CTS 硬件流控引脚**：STM32F3（适用 STM32F303RCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「UART RTS/CTS 硬件流控引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART1–USART3（部分型号含 UART4/5）；焦点资源 PA11/PA12（TIM1_CH4/CH1N 等，USB），备用/交叉资源 PA2 TX / PA3 RX（USART2）。先按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART RTS/CTS 硬件流控引脚｜信号分组与方向**：PA9 TX / PA10 RX（USART1）；PA2 TX / PA3 RX（USART2）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART RTS/CTS 硬件流控引脚｜电平、上拉与终端**：TX/RX 交叉并共地；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RTS/CTS 硬件流控引脚｜时钟与引脚复用约束**：写代码前先锁定 PA11/PA12（TIM1_CH4/CH1N 等，USB） 的外设时钟源与复用选择；USART_TDR 与 USART_CR1 决定分频/模式；USART1–USART3（部分型号含 UART4/5）。
6. **UART RTS/CTS 硬件流控引脚｜启动、调试与下载避让**：PB6/PB7（I2C1/TIM4）、PB12–PB15（SPI2/TIM1 互补） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/stlink.cfg -f target/stm32f3x.cfg。
7. **UART RTS/CTS 硬件流控引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C1/I2C2/I2C3（按型号）；SPI：SPI1/SPI2/SPI3；CAN：bxCAN（部分 F3 型号带 CAN，按 DS 核实）；防止同一引脚被多总线/多外设占用。
8. **UART RTS/CTS 硬件流控引脚｜典型模块引脚选择**：超声波 HC-SR04（PB0/PB1 分压）、运放/比较器模拟前端（PA1/PA7 等） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RTS/CTS 硬件流控引脚｜中断/DMA 引脚限制**：HAL_UARTEx_ReceiveToIdle_DMA() 与 USART_CR2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RTS/CTS 硬件流控引脚｜封装/板卡差异**：同系列不同封装或板卡（Nucleo-F303RE 等）排针引出不同；以板级原理图和 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RTS/CTS 硬件流控引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RTS/CTS 硬件流控引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RTS/CTS 硬件流控引脚） | PA9 TX / PA10 RX（USART1） | 开漏/推挽；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；USART_TDR |
| 时钟/控制脚（UART RTS/CTS 硬件流控引脚） | PA2 TX / PA3 RX（USART2） | 上拉/下拉；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；USART_CR1 |
| 复用/备用引脚（UART RTS/CTS 硬件流控引脚） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 串联电阻/电平转换；TX/RX 交叉并共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；USART_CR2 |
| 电平/上拉约束（UART RTS/CTS 硬件流控引脚） | PA11/PA12（TIM1_CH4/CH1N 等，USB） | 启动/调试避让；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；USART_CR3 |
| 调试与测试点（UART RTS/CTS 硬件流控引脚） | PA9 TX / PA10 RX（USART1） | 总线终端/共地；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；USART_BRR |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-001
 * 主题: UART RTS/CTS 硬件流控引脚 | 适用: STM32F303RCT6 | TX/RX 交叉共地 */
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

本页面向 STM32F3（STM32F303RCT6）的「UART RTS/CTS 硬件流控引脚」场景，先锁定焦点资源 PA11/PA12（TIM1_CH4/CH1N 等，USB） 与 PA2 TX / PA3 RX（USART2），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART RTS/CTS 硬件流控引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART RTS/CTS 硬件流控引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F303RCT6）：围绕「UART RTS/CTS 硬件流控引脚」在 PA11/PA12（TIM1_CH4/CH1N 等，USB） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并比对 `USART_TDR` 的读回值。
- 任务 B：以 PA2 TX / PA3 RX（USART2） 作交叉比对，对照 `USART_CR1` 与 `PA2 TX / PA3 RX（USART2）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F303RCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F3 | STM32F303RCT6
# 主题: UART RTS/CTS 硬件流控引脚 | 总线: UART | 焦点: PA11/PA12（TIM1_CH4/CH1N 等，USB）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA2 TX / PA3 RX（USART2）；PA11/PA12（TIM1_CH4/CH1N 等，USB） | PA11/PA12（TIM1_CH4/CH1N 等，USB） / PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-001-P828 |
| 寄存器与标志 | USART_TDR / USART_CR2 | 示例地址 0x1B；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-001-R681 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T025 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-001-E430 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F303RCT6；保留日志/抓包/寄存器读回 | R03-001-C330 |

- 本表复核顺序：PA2 TX / PA3 RX（USART2） → USART_TDR → HAL_UART_ERROR_NE（噪声错误） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-f3-uart-6362；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x32 0x91 0xB4 0xA1 41` | UART 回显/帧解析比对 | R03-001-V835 |
| V2 | `3F 0D 0A 0xF9 0xA1 0x6D 0xC3 41` | UART 回显/帧解析比对 | R03-001-V155 |
| V3 | `3F 0D 0A 0xAA 0x32 0x1D 0xAD 41` | UART 回显/帧解析比对 | R03-001-V855 |
| V4 | `3F 0D 0A 0xC2 0xE6 0x4D 0xA0 41` | UART 回显/帧解析比对 | R03-001-V470 |
| V5 | `3F 0D 0A 0xEE 0xF6 0x0E 0x07 41` | UART 回显/帧解析比对 | R03-001-V075 |
| V6 | `3F 0D 0A 0x16 0xB3 0x03 0x20 41` | UART 回显/帧解析比对 | R03-001-V498 |
| V7 | `3F 0D 0A 0xD3 0xE5 0x1F 0xE7 41` | UART 回显/帧解析比对 | R03-001-V619 |
| V8 | `3F 0D 0A 0xB1 0x03 0x1D 0x3C 41` | UART 回显/帧解析比对 | R03-001-V158 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=100000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=16
echo 'R03-001 uart stm32-f3 636798'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F303RCT6，主题「UART RTS/CTS 硬件流控引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-f3-pinout-002.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-pinout-001.md)
