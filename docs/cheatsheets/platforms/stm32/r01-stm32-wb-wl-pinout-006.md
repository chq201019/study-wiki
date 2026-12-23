---
title: "STM32WB/WL 引脚映射速查表：PB1（STM32WB5MMG）"
description: "STM32WB/WL 引脚映射速查表：PB1；适用 STM32WB5MMG 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB5MMG / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32WB/WL 引脚映射速查表：PB1（STM32WB5MMG）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WB5MMG）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB5MMG（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA5**（GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1）：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA2** 支持 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；边界条件：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA3**：复用/功能为 GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4；电气与使用约束：默认串口 RX；5V 容忍需确认 FT；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA14**（SWCLK / JTCK / GPIOA_14）：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（STM32WB/WL）** 支持 256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PB7**：复用/功能为 GPIOB_7 / I2C1_SDA / USART1_RX（重映射）；电气与使用约束：I2C SDA 常用；上拉电阻按总线电容与速率选择；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（STM32WB/WL）**（1.71–3.6V；GPIO 多数 5V 容忍（FT））：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB12–PB15** 支持 SPI2_NSS/SCK/MISO/MOSI / GPIO；边界条件：SPI2 常用；片选默认高电平，上电配置为上拉输出；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA4**：复用/功能为 GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4；电气与使用约束：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA10**（GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分））：常用调试串口 RX；接 USB-TTL 交叉连接；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA9** 支持 GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分）；边界条件：常用调试串口 TX；5V 容忍查 FT；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB1 | GPIOB_1 / TIM3_CH4 / ADC1_IN9 | 批量 GPIO 置位用 BSRR 原子操作，避免读改写；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PA5 | GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1 | SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PA3 | GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4 | 默认串口 RX；5V 容忍需确认 FT；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PA14 | SWCLK / JTCK / GPIOA_14 | SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（STM32WB/WL） | 256 KB–1 MB Flash，64–256 KB SRAM（双核共享） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PB1；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

用于 STM32WB/WL 项目评审时，可按「PB1」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32WB5MMG 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：批量 GPIO 置位用 BSRR 原子操作，避免读改写；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。
- 边界条件：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「PB1」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB1」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-wb-wl-pinout-002](./r01-stm32-wb-wl-pinout-002.md)

---

**上一篇**：[STM32WB/WL 引脚映射速查表：下载与调试接口（STM32WB/WL）（STM32WB55](./r01-stm32-wb-wl-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 引脚映射速查表：低功耗/唤醒（STM32WB/WL）（STM32WL55J](./r01-stm32-wb-wl-pinout-007.md)
