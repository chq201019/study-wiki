---
title: "STM32L1 引脚映射速查表：PB1（Nucleo-L152RE）"
description: "STM32L1 引脚映射速查表：PB1；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.4 / HAL v1.10.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.4 / HAL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual Rev 16"
  - "ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation"
  - "STM32L1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32L1 引脚映射速查表：PB1（Nucleo-L152RE）

> **适用型号/版本**：STM32L1（代表型号：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.4 / HAL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L152RE（STM32L1）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储/SDK 版本：64–512 KB Flash，16–80 KB SRAM；STM32CubeL1 v1.10.4 / HAL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（STM32L1）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PC14 / PC15** 支持 OSC32_IN / OSC32_OUT / GPIO（低驱动）；边界条件：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PC13**：复用/功能为板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；电气与使用约束：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电源与去耦（STM32L1）**（VDD/GND/VDDA/IO 电压域与去耦）：1.65–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **3V3 / VDDA / VREF+ / GND** 支持电源与模拟参考；边界条件：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（STM32L1）**：复用/功能为 64–512 KB Flash，16–80 KB SRAM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA4**（GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4）：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA14** 支持 SWCLK / JTCK / GPIOA_14；边界条件：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA2**：复用/功能为 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；电气与使用约束：默认串口 TX 常用；连接 USB-TTL 交叉到 RX。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA11**（GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4）：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗/唤醒（STM32L1）** 支持 1.65–3.6V；GPIO 多数 5V 容忍（FT）；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB1 | GPIOB_1 / TIM3_CH4 / ADC1_IN9 | 批量 GPIO 置位用 BSRR 原子操作，避免读改写 | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（STM32L1） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| PC14 / PC15 | OSC32_IN / OSC32_OUT / GPIO（低驱动） | 外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号 | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| PC13 | 板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO | BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA） | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STM32L1） | VDD/GND/VDDA/IO 电压域与去耦 | 1.65–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| 3V3 / VDDA / VREF+ / GND | 电源与模拟参考 | VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32L1 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

阅读顺序建议：先看 12 个核心要点建立 STM32L1「PB1」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Nucleo-L152RE 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：批量 GPIO 置位用 BSRR 原子操作，避免读改写。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「PB1」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB1」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation
- STM32L1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-l1-pinout-003](./r01-stm32-l1-pinout-003.md)

---

**上一篇**：[STM32L1 引脚映射速查表：PA1（STM32L162ZET6）](./r01-stm32-l1-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 引脚映射速查表：电源与去耦（STM32L1）（STM32L151CBT6 · R](./r01-stm32-l1-pinout-005.md)
