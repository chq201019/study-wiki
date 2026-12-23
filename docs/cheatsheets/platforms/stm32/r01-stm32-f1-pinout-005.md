---
title: "STM32F1 引脚映射速查表：引脚分配与 strapping 检查（STM32F1）（STM32F103C8T6 (BluePill)）"
description: "STM32F1 引脚映射速查表：引脚分配与 strapping 检查（STM32F1）；适用 STM32F103C8T6 (BluePill) 与 STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STM32F1 引脚映射速查表：引脚分配与 strapping 检查（STM32F1）（STM32F103C8T6 (BluePill)）

> **适用型号/版本**：STM32F1（代表型号：STM32F103C8T6 (BluePill)）｜ **SDK/工具链**：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103C8T6 (BluePill)（STM32F1）
- 芯片/内核：Cortex-M3 72 MHz
- 存储/SDK 版本：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚分配与 strapping 检查（STM32F1）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 STM32F103C8T6 (BluePill)；2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（STM32F1）**（VDD/GND/VDDA/IO 电压域与去耦）：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PC14 / PC15** 支持 OSC32_IN / OSC32_OUT / GPIO（低驱动）；边界条件：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB7**：复用/功能为 GPIOB_7 / I2C1_SDA / USART1_RX（重映射）；电气与使用约束：I2C SDA 常用；上拉电阻按总线电容与速率选择；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Flash/PSRAM/存储占用（STM32F1）**（64–512 KB Flash，20–64 KB SRAM（按型号））：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA12** 支持 GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR；边界条件：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA9**（GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分））：常用调试串口 TX；5V 容忍查 FT；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA2** 支持 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；边界条件：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PC13**：复用/功能为板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；电气与使用约束：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA3**（GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4）：默认串口 RX；5V 容忍需确认 FT；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA5** 支持 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；边界条件：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚分配与 strapping 检查（STM32F1） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 STM32F103C8T6 (BluePill)；2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STM32F1） | VDD/GND/VDDA/IO 电压域与去耦 | 2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PC14 / PC15 | OSC32_IN / OSC32_OUT / GPIO（低驱动） | 外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PB7 | GPIOB_7 / I2C1_SDA / USART1_RX（重映射） | I2C SDA 常用；上拉电阻按总线电容与速率选择；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（STM32F1） | 64–512 KB Flash，20–64 KB SRAM（按型号） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |
| PA12 | GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR | USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；F1 复用重映射用 AFIO_MAPR，需先开 AFIO 时钟 | 按 STM32F1 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：引脚分配与 strapping 检查（STM32F1）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表当作 STM32F1 的「引脚分配与 strapping 检查（STM32F1）」检查单：硬件上先查 STM32F103C8T6 (BluePill) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：适用 STM32F103C8T6 (BluePill)；2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「引脚分配与 strapping 检查（STM32F1）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚分配与 strapping 检查（STM32F1）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-f1-pinout-009](./r01-stm32-f1-pinout-009.md)

---

**上一篇**：[STM32F1 引脚映射速查表：PA15（Nucleo-F103RB）](./r01-stm32-f1-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 引脚映射速查表：电气与驱动能力（STM32F1）（STM32F103RCT6](./r01-stm32-f1-pinout-006.md)
