---
title: "STM32H5 引脚映射速查表：PA13（STM32H503CBU6）"
description: "STM32H5 引脚映射速查表：PA13；适用 STM32H503CBU6 与 STM32CubeH5 v1.3.0 / HAL v1.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H503CBU6 / STM32CubeH5 v1.3.0 / HAL v1.3.x"
sources:
  - "ST RM0481 STM32H563/573 Reference Manual Rev 1"
  - "ST DS14258 STM32H503xx Datasheet Rev 2, Pin Definitions"
  - "ST STM32CubeH5 v1.3.0 HAL/LL Drivers Documentation"
  - "STM32H5 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32H5 引脚映射速查表：PA13（STM32H503CBU6）

> **适用型号/版本**：STM32H5（代表型号：STM32H503CBU6）｜ **SDK/工具链**：STM32CubeH5 v1.3.0 / HAL v1.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H503CBU6（STM32H5）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone）
- 存储/SDK 版本：128 KB–2 MB Flash，32–640 KB SRAM；STM32CubeH5 v1.3.0 / HAL v1.3.x
- 文档版本：ST RM0481 STM32H563/573 Reference Manual Rev 1
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA13**：复用/功能为 SWDIO / JTMS / GPIOA_13；电气与使用约束：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **3V3 / VDDA / VREF+ / GND**（电源与模拟参考）：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PH0 / PH1** 支持 OSC_IN / OSC_OUT（HSE 外部晶振）；边界条件：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB8**：复用/功能为 GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX；电气与使用约束：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA5**（GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1）：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PB9** 支持 GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX；边界条件：I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA9**：复用/功能为 GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分）；电气与使用约束：常用调试串口 TX；5V 容忍查 FT；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA4**（GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4）：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB6** 支持 GPIOB_6 / I2C1_SCL / USART1_TX（重映射）；边界条件：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA0**：复用/功能为 GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列）；电气与使用约束：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA14**（SWCLK / JTCK / GPIOA_14）：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **引脚分配与 strapping 检查（STM32H5）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 STM32H503CBU6；1.71–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0481 STM32H563/573 Reference Manual Rev 1 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA13 | SWDIO / JTMS / GPIOA_13 | SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| 3V3 / VDDA / VREF+ / GND | 电源与模拟参考 | VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PH0 / PH1 | OSC_IN / OSC_OUT（HSE 外部晶振） | HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PB8 | GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX | I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PA5 | GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1 | SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PB9 | GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX | I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PA13；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32H5 的「PA13」往往牵涉时钟、复用与电平三处约束，STM32H503CBU6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。
- 边界条件：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「PA13」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA13」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-h5-pinout-006](./r01-stm32-h5-pinout-006.md)

---

**上一篇**：[STM32H5 引脚映射速查表：PA6（Nucleo-H563ZI）](./r01-stm32-h5-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 引脚映射速查表：PA14（STM32H563ZIT6）](./r01-stm32-h5-pinout-006.md)
