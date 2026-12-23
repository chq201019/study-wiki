---
title: "STM32F1 引脚映射速查表：PC13（STM32F103ZET6）"
description: "STM32F1 引脚映射速查表：PC13；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容"
sources:
  - "ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO"
  - "ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions"
  - "ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation"
  - "STM32F1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F1 引脚映射速查表：PC13（STM32F103ZET6）

> **适用型号/版本**：STM32F1（代表型号：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103ZET6（STM32F1）
- 芯片/内核：Cortex-M3 72 MHz
- 存储/SDK 版本：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PC13**：复用/功能为板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；电气与使用约束：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA14**（SWCLK / JTCK / GPIOA_14）：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/PSRAM/存储占用（STM32F1）** 支持 64–512 KB Flash，20–64 KB SRAM（按型号）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA5**：复用/功能为 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；电气与使用约束：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA3**（GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4）：默认串口 RX；5V 容忍需确认 FT；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（STM32F1）** 支持 UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA11**：复用/功能为 GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4；电气与使用约束：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电气与驱动能力（STM32F1）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **低功耗/唤醒（STM32F1）** 支持 2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（STM32F1）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA0**（GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列））：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA8** 支持 GPIOA_8 / TIM1_CH1 / MCO / USART1_CK；边界条件：PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列）；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PC13 | 板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO | BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PA14 | SWCLK / JTCK / GPIOA_14 | SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（STM32F1） | 64–512 KB Flash，20–64 KB SRAM（按型号） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PA5 | GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1 | SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PA3 | GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4 | 默认串口 RX；5V 容忍需确认 FT；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（STM32F1） | UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32F1 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PC13；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本页聚焦 STM32F1 的「PC13」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32F103ZET6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。
- 边界条件：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「PC13」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PC13」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions
- ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation
- STM32F1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-f1-pinout-003](./r01-stm32-f1-pinout-003.md)

---

**上一篇**：[STM32F1 引脚映射速查表：电气与驱动能力（STM32F1）（STM32F103RCT6](./r01-stm32-f1-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 引脚映射速查表：ADC/模拟输入（STM32F1）（Nucleo-F103RB](./r01-stm32-f1-pinout-008.md)
