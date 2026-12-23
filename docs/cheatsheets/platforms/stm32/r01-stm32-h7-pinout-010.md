---
title: "STM32H7 引脚映射速查表：PB0（STM32H750VBT6）"
description: "STM32H7 引脚映射速查表：PB0；适用 STM32H750VBT6 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "STM32H7 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32H7 引脚映射速查表：PB0（STM32H750VBT6）

> **适用型号/版本**：STM32H7（代表型号：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H750VBT6（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB0**：复用/功能为 GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分）；电气与使用约束：PWM/ADC 复用；不同系列 AF 编号不同；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA0**（GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列））：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（STM32H7）** 支持 1.62–3.6V；GPIO 多数 5V 容忍（FT）；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电气与驱动能力（STM32H7）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（STM32H7）** 支持 UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（STM32H7）**：复用/功能为 BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK；电气与使用约束：记录 STM32H7 下载/调试引脚、电平与工具链（STM32CubeH7 v1.12.1 / HAL v1.12.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PC13**（板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO）：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA11** 支持 GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4；边界条件：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PH0 / PH1**：复用/功能为 OSC_IN / OSC_OUT（HSE 外部晶振）；电气与使用约束：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA6**（GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6）：SPI MISO；复用功能号按系列 AFRL 表选择；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB12–PB15** 支持 SPI2_NSS/SCK/MISO/MOSI / GPIO；边界条件：SPI2 常用；片选默认高电平，上电配置为上拉输出；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB0 | GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分） | PWM/ADC 复用；不同系列 AF 编号不同；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| PA0 | GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列） | 模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（STM32H7） | 1.62–3.6V；GPIO 多数 5V 容忍（FT） | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| PB1 | GPIOB_1 / TIM3_CH4 / ADC1_IN9 | 批量 GPIO 置位用 BSRR 原子操作，避免读改写；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（STM32H7） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（STM32H7） | UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STM32H7 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PB0；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32H7「PB0」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32H750VBT6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：PWM/ADC 复用；不同系列 AF 编号不同；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。
- 边界条件：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「PB0」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB0」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-h7-pinout-005](./r01-stm32-h7-pinout-005.md)

---

**上一篇**：[STM32H7 引脚映射速查表：PA13（STM32H743ZIT6）](./r01-stm32-h7-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 引脚映射速查表：PA14（STM32H723ZGT6）](./r01-stm32-h7-pinout-011.md)
