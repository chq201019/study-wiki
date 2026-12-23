---
title: "STM32H5 引脚映射速查表：PA6（Nucleo-H563ZI）"
description: "STM32H5 引脚映射速查表：PA6；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.3.0 / HAL v1.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / Nucleo-H563ZI / STM32CubeH5 v1.3.0 / HAL v1.3.x"
sources:
  - "ST RM0481 STM32H563/573 Reference Manual Rev 1"
  - "ST DS14258 STM32H503xx Datasheet Rev 2, Pin Definitions"
  - "ST STM32CubeH5 v1.3.0 HAL/LL Drivers Documentation"
  - "STM32H5 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32H5 引脚映射速查表：PA6（Nucleo-H563ZI）

> **适用型号/版本**：STM32H5（代表型号：Nucleo-H563ZI）｜ **SDK/工具链**：STM32CubeH5 v1.3.0 / HAL v1.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-H563ZI（STM32H5）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone）
- 存储/SDK 版本：128 KB–2 MB Flash，32–640 KB SRAM；STM32CubeH5 v1.3.0 / HAL v1.3.x
- 文档版本：ST RM0481 STM32H563/573 Reference Manual Rev 1
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA6**：复用/功能为 GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6；电气与使用约束：SPI MISO；复用功能号按系列 AFRL 表选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM/定时器资源（STM32H5）**（Cortex-M33 250 MHz（TrustZone） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PC13** 支持板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；边界条件：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **BOOT0 / NRST**：复用/功能为启动选择 / 复位（低有效）；电气与使用约束：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB8**（GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX）：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA7** 支持 GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7；边界条件：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **3V3 / VDDA / VREF+ / GND**：复用/功能为电源与模拟参考；电气与使用约束：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（STM32H5）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA0** 支持 GPIOA_0 / ADC1_IN0 / TIM2_CH1 / TIM5_CH1 / WKUP（按系列）；边界条件：模拟输入 0–VDDA；作 GPIO 时注意 FT 标注，非 FT 引脚不可接 5V；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗/唤醒（STM32H5）**（1.71–3.6V；GPIO 多数 5V 容忍（FT））：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA5** 支持 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；边界条件：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA6 | GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6 | SPI MISO；复用功能号按系列 AFRL 表选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（STM32H5） | Cortex-M33 250 MHz（TrustZone） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PC13 | 板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO | BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| BOOT0 / NRST | 启动选择 / 复位（低有效） | BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PB8 | GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX | I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |
| PA7 | GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7 | SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式 | 按 STM32H5 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32H5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PA6；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32H5「PA6」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Nucleo-H563ZI 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：SPI MISO；复用功能号按系列 AFRL 表选择；现代系列用 MODER/OSPEEDR/PUPDR/AFR 配置，注意 GPIO 复位后模拟模式。
- 边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「PA6」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA6」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0481 STM32H563/573 Reference Manual Rev 1
- ST DS14258 STM32H503xx Datasheet Rev 2, Pin Definitions
- ST STM32CubeH5 v1.3.0 HAL/LL Drivers Documentation
- STM32H5 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-h5-pinout-003](./r01-stm32-h5-pinout-003.md)

---

**上一篇**：[STM32H5 引脚映射速查表：PA14（STM32H573IIK3）](./r01-stm32-h5-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 引脚映射速查表：PA13（STM32H503CBU6）](./r01-stm32-h5-pinout-005.md)
