---
title: "STM32L0 引脚映射速查表：引脚分配与 strapping 检查（STM32L0）（STM32L071CZT6）"
description: "STM32L0 引脚映射速查表：引脚分配与 strapping 检查（STM32L0）；适用 STM32L071CZT6 与 STM32CubeL0 v1.13.0 / HAL v1.13.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L071CZT6 / STM32CubeL0 v1.13.0 / HAL v1.13.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6"
  - "ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions"
  - "ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation"
  - "STM32L0 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32L0 引脚映射速查表：引脚分配与 strapping 检查（STM32L0）（STM32L071CZT6）

> **适用型号/版本**：STM32L0（代表型号：STM32L071CZT6）｜ **SDK/工具链**：STM32CubeL0 v1.13.0 / HAL v1.13.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L071CZT6（STM32L0）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储/SDK 版本：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.13.0 / HAL v1.13.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚分配与 strapping 检查（STM32L0）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 STM32L031G6U6；1.65–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB7**（GPIOB_7 / I2C1_SDA / USART1_RX（重映射））：I2C SDA 常用；上拉电阻按总线电容与速率选择；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA10** 支持 GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分）；边界条件：常用调试串口 RX；接 USB-TTL 交叉连接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BOOT0 / NRST**（启动选择 / 复位（低有效））：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（STM32L0）** 支持 UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA7**：复用/功能为 GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7；电气与使用约束：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA14**（SWCLK / JTCK / GPIOA_14）：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA12** 支持 GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR；边界条件：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **低功耗/唤醒（STM32L0）**：复用/功能为 1.65–3.6V；GPIO 多数 5V 容忍（FT）；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA15**（JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15）：默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电气与驱动能力（STM32L0）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚分配与 strapping 检查（STM32L0） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 STM32L031G6U6；1.65–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| PB7 | GPIOB_7 / I2C1_SDA / USART1_RX（重映射） | I2C SDA 常用；上拉电阻按总线电容与速率选择 | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| PA10 | GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分） | 常用调试串口 RX；接 USB-TTL 交叉连接 | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| PB1 | GPIOB_1 / TIM3_CH4 / ADC1_IN9 | 批量 GPIO 置位用 BSRR 原子操作，避免读改写 | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| BOOT0 / NRST | 启动选择 / 复位（低有效） | BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地 | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（STM32L0） | UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STM32L0 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：引脚分配与 strapping 检查（STM32L0）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

用于 STM32L0 项目评审时，可按「引脚分配与 strapping 检查（STM32L0）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32L071CZT6 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：适用 STM32L031G6U6；1.65–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：I2C SDA 常用；上拉电阻按总线电容与速率选择。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「引脚分配与 strapping 检查（STM32L0）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚分配与 strapping 检查（STM32L0）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-l0-pinout-006](./r01-stm32-l0-pinout-006.md)

---

**上一篇**：[STM32L0 引脚映射速查表：PB1（STM32L053R8T6）](./r01-stm32-l0-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 引脚映射速查表：BOOT0 / NRST（Nucleo-L031K6](./r01-stm32-l0-pinout-004.md)
