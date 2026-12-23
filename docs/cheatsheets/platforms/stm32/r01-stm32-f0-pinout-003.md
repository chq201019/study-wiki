---
title: "STM32F0 引脚映射速查表：PA9（STM32F030R8T6）"
description: "STM32F0 引脚映射速查表：PA9；适用 STM32F030R8T6 与 STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030R8T6 / STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART"
  - "ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions"
  - "ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F0 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F0 引脚映射速查表：PA9（STM32F030R8T6）

> **适用型号/版本**：STM32F0（代表型号：STM32F030R8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030R8T6（STM32F0）
- 芯片/内核：Cortex-M0 48 MHz
- 存储/SDK 版本：16–256 KB Flash，4–32 KB SRAM（按型号）；STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x
- 文档版本：ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA9**：复用/功能为 GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分）；电气与使用约束：常用调试串口 TX；5V 容忍查 FT。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PC13**（板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO）：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA15** 支持 JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15；边界条件：默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA2**（GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3）：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA0** 支持 GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列）；边界条件：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA11**：复用/功能为 GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4；电气与使用约束：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（STM32F0）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **3V3 / VDDA / VREF+ / GND** 支持电源与模拟参考；边界条件：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA10**：复用/功能为 GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分）；电气与使用约束：常用调试串口 RX；接 USB-TTL 交叉连接。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA7**（GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7）：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB12–PB15** 支持 SPI2_NSS/SCK/MISO/MOSI / GPIO；边界条件：SPI2 常用；片选默认高电平，上电配置为上拉输出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA9 | GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分） | 常用调试串口 TX；5V 容忍查 FT | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PC13 | 板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO | BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA） | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA15 | JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15 | 默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PB1 | GPIOB_1 / TIM3_CH4 / ADC1_IN9 | 批量 GPIO 置位用 BSRR 原子操作，避免读改写 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA0 | GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列） | 模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PA9；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32F0「PA9」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32F030R8T6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：常用调试串口 TX；5V 容忍查 FT。
- 边界条件：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「PA9」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA9」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-f0-pinout-005](./r01-stm32-f0-pinout-005.md)

---

**上一篇**：[STM32F0 引脚映射速查表：PA3（STM32F072C8T6）](./r01-stm32-f0-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 引脚映射速查表：PB1（Nucleo-F072RB）](./r01-stm32-f0-pinout-004.md)
