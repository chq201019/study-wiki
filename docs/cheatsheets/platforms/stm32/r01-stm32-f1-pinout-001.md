---
title: "STM32F1 引脚映射速查表：PA14（STM32F103C8T6 (BluePill)）"
description: "STM32F1 引脚映射速查表：PA14；适用 STM32F103C8T6 (BluePill) 与 STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 (BluePill) / STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容"
sources:
  - "ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO"
  - "ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions"
  - "ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation"
  - "STM32F1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F1 引脚映射速查表：PA14（STM32F103C8T6 (BluePill)）

> **适用型号/版本**：STM32F1（代表型号：STM32F103C8T6 (BluePill)）｜ **SDK/工具链**：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103C8T6 (BluePill)（STM32F1）
- 芯片/内核：Cortex-M3 72 MHz
- 存储/SDK 版本：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA14**：复用/功能为 SWCLK / JTCK / GPIOA_14；电气与使用约束：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB9**（GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX）：I2C 重映射；注意与 CAN 复用冲突；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **3V3 / VDDA / VREF+ / GND** 支持电源与模拟参考；边界条件：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM/定时器资源（STM32F1）**：复用/功能为 Cortex-M3 72 MHz 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA6**（GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6）：SPI MISO；复用功能号按系列 AFRL 表选择；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PB6** 支持 GPIOB_6 / I2C1_SCL / USART1_TX（重映射）；边界条件：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PH0 / PH1**：复用/功能为 OSC_IN / OSC_OUT（HSE 外部晶振）；电气与使用约束：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PB0**（GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分））：PWM/ADC 复用；不同系列 AF 编号不同；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA13** 支持 SWDIO / JTMS / GPIOA_13；边界条件：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA9**：复用/功能为 GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分）；电气与使用约束：常用调试串口 TX；5V 容忍查 FT；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA11**（GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4）：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA12** 支持 GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR；边界条件：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA14 | SWCLK / JTCK / GPIOA_14 | SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PB9 | GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX | I2C 重映射；注意与 CAN 复用冲突；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| 3V3 / VDDA / VREF+ / GND | 电源与模拟参考 | VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（STM32F1） | Cortex-M3 72 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PA6 | GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6 | SPI MISO；复用功能号按系列 AFRL 表选择；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PB6 | GPIOB_6 / I2C1_SCL / USART1_TX（重映射） | I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PA14；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

排查 STM32F1 的「PA14」问题时，先对照本表确认 STM32F103C8T6 (BluePill) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。
- 边界条件：I2C 重映射；注意与 CAN 复用冲突；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「PA14」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA14」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-f1-pinout-010](./r01-stm32-f1-pinout-010.md)

---

**上一篇**：[STM32F1 外设/寄存器速查表：I2C（STM32F103RCT6）](./r01-stm32-f1-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 引脚映射速查表：PA14（STM32F103RCT6）](./r01-stm32-f1-pinout-002.md)
