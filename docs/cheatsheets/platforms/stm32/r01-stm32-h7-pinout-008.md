---
title: "STM32H7 引脚映射速查表：PB8（Nucleo-H743ZI2）"
description: "STM32H7 引脚映射速查表：PB8；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "STM32H7 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32H7 引脚映射速查表：PB8（Nucleo-H743ZI2）

> **适用型号/版本**：STM32H7（代表型号：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB8**：复用/功能为 GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX；电气与使用约束：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Flash/PSRAM/存储占用（STM32H7）**（128 KB–2 MB Flash，512 KB–1 MB SRAM（多域））：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **引脚分配与 strapping 检查（STM32H7）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 STM32H743ZIT6；1.62–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA14**：复用/功能为 SWCLK / JTCK / GPIOA_14；电气与使用约束：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BOOT0 / NRST**（启动选择 / 复位（低有效））：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PH0 / PH1** 支持 OSC_IN / OSC_OUT（HSE 外部晶振）；边界条件：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA6**：复用/功能为 GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6；电气与使用约束：SPI MISO；复用功能号按系列 AFRL 表选择；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA4**（GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4）：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB1** 支持 GPIOB_1 / TIM3_CH4 / ADC1_IN9；边界条件：批量 GPIO 置位用 BSRR 原子操作，避免读改写；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **3V3 / VDDA / VREF+ / GND**：复用/功能为电源与模拟参考；电气与使用约束：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA10**（GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分））：常用调试串口 RX；接 USB-TTL 交叉连接；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电气与驱动能力（STM32H7）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB8 | GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX | I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（STM32H7） | 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（STM32H7） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 STM32H743ZIT6；1.62–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| PA14 | SWCLK / JTCK / GPIOA_14 | SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| BOOT0 / NRST | 启动选择 / 复位（低有效） | BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| PH0 / PH1 | OSC_IN / OSC_OUT（HSE 外部晶振） | HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32H7 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PB8；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

用于 STM32H7 项目评审时，可按「PB8」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Nucleo-H743ZI2 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。
- 边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「PB8」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB8」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions
- ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation
- STM32H7 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-h7-pinout-001](./r01-stm32-h7-pinout-001.md)

---

**上一篇**：[STM32H7 引脚映射速查表：引脚分配与 strapping 检查（STM32H7）（STM3](./r01-stm32-h7-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 引脚映射速查表：PA13（STM32H743ZIT6）](./r01-stm32-h7-pinout-009.md)
