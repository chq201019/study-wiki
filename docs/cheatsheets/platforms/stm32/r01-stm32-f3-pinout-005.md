---
title: "STM32F3 引脚映射速查表：PC13（STM32F303CCT6）"
description: "STM32F3 引脚映射速查表：PC13；适用 STM32F303CCT6 与 STM32CubeF3 v1.11.5 / HAL v1.11.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303CCT6 / STM32CubeF3 v1.11.5 / HAL v1.11.x"
sources:
  - "ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10"
  - "ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F3 引脚映射速查表：PC13（STM32F303CCT6）

> **适用型号/版本**：STM32F3（代表型号：STM32F303CCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.5 / HAL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F303CCT6（STM32F3）
- 芯片/内核：Cortex-M4F 72 MHz
- 存储/SDK 版本：32–512 KB Flash，8–80 KB SRAM；STM32CubeF3 v1.11.5 / HAL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PC13**：复用/功能为板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；电气与使用约束：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB12–PB15**（SPI2_NSS/SCK/MISO/MOSI / GPIO）：SPI2 常用；片选默认高电平，上电配置为上拉输出；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ADC/模拟输入（STM32F3）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA2**：复用/功能为 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；电气与使用约束：默认串口 TX 常用；连接 USB-TTL 交叉到 RX。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA1**（GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS）：模拟/定时器复用；外接 5V 前查数据手册 FT 列；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA9** 支持 GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分）；边界条件：常用调试串口 TX；5V 容忍查 FT；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（STM32F3）**：复用/功能为 32–512 KB Flash，8–80 KB SRAM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA12**（GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR）：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA6** 支持 GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6；边界条件：SPI MISO；复用功能号按系列 AFRL 表选择；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **BOOT0 / NRST**：复用/功能为启动选择 / 复位（低有效）；电气与使用约束：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PB6**（GPIOB_6 / I2C1_SCL / USART1_TX（重映射））：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电源与去耦（STM32F3）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：2.0–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PC13 | 板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO | BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA） | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PB12–PB15 | SPI2_NSS/SCK/MISO/MOSI / GPIO | SPI2 常用；片选默认高电平，上电配置为上拉输出 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（STM32F3） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PA1 | GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS | 模拟/定时器复用；外接 5V 前查数据手册 FT 列 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PA9 | GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分） | 常用调试串口 TX；5V 容忍查 FT | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32F3 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

本页聚焦 STM32F3 的「PC13」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32F303CCT6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）。
- 边界条件：SPI2 常用；片选默认高电平，上电配置为上拉输出。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「PC13」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PC13」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation
- STM32F3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-f3-pinout-003](./r01-stm32-f3-pinout-003.md)

---

**上一篇**：[STM32F3 引脚映射速查表：PB7（Nucleo-F303RE）](./r01-stm32-f3-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 引脚映射速查表：低功耗/唤醒（STM32F3）（STM32F302R8T6](./r01-stm32-f3-pinout-006.md)
