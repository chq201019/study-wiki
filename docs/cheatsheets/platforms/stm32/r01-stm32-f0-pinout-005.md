---
title: "STM32F0 引脚映射速查表：PA14（STM32F030F4P6）"
description: "STM32F0 引脚映射速查表：PA14；适用 STM32F030F4P6 与 STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030F4P6 / STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART"
  - "ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions"
  - "ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F0 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F0 引脚映射速查表：PA14（STM32F030F4P6）

> **适用型号/版本**：STM32F0（代表型号：STM32F030F4P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030F4P6（STM32F0）
- 芯片/内核：Cortex-M0 48 MHz
- 存储/SDK 版本：16–256 KB Flash，4–32 KB SRAM（按型号）；STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x
- 文档版本：ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA14**：复用/功能为 SWCLK / JTCK / GPIOA_14；电气与使用约束：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA8**（GPIOA_8 / TIM1_CH1 / MCO / USART1_CK）：PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（STM32F0）** 支持 BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK；边界条件：记录 STM32F0 下载/调试引脚、电平与工具链（STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA13**：复用/功能为 SWDIO / JTMS / GPIOA_13；电气与使用约束：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA11**（GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4）：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA9** 支持 GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分）；边界条件：常用调试串口 TX；5V 容忍查 FT；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源与去耦（STM32F0）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA6**（GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6）：SPI MISO；复用功能号按系列 AFRL 表选择；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **引脚分配与 strapping 检查（STM32F0）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 STM32F030F4P6；2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT）；按 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA5**：复用/功能为 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；电气与使用约束：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA7**（GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7）：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB8** 支持 GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX；边界条件：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA14 | SWCLK / JTCK / GPIOA_14 | SWD 调试时钟；与 GND 一起接 ST-LINK/调试器 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA8 | GPIOA_8 / TIM1_CH1 / MCO / USART1_CK | PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列） | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（STM32F0） | BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK | 记录 STM32F0 下载/调试引脚、电平与工具链（STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA13 | SWDIO / JTMS / GPIOA_13 | SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA11 | GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4 | USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA9 | GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分） | 常用调试串口 TX；5V 容忍查 FT | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32F0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

本表用于 STM32F0 的「PA14」核对：先确认供电/共地与 STM32F030F4P6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器。
- 边界条件：PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「PA14」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA14」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions
- ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation
- STM32F0 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-f0-pinout-002](./r01-stm32-f0-pinout-002.md)

---

**上一篇**：[STM32F0 引脚映射速查表：PB1（Nucleo-F072RB）](./r01-stm32-f0-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 引脚映射速查表：PA1（STM32F072C8T6）](./r01-stm32-f0-pinout-006.md)
