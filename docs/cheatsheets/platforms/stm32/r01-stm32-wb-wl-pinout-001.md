---
title: "STM32WB/WL 引脚映射速查表：BOOT0 / NRST（STM32WB55CGU6）"
description: "STM32WB/WL 引脚映射速查表：BOOT0 / NRST；适用 STM32WB55CGU6 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32WB/WL 引脚映射速查表：BOOT0 / NRST（STM32WB55CGU6）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB55CGU6（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BOOT0 / NRST**：复用/功能为启动选择 / 复位（低有效）；电气与使用约束：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **下载与调试接口（STM32WB/WL）**（BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK）：记录 STM32WB/WL 下载/调试引脚、电平与工具链（STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电源与去耦（STM32WB/WL）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.71–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB0**：复用/功能为 GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分）；电气与使用约束：PWM/ADC 复用；不同系列 AF 编号不同；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PH0 / PH1**（OSC_IN / OSC_OUT（HSE 外部晶振））：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PB6** 支持 GPIOB_6 / I2C1_SCL / USART1_TX（重映射）；边界条件：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（STM32WB/WL）**：复用/功能为 256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA9**（GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分））：常用调试串口 TX；5V 容忍查 FT；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB12–PB15** 支持 SPI2_NSS/SCK/MISO/MOSI / GPIO；边界条件：SPI2 常用；片选默认高电平，上电配置为上拉输出；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **引脚分配与 strapping 检查（STM32WB/WL）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 STM32WB55CGU6；1.71–3.6V；GPIO 多数 5V 容忍（FT）；按 ST RM0434 STM32WB55xx Reference Manual Rev 9 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（STM32WB/WL）**（UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK））：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA4** 支持 GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4；边界条件：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| BOOT0 / NRST | 启动选择 / 复位（低有效） | BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（STM32WB/WL） | BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK | 记录 STM32WB/WL 下载/调试引脚、电平与工具链（STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STM32WB/WL） | VDD/GND/VDDA/IO 电压域与去耦 | 1.71–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PB0 | GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分） | PWM/ADC 复用；不同系列 AF 编号不同；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PH0 / PH1 | OSC_IN / OSC_OUT（HSE 外部晶振） | HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PB6 | GPIOB_6 / I2C1_SCL / USART1_TX（重映射） | I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32WB/WL GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：BOOT0 / NRST；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32WB/WL 的「BOOT0 / NRST」往往牵涉时钟、复用与电平三处约束，STM32WB55CGU6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。
- 边界条件：记录 STM32WB/WL 下载/调试引脚、电平与工具链（STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「BOOT0 / NRST」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BOOT0 / NRST」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0434 STM32WB55xx Reference Manual Rev 9
- ST RM0461 STM32WL55xx Reference Manual Rev 6
- ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL
- STM32WB/WL Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-wb-wl-pinout-005](./r01-stm32-wb-wl-pinout-005.md)

---

**上一篇**：[STM32WB/WL 外设/寄存器速查表：DAC（按型号）（STM32WL55JCI6 · R0](./r01-stm32-wb-wl-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 引脚映射速查表：ADC/模拟输入（STM32WB/WL）（STM32WB5](./r01-stm32-wb-wl-pinout-002.md)
