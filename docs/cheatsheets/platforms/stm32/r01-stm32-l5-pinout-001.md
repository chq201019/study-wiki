---
title: "STM32L5 引脚映射速查表：PA6（STM32L552ZET6）"
description: "STM32L5 引脚映射速查表：PA6；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0432 STM32L552xx/562xx Reference Manual Rev 8"
  - "ST DS12915 STM32L552xx Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeL5 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32L5 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32L5 引脚映射速查表：PA6（STM32L552ZET6）

> **适用型号/版本**：STM32L5（代表型号：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.0 / HAL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L552ZET6（STM32L5）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone）
- 存储/SDK 版本：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA6**：复用/功能为 GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6；电气与使用约束：SPI MISO；复用功能号按系列 AFRL 表选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PC14 / PC15**（OSC32_IN / OSC32_OUT / GPIO（低驱动））：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA1** 支持 GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS；边界条件：模拟/定时器复用；外接 5V 前查数据手册 FT 列；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **串口/总线默认引脚（STM32L5）**：复用/功能为 UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK）；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB9**（GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX）：I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA0** 支持 GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列）；边界条件：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **3V3 / VDDA / VREF+ / GND**：复用/功能为电源与模拟参考；电气与使用约束：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA5**（GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1）：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PH0 / PH1** 支持 OSC_IN / OSC_OUT（HSE 外部晶振）；边界条件：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA2**（GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3）：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA12** 支持 GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR；边界条件：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA6 | GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6 | SPI MISO；复用功能号按系列 AFRL 表选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PC14 / PC15 | OSC32_IN / OSC32_OUT / GPIO（低驱动） | 外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PA1 | GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS | 模拟/定时器复用；外接 5V 前查数据手册 FT 列；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（STM32L5） | UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PB9 | GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX | I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PA0 | GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列） | 模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32L5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PA6；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32L5 的「PA6」往往牵涉时钟、复用与电平三处约束，STM32L552ZET6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：SPI MISO；复用功能号按系列 AFRL 表选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。
- 边界条件：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「PA6」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA6」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- ST DS12915 STM32L552xx Datasheet Rev 5, Pin Definitions
- ST STM32CubeL5 v1.6.0 HAL/LL Drivers Documentation
- STM32L5 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-l5-pinout-002](./r01-stm32-l5-pinout-002.md)

---

**上一篇**：[STM32L5 外设/寄存器速查表：GPIO（STM32L562QEI6）](./r01-stm32-l5-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 引脚映射速查表：PB1（STM32L562QEI6）](./r01-stm32-l5-pinout-002.md)
