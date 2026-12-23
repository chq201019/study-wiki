---
title: "STM32MP1 引脚映射速查表：PC13（STM32MP157DAA1）"
description: "STM32MP1 引脚映射速查表：PC13；适用 STM32MP157DAA1 与 OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157DAA1 / OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual Rev 7"
  - "ST RM0786 STM32MP135 Reference Manual Rev 1"
  - "ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）"
  - "STM32MP1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：PC13（STM32MP157DAA1）

> **适用型号/版本**：STM32MP1（代表型号：STM32MP157DAA1）｜ **SDK/工具链**：OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157DAA1（STM32MP1）
- 芯片/内核：Cortex-A7 双核（Linux）+ Cortex-M4（实时）
- 存储/SDK 版本：外置 DDR3/DDR4 512 MB–1 GB；Flash 为 eMMC/SD/NAND；OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x
- 文档版本：ST RM0436 STM32MP157 Reference Manual Rev 7
- 表型/平台组：引脚映射（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PC13**：复用/功能为板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；电气与使用约束：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PC14 / PC15**（OSC32_IN / OSC32_OUT / GPIO（低驱动））：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PB12–PB15** 支持 SPI2_NSS/SCK/MISO/MOSI / GPIO；边界条件：SPI2 常用；片选默认高电平，上电配置为上拉输出；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA2**：复用/功能为 GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3；电气与使用约束：默认串口 TX 常用；连接 USB-TTL 交叉到 RX；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **低功耗/唤醒（STM32MP1）**（1.8V/3.3V I/O 域按电源域；非 5V 容忍）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA5** 支持 GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1；边界条件：SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **3V3 / VDDA / VREF+ / GND**：复用/功能为电源与模拟参考；电气与使用约束：VDDA 经磁珠/RC 滤波；VREF+ 加 100nF+1uF 去耦；GPIO 非 5V 容忍引脚不可接 5V；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Flash/PSRAM/存储占用（STM32MP1）**（外置 DDR3/DDR4 512 MB–1 GB；Flash 为 eMMC/SD/NAND）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA13** 支持 SWDIO / JTMS / GPIOA_13；边界条件：SWD 调试数据；上电默认调试功能，复用为 GPIO 后需重新连接调试器；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA9**：复用/功能为 GPIOA_9 / USART1_TX / TIM1_CH2 / USB_VBUS（部分）；电气与使用约束：常用调试串口 TX；5V 容忍查 FT；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA15**（JTDI / SPI1_NSS / TIM2_CH1（remap）/ GPIOA_15）：默认 JTAG 引脚；用 SWD 时可在 AFIO/GPIO 配置中释放为 GPIO；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB8** 支持 GPIOB_8 / I2C1_SCL（重映射）/ TIM4_CH3 / CAN_RX；边界条件：I2C 重映射；F1 需 AFIO_MAPR 配置，F4 用 AFR 选择 AF4；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PC13 | 板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO | BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PC14 / PC15 | OSC32_IN / OSC32_OUT / GPIO（低驱动） | 外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PB12–PB15 | SPI2_NSS/SCK/MISO/MOSI / GPIO | SPI2 常用；片选默认高电平，上电配置为上拉输出；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PA2 | GPIOA_2 / USART2_TX / ADC1_IN2 / TIM2_CH3 | 默认串口 TX 常用；连接 USB-TTL 交叉到 RX；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（STM32MP1） | 1.8V/3.3V I/O 域按电源域；非 5V 容忍 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |
| PA5 | GPIOA_5 / SPI1_SCK / ADC1_IN5 / TIM2_CH1 | SPI 时钟；高速时缩短走线并配置 GPIO 速度等级；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux | 按 STM32MP1 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PC13；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

用于 STM32MP1 项目评审时，可按「PC13」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32MP157DAA1 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。
- 边界条件：外接 32.768kHz 晶振；作 GPIO 时驱动能力弱，仅低速信号；MP1 引脚由 Linux pinctrl 与 M4 协处理器共享，需查设备树 pinmux。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32MP1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「PC13」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PC13」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stm32-mp1-pinout-003](./r01-stm32-mp1-pinout-003.md)

---

**上一篇**：[STM32MP1 外设/寄存器速查表：USB（STM32MP157DAA1）](./r01-stm32-mp1-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 引脚映射速查表：PB1（STM32MP135F-DK）](./r01-stm32-mp1-pinout-002.md)
