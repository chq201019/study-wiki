---
title: "STM32L5 引脚映射速查表：电源与去耦（STM32L5）（STM32L552ZET6）"
description: "STM32L5 引脚映射速查表：电源与去耦（STM32L5）；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STM32L5 引脚映射速查表：电源与去耦（STM32L5）（STM32L552ZET6）

> **适用型号/版本**：STM32L5（代表型号：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.0 / HAL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L552ZET6（STM32L5）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone）
- 存储/SDK 版本：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源与去耦（STM32L5）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：1.71–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB6**（GPIOB_6 / I2C1_SCL / USART1_TX（重映射））：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA8** 支持 GPIOA_8 / TIM1_CH1 / MCO / USART1_CK；边界条件：PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列）；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB9**：复用/功能为 GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX；电气与使用约束：I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB7**（GPIOB_7 / I2C1_SDA / USART1_RX（重映射））：I2C SDA 常用；上拉电阻按总线电容与速率选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA6** 支持 GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6；边界条件：SPI MISO；复用功能号按系列 AFRL 表选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（STM32L5）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 STM32L552ZET6；1.71–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0432 STM32L552xx/562xx Reference Manual Rev 8 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA3**（GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4）：默认串口 RX；5V 容忍需确认 FT；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA2** 支持 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；边界条件：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **串口/总线默认引脚（STM32L5）**：复用/功能为 UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK）；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **3V3 / VDDA / VREF+ / GND**（电源与模拟参考）：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA15** 支持 JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15；边界条件：默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源与去耦（STM32L5） | VDD/GND/VDDA/IO 电压域与去耦 | 1.71–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PB6 | GPIOB_6 / I2C1_SCL / USART1_TX（重映射） | I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PA8 | GPIOA_8 / TIM1_CH1 / MCO / USART1_CK | PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列）；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PB9 | GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX | I2C 重映射；注意与 CAN 复用冲突；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PB7 | GPIOB_7 / I2C1_SDA / USART1_RX（重映射） | I2C SDA 常用；上拉电阻按总线电容与速率选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |
| PA6 | GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6 | SPI MISO；复用功能号按系列 AFRL 表选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32L5 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：电源与去耦（STM32L5）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本页聚焦 STM32L5 的「电源与去耦（STM32L5）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32L552ZET6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：1.71–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「电源与去耦（STM32L5）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源与去耦（STM32L5）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-l5-pinout-004](./r01-stm32-l5-pinout-004.md)

---

**上一篇**：[STM32L5 引脚映射速查表：下载与调试接口（STM32L5）（STM32L552CCT6](./r01-stm32-l5-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 引脚映射速查表：PA3（STM32L562QEI6）](./r01-stm32-l5-pinout-006.md)
