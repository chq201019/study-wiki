---
title: "STM32MP1 引脚映射速查表：PB1（STM32MP135F-DK）"
description: "STM32MP1 引脚映射速查表：PB1；适用 STM32MP135F-DK 与 OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP135F-DK / OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual Rev 7"
  - "ST RM0786 STM32MP135 Reference Manual Rev 1"
  - "ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）"
  - "STM32MP1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：PB1（STM32MP135F-DK）

> **适用型号/版本**：STM32MP1（代表型号：STM32MP135F-DK）｜ **SDK/工具链**：OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP135F-DK（STM32MP1）
- 芯片/内核：Cortex-A7 双核（Linux）+ Cortex-M4（实时）
- 存储/SDK 版本：外置 DDR3/DDR4 512 MB–1 GB；Flash 为 eMMC/SD/NAND；OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x
- 文档版本：ST RM0436 STM32MP157 Reference Manual Rev 7
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB1**：复用/功能为 GPIOB_1 / TIM3_CH4 / ADC1_IN9；电气与使用约束：批量 GPIO 置位用 BSRR 原子操作，避免读改写；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA2**（GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3）：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电源与去耦（STM32MP1）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.8V/3.3V I/O 域按电源域；非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PC14 / PC15**：复用/功能为 OSC32_IN / OSC32_OUT / GPIO（低驱动）；电气与使用约束：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA12**（GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR）：USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **引脚分配与 strapping 检查（STM32MP1）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 STM32MP157DAA1；1.8V/3.3V I/O 域按电源域；非 5V 容忍；按 ST RM0436 STM32MP157 Reference Manual Rev 7 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **低功耗/唤醒（STM32MP1）**：复用/功能为 1.8V/3.3V I/O 域按电源域；非 5V 容忍；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA6**（GPIOA_6 / SPI1_MISO / TIM3_CH1 / ADC1_IN6）：SPI MISO；复用功能号按系列 AFRL 表选择；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA5** 支持 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；边界条件：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA7**：复用/功能为 GPIOA_7 / SPI1_MOSI / TIM3_CH2 / ADC1_IN7；电气与使用约束：SPI MOSI；注意 F1 使用 AFIO remap 而非 AFR；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA8**（GPIOA_8 / TIM1_CH1 / MCO / USART1_CK）：PWM/时钟输出；高级定时器 TIM1 需使能 BDTR.MOE（部分系列）；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB6** 支持 GPIOB_6 / I2C1_SCL / USART1_TX（重映射）；边界条件：I2C SCL 常用；外接 4.7kΩ 上拉到 3.3V；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB1 | GPIOB_1 / TIM3_CH4 / ADC1_IN9 | 批量 GPIO 置位用 BSRR 原子操作，避免读改写；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STM32MP1） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8V/3.3V I/O 域按电源域；非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PC14 / PC15 | OSC32_IN / OSC32_OUT / GPIO（低驱动） | 外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PA12 | GPIOA_12 / USB_DP / CAN_TX（部分）/ TIM1_ETR | USB D+ 或 CAN；USB 枚举失败查 D+/D- 与 3.3V；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（STM32MP1） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 STM32MP157DAA1；1.8V/3.3V I/O 域按电源域；非 5V 容忍；按 ST RM0436 STM32MP157 Reference Manual Rev 7 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PB1；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

排查 STM32MP1 的「PB1」问题时，先对照本表确认 STM32MP135F-DK 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：批量 GPIO 置位用 BSRR 原子操作，避免读改写；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。
- 边界条件：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32MP1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F1 迁到 STM32L4/L4+ 时：先核对目标平台 Pin Definitions/设备树中与「PB1」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB1」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-mp1-pinout-005](./r01-stm32-mp1-pinout-005.md)

---

**上一篇**：[STM32MP1 引脚映射速查表：PC13（STM32MP157DAA1）](./r01-stm32-mp1-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 引脚映射速查表：PA2（STM32MP157C-DK2）](./r01-stm32-mp1-pinout-003.md)
