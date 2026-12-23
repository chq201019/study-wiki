---
title: "STM32WB/WL 引脚映射速查表：PA12（STM32WLE5CCU6）"
description: "STM32WB/WL 引脚映射速查表：PA12；适用 STM32WLE5CCU6 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WLE5CCU6 / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32WB/WL 引脚映射速查表：PA12（STM32WLE5CCU6）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WLE5CCU6）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WLE5CCU6（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA12**：复用/功能为 GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR；电气与使用约束：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **3V3 / VDDA / VREF+ / GND**（电源与模拟参考）：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA10** 支持 GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分）；边界条件：常用调试串口 RX；接 USB-TTL 交叉连接；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **BOOT0 / NRST**：复用/功能为启动选择 / 复位（低有效）；电气与使用约束：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **下载与调试接口（STM32WB/WL）**（BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK）：记录 STM32WB/WL 下载/调试引脚、电平与工具链（STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA7** 支持 GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7；边界条件：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA14**：复用/功能为 SWCLK / JTCK / GPIOA_14；电气与使用约束：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA1**（GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS）：模拟/定时器复用；外接 5V 前查数据手册 FT 列；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（STM32WB/WL）** 支持 256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA8**：复用/功能为 GPIOA_8 / TIM1_CH1 / MCO / USART1_CK；电气与使用约束：PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列）；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA5**（GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1）：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA3** 支持 GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4；边界条件：默认串口 RX；5V 容忍需确认 FT；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA12 | GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR | USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| 3V3 / VDDA / VREF+ / GND | 电源与模拟参考 | VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PA10 | GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分） | 常用调试串口 RX；接 USB-TTL 交叉连接；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| BOOT0 / NRST | 启动选择 / 复位（低有效） | BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（STM32WB/WL） | BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK | 记录 STM32WB/WL 下载/调试引脚、电平与工具链（STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PA7 | GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7 | SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PA12；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32WLE5CCU6 上落实「PA12」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。
- 边界条件：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「PA12」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA12」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[STM32WB/WL 引脚映射速查表：PB12–PB15（STM32WL55JCI6](./r01-stm32-wb-wl-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 引脚映射速查表：下载与调试接口（STM32WB/WL）（STM32WB55](./r01-stm32-wb-wl-pinout-005.md)
