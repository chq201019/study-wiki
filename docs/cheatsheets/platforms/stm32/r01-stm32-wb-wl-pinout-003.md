---
title: "STM32WB/WL 引脚映射速查表：PB12–PB15（STM32WL55JCI6）"
description: "STM32WB/WL 引脚映射速查表：PB12–PB15；适用 STM32WL55JCI6 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32WB/WL 引脚映射速查表：PB12–PB15（STM32WL55JCI6）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WL55JCI6（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB12–PB15**：复用/功能为 SPI2_NSS/SCK/MISO/MOSI / GPIO；电气与使用约束：SPI2 常用；片选默认高电平，上电配置为上拉输出；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA7**（GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7）：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PB8** 支持 GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX；边界条件：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **低功耗/唤醒（STM32WB/WL）**：复用/功能为 1.71–3.6V；GPIO 多数 5V 容忍（FT）；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB9**（GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX）：I2C 重映射；注意与 CAN 复用冲突；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA4** 支持 GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4；边界条件：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PB0**：复用/功能为 GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分）；电气与使用约束：PWM/ADC 复用；不同系列 AF 编号不同；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PB1**（GPIOB_1 / TIM3_CH4 / ADC1_IN9）：批量 GPIO 置位用 BSRR 原子操作，避免读改写；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA5** 支持 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；边界条件：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PB7**：复用/功能为 GPIOB_7 / I2C1_SDA / USART1_RX（重映射）；电气与使用约束：I2C SDA 常用；上拉电阻按总线电容与速率选择；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA13**（SWDIO / JTMS / GPIOA_13）：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（STM32WB/WL）** 支持 Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB12–PB15 | SPI2_NSS/SCK/MISO/MOSI / GPIO | SPI2 常用；片选默认高电平，上电配置为上拉输出；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PA7 | GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7 | SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PB8 | GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX | I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（STM32WB/WL） | 1.71–3.6V；GPIO 多数 5V 容忍（FT） | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PB9 | GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX | I2C 重映射；注意与 CAN 复用冲突；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |
| PA4 | GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4 | SPI 片选或 DAC；DAC 缓冲输出带载能力有限；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记 | 按 STM32WB/WL 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PB12–PB15；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表当作 STM32WB/WL 的「PB12–PB15」检查单：硬件上先查 STM32WL55JCI6 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：SPI2 常用；片选默认高电平，上电配置为上拉输出；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。
- 边界条件：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；WB/WL 注意无线协议核共享引脚与 RF 专用引脚，配置前查应用笔记。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「PB12–PB15」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB12–PB15」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[STM32WB/WL 引脚映射速查表：ADC/模拟输入（STM32WB/WL）（STM32WB5](./r01-stm32-wb-wl-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 引脚映射速查表：PA12（STM32WLE5CCU6）](./r01-stm32-wb-wl-pinout-004.md)
