---
title: "STM32L0 引脚映射速查表：PB6（STM32L031G6U6）"
description: "STM32L0 引脚映射速查表：PB6；适用 STM32L031G6U6 与 STM32CubeL0 v1.13.0 / HAL v1.13.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L031G6U6 / STM32CubeL0 v1.13.0 / HAL v1.13.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6"
  - "ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions"
  - "ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation"
  - "STM32L0 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32L0 引脚映射速查表：PB6（STM32L031G6U6）

> **适用型号/版本**：STM32L0（代表型号：STM32L031G6U6）｜ **SDK/工具链**：STM32CubeL0 v1.13.0 / HAL v1.13.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L031G6U6（STM32L0）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储/SDK 版本：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.13.0 / HAL v1.13.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB6**：复用/功能为 GPIOB_6 / I2C1_SCL / USART1_TX（重映射）；电气与使用约束：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA2**（GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3）：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PB7** 支持 GPIOB_7 / I2C1_SDA / USART1_RX（重映射）；边界条件：I2C SDA 常用；上拉电阻按总线电容与速率选择；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA0**：复用/功能为 GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列）；电气与使用约束：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB12–PB15**（SPI2_NSS/SCK/MISO/MOSI / GPIO）：SPI2 常用；片选默认高电平，上电配置为上拉输出；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA11** 支持 GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4；边界条件：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **串口/总线默认引脚（STM32L0）**：复用/功能为 UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK）；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（STM32L0）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB1** 支持 GPIOB_1 / TIM3_CH4 / ADC1_IN9；边界条件：批量 GPIO 置位用 BSRR 原子操作，避免读改写；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PB0**：复用/功能为 GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分）；电气与使用约束：PWM/ADC 复用；不同系列 AF 编号不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚分配与 strapping 检查（STM32L0）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 STM32L031G6U6；1.65–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **BOOT0 / NRST** 支持启动选择 / 复位（低有效）；边界条件：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB6 | GPIOB_6 / I2C1_SCL / USART1_TX（重映射） | I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| PB7 | GPIOB_7 / I2C1_SDA / USART1_RX（重映射） | I2C SDA 常用；上拉电阻按总线电容与速率选择 | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| PA0 | GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列） | 模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| PB12–PB15 | SPI2_NSS/SCK/MISO/MOSI / GPIO | SPI2 常用；片选默认高电平，上电配置为上拉输出 | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| PA11 | GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4 | USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突 | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32L0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PB6；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32L0「PB6」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32L031G6U6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V。
- 边界条件：默认串口 TX 常用；连接 USB-TTL 交叉到 RX。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「PB6」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB6」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions
- ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation
- STM32L0 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-l0-pinout-004](./r01-stm32-l0-pinout-004.md)

---

**上一篇**：[STM32L0 引脚映射速查表：BOOT0 / NRST（Nucleo-L031K6](./r01-stm32-l0-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 引脚映射速查表：低功耗/唤醒（STM32L0）（STM32L053R8T6](./r01-stm32-l0-pinout-006.md)
