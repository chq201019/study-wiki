---
title: "STM32MP1 引脚映射速查表：PA2（STM32MP157C-DK2）"
description: "STM32MP1 引脚映射速查表：PA2；适用 STM32MP157C-DK2 与 OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157C-DK2 / OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual Rev 7"
  - "ST RM0786 STM32MP135 Reference Manual Rev 1"
  - "ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）"
  - "STM32MP1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：PA2（STM32MP157C-DK2）

> **适用型号/版本**：STM32MP1（代表型号：STM32MP157C-DK2）｜ **SDK/工具链**：OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（STM32MP1）
- 芯片/内核：Cortex-A7 双核（Linux）+ Cortex-M4（实时）
- 存储/SDK 版本：外置 DDR3/DDR4 512 MB–1 GB；Flash 为 eMMC/SD/NAND；OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x
- 文档版本：ST RM0436 STM32MP157 Reference Manual Rev 7
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA2**：复用/功能为 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；电气与使用约束：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **BOOT0 / NRST**（启动选择 / 复位（低有效））：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ADC/模拟输入（STM32MP1）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA11**：复用/功能为 GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4；电气与使用约束：USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA6**（GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6）：SPI MISO；复用功能号按系列 AFRL 表选择；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA1** 支持 GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS；边界条件：模拟/定时器复用；外接 5V 前查数据手册 FT 列；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PB8**：复用/功能为 GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX；电气与使用约束：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **下载与调试接口（STM32MP1）**（BOOT0（10k 下拉）+ NRST / PA13 SWDIO / PA14 SWCLK）：记录 STM32MP1 下载/调试引脚、电平与工具链（OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA10** 支持 GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分）；边界条件：常用调试串口 RX；接 USB-TTL 交叉连接；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PC13**：复用/功能为板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；电气与使用约束：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM/定时器资源（STM32MP1）**（Cortex-A7 双核（Linux）+ Cortex-M4（实时） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA12** 支持 GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR；边界条件：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| BOOT0 / NRST | 启动选择 / 复位（低有效） | BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（STM32MP1） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PA11 | GPIOA_11 / USB_DM / CAN_RX（部分）/ TIM1_CH4 | USB D- 或 CAN 复用；作普通 GPIO 时注意 USB 驱动冲突；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PA6 | GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6 | SPI MISO；复用功能号按系列 AFRL 表选择；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PA1 | GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS | 模拟/定时器复用；外接 5V 前查数据手册 FT 列；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STM32MP1 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：PA2；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32MP1「PA2」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32MP157C-DK2 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。
- 边界条件：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32MP1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「PA2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual Rev 7
- ST RM0786 STM32MP135 Reference Manual Rev 1
- ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）
- STM32MP1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stm32-mp1-pinout-002](./r01-stm32-mp1-pinout-002.md)

---

**上一篇**：[STM32MP1 引脚映射速查表：PB1（STM32MP135F-DK）](./r01-stm32-mp1-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 引脚映射速查表：PA13（STM32MP157F-DK2）](./r01-stm32-mp1-pinout-004.md)
