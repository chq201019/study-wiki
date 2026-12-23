---
title: "STM32F3 引脚映射速查表：PB7（Nucleo-F303RE）"
description: "STM32F3 引脚映射速查表：PB7；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.5 / HAL v1.11.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.5 / HAL v1.11.x"
sources:
  - "ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10"
  - "ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32F3 引脚映射速查表：PB7（Nucleo-F303RE）

> **适用型号/版本**：STM32F3（代表型号：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.5 / HAL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F303RE（STM32F3）
- 芯片/内核：Cortex-M4F 72 MHz
- 存储/SDK 版本：32–512 KB Flash，8–80 KB SRAM；STM32CubeF3 v1.11.5 / HAL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB7**：复用/功能为 GPIOB_7 / I2C1_SDA / USART1_RX（重映射）；电气与使用约束：I2C SDA 常用；上拉电阻按总线电容与速率选择。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **串口/总线默认引脚（STM32F3）**（UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK））：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PB12–PB15** 支持 SPI2_NSS/SCK/MISO/MOSI / GPIO；边界条件：SPI2 常用；片选默认高电平，上电配置为上拉输出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB0**：复用/功能为 GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分）；电气与使用约束：PWM/ADC 复用；不同系列 AF 编号不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BOOT0 / NRST**（启动选择 / 复位（低有效））：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA15** 支持 JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15；边界条件：默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PH0 / PH1**：复用/功能为 OSC_IN / OSC_OUT（HSE 外部晶振）；电气与使用约束：HSE 晶振 8MHz 常见；负载电容按晶体 CL 选择，时钟配置 HSE 起振超时查晶振/电容。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PWM/定时器资源（STM32F3）**（Cortex-M4F 72 MHz 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA3** 支持 GPIOA_3 / USART2_RX / ADC1_IN3 / TIM2_CH4；边界条件：默认串口 RX；5V 容忍需确认 FT；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（STM32F3）**：复用/功能为 BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK；电气与使用约束：记录 STM32F3 下载/调试引脚、电平与工具链（STM32CubeF3 v1.11.5 / HAL v1.11.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ADC/模拟输入（STM32F3）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA6** 支持 GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6；边界条件：SPI MISO；复用功能号按系列 AFRL 表选择；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB7 | GPIOB_7 / I2C1_SDA / USART1_RX（重映射） | I2C SDA 常用；上拉电阻按总线电容与速率选择 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（STM32F3） | UART TX=PA9（USART1_TX）、RX=PA10（USART1_RX）；I2C SDA=PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）、SCL=PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；SPI MOSI=PA7（SPI1_MOSI）、SCK=PA5（SPI1_SCK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PB12–PB15 | SPI2_NSS/SCK/MISO/MOSI / GPIO | SPI2 常用；片选默认高电平，上电配置为上拉输出 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PB0 | GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分） | PWM/ADC 复用；不同系列 AF 编号不同 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| BOOT0 / NRST | 启动选择 / 复位（低有效） | BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地 | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |
| PA15 | JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15 | 默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO | 按 STM32F3 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32F3 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PB7；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 Nucleo-F303RE 上落实「PB7」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：I2C SDA 常用；上拉电阻按总线电容与速率选择。
- 边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「PB7」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB7」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation
- STM32F3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-f3-pinout-001](./r01-stm32-f3-pinout-001.md)

---

**上一篇**：[STM32F3 引脚映射速查表：PA5（STM32F334C8T6）](./r01-stm32-f3-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 引脚映射速查表：PC13（STM32F303CCT6）](./r01-stm32-f3-pinout-005.md)
