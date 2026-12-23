---
title: "STM32F3 引脚映射速查表：低功耗/唤醒（STM32F3）（STM32F303CCT6）"
description: "STM32F3 引脚映射速查表：低功耗/唤醒（STM32F3）；适用 STM32F303CCT6 与 STM32CubeF3 v1.11.5 / HAL v1.11.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STM32F3 引脚映射速查表：低功耗/唤醒（STM32F3）（STM32F303CCT6）

> **适用型号/版本**：STM32F3（代表型号：STM32F303CCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.5 / HAL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F303CCT6（STM32F3）
- 芯片/内核：Cortex-M4F 72 MHz
- 存储/SDK 版本：32–512 KB Flash，8–80 KB SRAM；STM32CubeF3 v1.11.5 / HAL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（STM32F3）**：复用/功能为 2.0–3.6V；GPIO 多数 5V 容忍（FT）；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB1**（GPIOB_1 / TIM3_CH4 / ADC1_IN9）：批量 GPIO 置位用 BSRR 原子操作，避免读改写；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA6** 支持 GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6；边界条件：SPI MISO；复用功能号按系列 AFRL 表选择；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA3**：复用/功能为 GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4；电气与使用约束：默认串口 RX；5V 容忍需确认 FT。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **串口/总线默认引脚（STM32F3）**（UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK））：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA7** 支持 GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7；边界条件：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（STM32F3）**：复用/功能为 32–512 KB Flash，8–80 KB SRAM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA9**（GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分））：常用调试串口 TX；5V 容忍查 FT；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB12–PB15** 支持 SPI2_NSS/SCK/MISO/MOSI / GPIO；边界条件：SPI2 常用；片选默认高电平，上电配置为上拉输出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA13**：复用/功能为 SWDIO / JTMS / GPIOA_13；电气与使用约束：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA2**（GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3）：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA4** 支持 GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4；边界条件：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（STM32F3） | 2.0–3.6V；GPIO 多数 5V 容忍（FT） | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PB1 | GPIOB_1 / TIM3_CH4 / ADC1_IN9 | 批量 GPIO 置位用 BSRR 原子操作，避免读改写 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PA6 | GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6 | SPI MISO；复用功能号按系列 AFRL 表选择 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PA3 | GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4 | 默认串口 RX；5V 容忍需确认 FT | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（STM32F3） | UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PA7 | GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7 | SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：低功耗/唤醒（STM32F3）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32F3 的「低功耗/唤醒（STM32F3）」往往牵涉时钟、复用与电平三处约束，STM32F303CCT6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：批量 GPIO 置位用 BSRR 原子操作，避免读改写。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（STM32F3）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（STM32F3）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-f3-pinout-002](./r01-stm32-f3-pinout-002.md)

---

**上一篇**：[STM32F3 外设/寄存器速查表：GPIO 复用与电气（STM32F334C8T6](./r01-stm32-f3-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 引脚映射速查表：PA1（STM32F302R8T6）](./r01-stm32-f3-pinout-002.md)
