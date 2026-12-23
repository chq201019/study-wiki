---
title: "STM32F7 引脚映射速查表：PA5（STM32F767ZIT6）"
description: "STM32F7 引脚映射速查表：PA5；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.2 / HAL v1.17.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.2 / HAL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5"
  - "ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation"
  - "STM32F7 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F7 引脚映射速查表：PA5（STM32F767ZIT6）

> **适用型号/版本**：STM32F7（代表型号：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.2 / HAL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F767ZIT6（STM32F7）
- 芯片/内核：Cortex-M7 216 MHz（含 ART 加速器与 I/D Cache）
- 存储/SDK 版本：512 KB–2 MB Flash，256–512 KB SRAM；STM32CubeF7 v1.17.2 / HAL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA5**：复用/功能为 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；电气与使用约束：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA3**（GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4）：默认串口 RX；5V 容忍需确认 FT；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PH0 / PH1** 支持 OSC_IN / OSC_OUT（HSE 外部晶振）；边界条件：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PC14 / PC15**：复用/功能为 OSC32_IN / OSC32_OUT / GPIO（低驱动）；电气与使用约束：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA6**（GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6）：SPI MISO；复用功能号按系列 AFRL 表选择；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA2** 支持 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；边界条件：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA14**：复用/功能为 SWCLK / JTCK / GPIOA_14；电气与使用约束：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA8**（GPIOA_8 / TIM1_CH1 / MCO / USART1_CK）：PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列）；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA10** 支持 GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分）；边界条件：常用调试串口 RX；接 USB-TTL 交叉连接；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **引脚分配与 strapping 检查（STM32F7）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 STM32F746NGH6；1.7–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PB1**（GPIOB_1 / TIM3_CH4 / ADC1_IN9）：批量 GPIO 置位用 BSRR 原子操作，避免读改写；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB7** 支持 GPIOB_7 / I2C1_SDA / USART1_RX（重映射）；边界条件：I2C SDA 常用；上拉电阻按总线电容与速率选择；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA5 | GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1 | SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| PA3 | GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4 | 默认串口 RX；5V 容忍需确认 FT；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| PH0 / PH1 | OSC_IN / OSC_OUT（HSE 外部晶振） | HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| PC14 / PC15 | OSC32_IN / OSC32_OUT / GPIO（低驱动） | 外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| PA6 | GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6 | SPI MISO；复用功能号按系列 AFRL 表选择；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32F7 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
#include "stm32xx_hal.h"   // 按系列替换为 stm32f4xx_hal.h 等
void board_pin_init(void) {
    __HAL_RCC_GPIOC_CLK_ENABLE();
    GPIO_InitTypeDef io = {0};
    io.Pin  = GPIO_PIN_13;
    io.Mode = GPIO_MODE_OUTPUT_PP;
    io.Pull = GPIO_NOPULL;
    io.Speed = GPIO_SPEED_FREQ_LOW;
    HAL_GPIO_Init(GPIOC, &io);
    HAL_GPIO_WritePin(GPIOC, GPIO_PIN_13, GPIO_PIN_SET);
    // 备注：PA5；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32F7 的「PA5」核对：先确认供电/共地与 STM32F767ZIT6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。
- 边界条件：默认串口 RX；5V 容忍需确认 FT；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「PA5」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA5」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions
- ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation
- STM32F7 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-f7-pinout-001](./r01-stm32-f7-pinout-001.md)

---

**上一篇**：[STM32F7 引脚映射速查表：3V3 / VDDA / VREF+ / GND（STM32F7](./r01-stm32-f7-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 引脚映射速查表：串口/总线默认引脚（STM32F7）（STM32F722RET6](./r01-stm32-f7-pinout-007.md)
