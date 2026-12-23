---
title: "STM32 跨系列引脚映射速查表：PA1（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）"
description: "STM32 跨系列引脚映射速查表：PA1；适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 与 STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32 跨系列 / STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 / STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL"
sources:
  - "ST STM32CubeMX v6.14.x User Manual UM1718"
  - "ST STM32CubeIDE v1.19.x User Guide UM2609"
  - "ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）"
  - "STM32 跨系列 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32 跨系列引脚映射速查表：PA1（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）

> **适用型号/版本**：STM32 跨系列（代表型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）｜ **SDK/工具链**：STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1（STM32 跨系列）
- 芯片/内核：Cortex-M0/M0+/M3/M4F/M7/M33 + Cortex-A7（MP1）
- 存储/SDK 版本：Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列）；STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL
- 文档版本：ST STM32CubeMX v6.14.x User Manual UM1718
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA1**：复用/功能为 GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS；电气与使用约束：模拟/定时器复用；外接 5V 前查数据手册 FT 列；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（STM32 跨系列）**（VDD/GND/VDDA/IO 电压域与去耦）：1.8–3.6V（低功耗系列 1.65V 起）；GPIO 5V 容忍按 FT 标注；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA14** 支持 SWCLK / JTCK / GPIOA_14；边界条件：SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（STM32 跨系列）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB7**（GPIOB_7 / I2C1_SDA / USART1_RX（重映射））：I2C SDA 常用；上拉电阻按总线电容与速率选择；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PB0** 支持 GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分）；边界条件：PWM/ADC 复用；不同系列 AF 编号不同；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA2**：复用/功能为 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；电气与使用约束：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA15**（JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15）：默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC/模拟输入（STM32 跨系列）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PB9**：复用/功能为 GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX；电气与使用约束：I2C 重映射；注意与 CAN 复用冲突；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PC13**（板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO）：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **3V3 / VDDA / VREF+ / GND** 支持电源与模拟参考；边界条件：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA1 | GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS | 模拟/定时器复用；外接 5V 前查数据手册 FT 列；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STM32 跨系列） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–3.6V（低功耗系列 1.65V 起）；GPIO 5V 容忍按 FT 标注；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| PA14 | SWCLK / JTCK / GPIOA_14 | SWD 调试时钟；与 GND 一起接 ST-LINK/调试器；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（STM32 跨系列） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| PB7 | GPIOB_7 / I2C1_SDA / USART1_RX（重映射） | I2C SDA 常用；上拉电阻按总线电容与速率选择；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| PB0 | GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分） | PWM/ADC 复用；不同系列 AF 编号不同；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32 跨系列 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PA1；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32 跨系列的「PA1」核对：先确认供电/共地与 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：模拟/定时器复用；外接 5V 前查数据手册 FT 列；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异。
- 边界条件：1.8–3.6V（低功耗系列 1.65V 起）；GPIO 5V 容忍按 FT 标注；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「PA1」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA1」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST STM32CubeMX v6.14.x User Manual UM1718
- ST STM32CubeIDE v1.19.x User Guide UM2609
- ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）
- STM32 跨系列 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-cross-pinout-002](./r01-stm32-cross-pinout-002.md)

---

**上一篇**：[STM32 跨系列外设/寄存器速查表：RTC / 备份域（STM32 F0/F1/F2/F3/](./r01-stm32-cross-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列引脚映射速查表：PA1（STM32 F0/F1/F2/F3/F4/F7/G0](./r01-stm32-cross-pinout-002.md)
