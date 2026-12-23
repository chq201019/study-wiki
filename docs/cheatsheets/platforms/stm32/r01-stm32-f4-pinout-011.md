---
title: "STM32F4 引脚映射速查表：PA4（STM32F407VGT6）"
description: "STM32F4 引脚映射速查表：PA4；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.0 / HAL v1.28.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.0 / HAL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19"
  - "ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation"
  - "STM32F4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F4 引脚映射速查表：PA4（STM32F407VGT6）

> **适用型号/版本**：STM32F4（代表型号：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.0 / HAL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F407VGT6（STM32F4）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储/SDK 版本：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.0 / HAL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA4**：复用/功能为 GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4；电气与使用约束：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（STM32F4）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA3** 支持 GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4；边界条件：默认串口 RX；5V 容忍需确认 FT；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **下载与调试接口（STM32F4）**：复用/功能为 BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK；电气与使用约束：记录 STM32F4 下载/调试引脚、电平与工具链（STM32CubeF4 v1.28.0 / HAL v1.28.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA13**（SWDIO / JTMS / GPIOA_13）：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **BOOT0 / NRST** 支持启动选择 / 复位（低有效）；边界条件：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PC14 / PC15**：复用/功能为 OSC32_IN / OSC32_OUT / GPIO（低驱动）；电气与使用约束：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA15**（JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15）：默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PH0 / PH1** 支持 OSC_IN / OSC_OUT（HSE 外部晶振）；边界条件：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA12**（GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR）：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA7** 支持 GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7；边界条件：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA4 | GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4 | SPI 片选或 DAC；DAC 缓冲输出带载能力有限；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F4 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（STM32F4） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 STM32F4 数据手册确认默认功能/上下拉后使用 |
| PA3 | GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4 | 默认串口 RX；5V 容忍需确认 FT；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F4 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（STM32F4） | BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK | 记录 STM32F4 下载/调试引脚、电平与工具链（STM32CubeF4 v1.28.0 / HAL v1.28.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 STM32F4 数据手册确认默认功能/上下拉后使用 |
| PA13 | SWDIO / JTMS / GPIOA_13 | SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F4 数据手册确认默认功能/上下拉后使用 |
| BOOT0 / NRST | 启动选择 / 复位（低有效） | BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F4 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32F4 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PA4；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32F407VGT6 上落实「PA4」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「PA4」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA4」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation
- STM32F4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-f4-pinout-009](./r01-stm32-f4-pinout-009.md)

---

**上一篇**：[STM32F4 引脚映射速查表：PA2（Nucleo-F401RE）](./r01-stm32-f4-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 引脚映射速查表：PWM/定时器资源（STM32F4）（STM32F411CEU6](./r01-stm32-f4-pinout-012.md)
