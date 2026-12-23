---
title: "STM32F7 引脚映射速查表：串口/总线默认引脚（STM32F7）（STM32F722RET6）"
description: "STM32F7 引脚映射速查表：串口/总线默认引脚（STM32F7）；适用 STM32F722RET6 与 STM32CubeF7 v1.17.2 / HAL v1.17.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.2 / HAL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5"
  - "ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation"
  - "STM32F7 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F7 引脚映射速查表：串口/总线默认引脚（STM32F7）（STM32F722RET6）

> **适用型号/版本**：STM32F7（代表型号：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.2 / HAL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F722RET6（STM32F7）
- 芯片/内核：Cortex-M7 216 MHz（含 ART 加速器与 I/D Cache）
- 存储/SDK 版本：512 KB–2 MB Flash，256–512 KB SRAM；STM32CubeF7 v1.17.2 / HAL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口/总线默认引脚（STM32F7）**：复用/功能为 UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK）；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（STM32F7）**（VDD/GND/VDDA/IO 电压域与去耦）：1.7–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **3V3 / VDDA / VREF+ / GND** 支持电源与模拟参考；边界条件：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA2**：复用/功能为 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；电气与使用约束：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电气与驱动能力（STM32F7）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA11** 支持 GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4；边界条件：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA12**：复用/功能为 GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR；电气与使用约束：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA3**（GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4）：默认串口 RX；5V 容忍需确认 FT；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB9** 支持 GPIOB_9 / I2C1_SDA（重映射）/ TIM4_CH4 / CAN_TX；边界条件：I2C 重映射；注意与 CAN 复用冲突；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA0**：复用/功能为 GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列）；电气与使用约束：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PB12–PB15**（SPI2_NSS/SCK/MISO/MOSI / GPIO）：SPI2 常用；片选默认高电平，上电配置为上拉输出；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB1** 支持 GPIOB_1 / TIM3_CH4 / ADC1_IN9；边界条件：批量 GPIO 置位用 BSRR 原子操作，避免读改写；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 串口/总线默认引脚（STM32F7） | UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STM32F7） | VDD/GND/VDDA/IO 电压域与去耦 | 1.7–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| 3V3 / VDDA / VREF+ / GND | 电源与模拟参考 | VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（STM32F7） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |
| PA11 | GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4 | USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；F4/F7/H7 用 GPIOx_AFR 选择 AF 编号并开相应 AHB/APB 时钟 | 按 STM32F7 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32F7 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：串口/总线默认引脚（STM32F7）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表当作 STM32F7 的「串口/总线默认引脚（STM32F7）」检查单：硬件上先查 STM32F722RET6 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：1.7–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「串口/总线默认引脚（STM32F7）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口/总线默认引脚（STM32F7）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions
- ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation
- STM32F7 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-f7-pinout-003](./r01-stm32-f7-pinout-003.md)

---

**上一篇**：[STM32F7 引脚映射速查表：PA5（STM32F767ZIT6）](./r01-stm32-f7-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 引脚映射速查表：PA9（Nucleo-F767ZI）](./r01-stm32-f7-pinout-008.md)
