---
title: "STM32L1 引脚映射速查表：电源与去耦（STM32L1）（STM32L151CBT6）"
description: "STM32L1 引脚映射速查表：电源与去耦（STM32L1）；适用 STM32L151CBT6 与 STM32CubeL1 v1.10.4 / HAL v1.10.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151CBT6 / STM32CubeL1 v1.10.4 / HAL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual Rev 16"
  - "ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation"
  - "STM32L1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32L1 引脚映射速查表：电源与去耦（STM32L1）（STM32L151CBT6）

> **适用型号/版本**：STM32L1（代表型号：STM32L151CBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.4 / HAL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L151CBT6（STM32L1）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储/SDK 版本：64–512 KB Flash，16–80 KB SRAM；STM32CubeL1 v1.10.4 / HAL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源与去耦（STM32L1）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：1.65–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA5**（GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1）：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（STM32L1）** 支持 1.65–3.6V；GPIO 多数 5V 容忍（FT）；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **3V3 / VDDA / VREF+ / GND**：复用/功能为电源与模拟参考；电气与使用约束：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA11**（GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4）：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PB8** 支持 GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX；边界条件：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA7**：复用/功能为 GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7；电气与使用约束：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PC14 / PC15**（OSC32_IN / OSC32_OUT / GPIO（低驱动））：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA4** 支持 GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4；边界条件：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA2**：复用/功能为 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；电气与使用约束：默认串口 TX 常用；连接 USB-TTL 交叉到 RX。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PB6**（GPIOB_6 / I2C1_SCL / USART1_TX（重映射））：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **下载与调试接口（STM32L1）** 支持 BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK；边界条件：记录 STM32L1 下载/调试引脚、电平与工具链（STM32CubeL1 v1.10.4 / HAL v1.10.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源与去耦（STM32L1） | VDD/GND/VDDA/IO 电压域与去耦 | 1.65–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| PA5 | GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1 | SPI 时钟；高速时缩短走线并配置 GPIO 速度等级 | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（STM32L1） | 1.65–3.6V；GPIO 多数 5V 容忍（FT） | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| 3V3 / VDDA / VREF+ / GND | 电源与模拟参考 | VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| PA11 | GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4 | USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突 | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |
| PB8 | GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX | I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4 | 按 STM32L1 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：电源与去耦（STM32L1）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32L1 的「电源与去耦（STM32L1）」往往牵涉时钟、复用与电平三处约束，STM32L151CBT6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：1.65–3.6V；GPIO 多数 5V 容忍（FT）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「电源与去耦（STM32L1）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源与去耦（STM32L1）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-l1-pinout-006](./r01-stm32-l1-pinout-006.md)

---

**上一篇**：[STM32L1 引脚映射速查表：PB1（Nucleo-L152RE）](./r01-stm32-l1-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 引脚映射速查表：电气与驱动能力（STM32L1）（STM32L152RET6](./r01-stm32-l1-pinout-006.md)
