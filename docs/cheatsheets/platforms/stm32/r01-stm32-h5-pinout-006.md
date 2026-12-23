---
title: "STM32H5 引脚映射速查表：PA14（STM32H563ZIT6）"
description: "STM32H5 引脚映射速查表：PA14；适用 STM32H563ZIT6 与 STM32CubeH5 v1.3.0 / HAL v1.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H563ZIT6 / STM32CubeH5 v1.3.0 / HAL v1.3.x"
sources:
  - "ST RM0481 STM32H563/573 Reference Manual Rev 1"
  - "ST DS14258 STM32H503xx Datasheet Rev 2, Pin Definitions"
  - "ST STM32CubeH5 v1.3.0 HAL/LL Drivers Documentation"
  - "STM32H5 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32H5 引脚映射速查表：PA14（STM32H563ZIT6）

> **适用型号/版本**：STM32H5（代表型号：STM32H563ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.3.0 / HAL v1.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H563ZIT6（STM32H5）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone）
- 存储/SDK 版本：128 KB–2 MB Flash，32–640 KB SRAM；STM32CubeH5 v1.3.0 / HAL v1.3.x
- 文档版本：ST RM0481 STM32H563/573 Reference Manual Rev 1
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA14**：复用/功能为 SWCLK / JTCK / GPIOA_14；电气与使用约束：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB9**（GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX）：I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA4** 支持 GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4；边界条件：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA5**：复用/功能为 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；电气与使用约束：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB8**（GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX）：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PC13** 支持板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；边界条件：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（STM32H5）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 STM32H503CBU6；1.71–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0481 STM32H563/573 Reference Manual Rev 1 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PB12–PB15**（SPI2_NSS/SCK/MISO/MOSI / GPIO）：SPI2 常用；片选默认高电平，上电配置为上拉输出；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA1** 支持 GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS；边界条件：模拟/定时器复用；外接 5V 前查数据手册 FT 列；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（STM32H5）**：复用/功能为 BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK；电气与使用约束：记录 STM32H5 下载/调试引脚、电平与工具链（STM32CubeH5 v1.3.0 / HAL v1.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA7**（GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7）：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PH0 / PH1** 支持 OSC_IN / OSC_OUT（HSE 外部晶振）；边界条件：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA14 | SWCLK / JTCK / GPIOA_14 | SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PB9 | GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX | I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PA4 | GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4 | SPI 片选或 DAC；DAC 缓冲输出带载能力有限；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PA5 | GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1 | SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PB8 | GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX | I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PC13 | 板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO | BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32H5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PA14；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32H5 的「PA14」核对：先确认供电/共地与 STM32H563ZIT6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。
- 边界条件：I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「PA14」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA14」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0481 STM32H563/573 Reference Manual Rev 1
- ST DS14258 STM32H503xx Datasheet Rev 2, Pin Definitions
- ST STM32CubeH5 v1.3.0 HAL/LL Drivers Documentation
- STM32H5 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-h5-pinout-001](./r01-stm32-h5-pinout-001.md)

---

**上一篇**：[STM32H5 引脚映射速查表：PA13（STM32H503CBU6）](./r01-stm32-h5-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 引脚映射速查表：PA7（STM32H573IIK3）](./r01-stm32-h5-pinout-007.md)
