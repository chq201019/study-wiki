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
2. **Flash/PSRAM/存储占用（STM32 跨系列）**（Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列））：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PC13** 支持板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO；边界条件：BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **低功耗/唤醒（STM32 跨系列）**：复用/功能为 1.8–3.6V（低功耗系列 1.65V 起）；GPIO 5V 容忍按 FT 标注；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **引脚分配与 strapping 检查（STM32 跨系列）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1；1.8–3.6V（低功耗系列 1.65V 起）；GPIO 5V 容忍按 FT 标注；按 ST STM32CubeMX v6.14.x User Manual UM1718 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **下载与调试接口（STM32 跨系列）** 支持 BOOT0 / PA13 SWDIO / PA14 SWCLK；边界条件：记录 STM32 跨系列下载/调试引脚、电平与工具链（STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA10**：复用/功能为 GPIOA_10 / USART1_RX / TIM1_CH3 / USB_ID（部分）；电气与使用约束：常用调试串口 RX；接 USB-TTL 交叉连接；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（STM32 跨系列）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（STM32 跨系列）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.8–3.6V（低功耗系列 1.65V 起）；GPIO 5V 容忍按 FT 标注；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **BOOT0 / NRST**：复用/功能为启动选择 / 复位（低有效）；电气与使用约束：BOOT0 通过 10k 下拉到 GND 从主 Flash 启动；NRST 10k 上拉 + 100nF 到地；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA4**（GPIOA_4 / SPI1_NSS / DAC_OUT1（部分型号）/ ADC1_IN4）：SPI 片选或 DAC；DAC 缓冲输出带载能力有限；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB0** 支持 GPIOB_0 / TIM3_CH3 / ADC1_IN8 / SPI1_NSS（部分）；边界条件：PWM/ADC 复用；不同系列 AF 编号不同；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA1 | GPIOA_1 / ADC1_IN1 / TIM2_CH2 / USART2_RTS | 模拟/定时器复用；外接 5V 前查数据手册 FT 列；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（STM32 跨系列） | Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| PC13 | 板载 LED（BluePill/最小系统板）/ RTC_TAMP / GPIO | BluePill LED 低电平点亮；PC13 驱动能力有限（约 3mA）；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（STM32 跨系列） | 1.8–3.6V（低功耗系列 1.65V 起）；GPIO 5V 容忍按 FT 标注 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（STM32 跨系列） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1；1.8–3.6V（低功耗系列 1.65V 起）；GPIO 5V 容忍按 FT 标注；按 ST STM32CubeMX v6.14.x User Manual UM1718 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（STM32 跨系列） | BOOT0 / PA13 SWDIO / PA14 SWCLK | 记录 STM32 跨系列下载/调试引脚、电平与工具链（STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 STM32 跨系列数据手册确认默认功能/上下拉后使用 |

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

把本表当作 STM32 跨系列的「PA1」检查单：硬件上先查 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：模拟/定时器复用；外接 5V 前查数据手册 FT 列；跨系列迁移先查目标系列 Pin Definitions 与 AFR/remap 差异。
- 边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F1 迁到 STM32L4/L4+ 时：先核对目标平台 Pin Definitions/设备树中与「PA1」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-stm32-cross-pinout-004](./r01-stm32-cross-pinout-004.md)

---

**上一篇**：[STM32 跨系列引脚映射速查表：PA1（STM32 F0/F1/F2/F3/F4/F7/G0](./r01-stm32-cross-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列引脚映射速查表：下载与调试接口（STM32 跨系列）（STM32 F0/F1](./r01-stm32-cross-pinout-003.md)
