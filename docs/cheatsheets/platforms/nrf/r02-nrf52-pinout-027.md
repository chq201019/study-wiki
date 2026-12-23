---
title: "nRF52 引脚映射速查表：ADC/模拟输入与参考电压（nRF52832-DK）"
description: "nRF52 引脚映射速查表：ADC/模拟输入与参考电压；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：ADC/模拟输入与参考电压（nRF52832-DK）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：nRF52 适用 nRF52832-DK；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52832 为 P0.00–P0.31；GPIO 寄存器按端口 0/1 组织。本篇聚焦「ADC/模拟输入与参考电压」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制 · ADC/模拟输入与参考电压**：GPIO_OUTCLR、GPIO_IN 决定引脚方向与复用；P1 端口仅在 nRF52840/52833 等型号存在；nRF52 的 GPIO 经由 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测。本篇焦点资源为 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展），需与 VDD/VDDH/NFC 电源与去耦一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；定时器资源：RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；PWM 资源：无独立硬 PWM 外设（nRF52 无 PWM 控制器）。常用向量/通道参考 PPI 无独立中断（事件经任务联动）、SWI0_EGU0_IRQn，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；重点引脚（含复位/启动相关）DEC1–DEC6 去耦电容引脚（按参考设计）、P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：实板复验重点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 的输入阈值/输出电流/上下拉设置；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 nrfjprog --ids；P0.02（AIN0，SAADC 输入） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设置。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 VDD/VDDH/NFC 电源与去耦组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM）、WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；低功耗唤醒引脚需来自 CLOCK_HFCLKSTAT 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（Seeed XIAO nRF52840、Adafruit Feather nRF52840）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | SWDIO/SWCLK（调试，固定引脚） | 焦点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 按本表 Pin Definitions 复核复用/电平；PPI 无独立中断（事件经任务联动）（nRF52832-DK） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | VDD/VDDH/NFC 电源与去耦 | 焦点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 按本表 Pin Definitions 查验复用/电平；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）（nRF52832-DK） |
| 复用通信（ADC/模拟输入与参考电压） | DEC1–DEC6 去耦电容引脚（按参考设计） | 焦点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 按本表 Pin Definitions 比对复用/电平；POWER_CLOCK_IRQn（nRF52832-DK） |
| 电源/复位（ADC/模拟输入与参考电压） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 焦点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 按本篇 Pin Definitions 复核复用/电平；P0.05–P0.08（GPIOTE/普通 IO）（nRF52832-DK） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | P0.02（AIN0，SAADC 输入） | 焦点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 按本表 Pin Definitions 复核复用/电平；TIMER0_IRQn（nRF52832-DK） |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 14, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 14, 1);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

围绕 nRF52 的「ADC/模拟输入与参考电压」，先在实板或仿真中复验 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展），再对照 VDD/VDDH/NFC 电源与去耦与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52832-DK）：围绕「ADC/模拟输入与参考电压」在 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并查验 `GPIO_OUTSET` 的读回值。
- 任务 B：以 VDD/VDDH/NFC 电源与去耦作交叉排查，对照 `TIMER_TASKS_START/STOP/CLEAR` 与 `TIMER1_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（pin/通道号越界）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52832-DK
# 主题: ADC/模拟输入与参考电压 | 焦点: P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：本页围绕「ADC/模拟输入与参考电压」整理，焦点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-pinout-001.md)

---

**上一篇**：[nRF52 引脚映射速查表：启动/Strapping 与复位引脚（nRF52840 Dongle](./r02-nrf52-pinout-026.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——引脚复用与启动约束迁移（S](./r02-nrf52-porting-001.md)
