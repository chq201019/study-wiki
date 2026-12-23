---
title: "STM32F0 引脚映射速查表：PC14 / PC15（STM32F030R8T6）"
description: "STM32F0 引脚映射速查表：PC14 / PC15；适用 STM32F030R8T6 与 STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STM32F0 引脚映射速查表：PC14 / PC15（STM32F030R8T6）

> **适用型号/版本**：STM32F0（代表型号：STM32F030R8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030R8T6（STM32F0）
- 芯片/内核：Cortex-M0 48 MHz
- 存储/SDK 版本：16–256 KB Flash，4–32 KB SRAM（按型号）；STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x
- 文档版本：ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PC14 / PC15**：复用/功能为 OSC32_IN / OSC32_OUT / GPIO（低驱动）；电气与使用约束：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB0**（GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分））：PWM/ADC 复用；不同系列 AF 编号不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA10** 支持 GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分）；边界条件：常用调试串口 RX；接 USB-TTL 交叉连接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA6**：复用/功能为 GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6；电气与使用约束：SPI MISO；复用功能号按系列 AFRL 表选择。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA4**（GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4）：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **低功耗/唤醒（STM32F0）** 支持 2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT）；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA9**：复用/功能为 GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分）；电气与使用约束：常用调试串口 TX；5V 容忍查 FT。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA13**（SWDIO / JTMS / GPIOA_13）：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA0** 支持 GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列）；边界条件：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA14**：复用/功能为 SWCLK / JTCK / GPIOA_14；电气与使用约束：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA12**（GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR）：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA2** 支持 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；边界条件：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PC14 / PC15 | OSC32_IN / OSC32_OUT / GPIO（低驱动） | 外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PB0 | GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分） | PWM/ADC 复用；不同系列 AF 编号不同 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA10 | GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分） | 常用调试串口 RX；接 USB-TTL 交叉连接 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA6 | GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6 | SPI MISO；复用功能号按系列 AFRL 表选择 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| PA4 | GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4 | SPI 片选或 DAC；DAC 缓冲输出带载能力有限 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（STM32F0） | 2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT） | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STM32F0 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PC14 / PC15；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32F030R8T6 上落实「PC14 / PC15」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号。
- 边界条件：PWM/ADC 复用；不同系列 AF 编号不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「PC14 / PC15」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PC14 / PC15」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-f0-pinout-006](./r01-stm32-f0-pinout-006.md)

---

**上一篇**：[STM32F0 引脚映射速查表：PA1（STM32F072C8T6）](./r01-stm32-f0-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 移植/验证速查表：从 STM32F0 迁到 STM32G0：GPIO 与引脚映射](./r01-stm32-f0-porting-001.md)
