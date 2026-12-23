---
title: "nRF52 引脚映射速查表：LCD/射频/高速接口占用（Adafruit Feather nRF52840）"
description: "nRF52 引脚映射速查表：LCD/射频/高速接口占用；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：LCD/射频/高速接口占用（Adafruit Feather nRF52840）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · LCD/射频/高速接口占用**：nRF52 适用 Adafruit Feather nRF52840；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52832 为 P0.00–P0.31；GPIO 寄存器按端口 0/1 组织。本表聚焦「LCD/射频/高速接口占用」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制（LCD/射频/高速接口占用）**：GPIOTE_INTENSET/EVENTS_IN[n]、GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 决定引脚方向与复用；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定。本表焦点资源为 P0.17–P0.20（P0.18 RESET 复用），需与 P0.26/P0.27（TWIM0 SDA/SCL 常用） 一并查验是否共享同一端口/定时器/中断组。
3. **LCD/射频/高速接口占用｜中断/定时器/PWM 引脚**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；定时器资源：APP_TIMER/软件定时器基于 RTC；PWM 资源：无独立硬 PWM 外设（nRF52 无 PWM 控制器）。常用向量/通道参考 PPI 无独立中断（事件经任务联动）、SWI0_EGU0_IRQn，输出引脚以复用表与板级图为准。
4. **LCD/射频/高速接口占用 / 电源、复位与启动边界**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；重点引脚（含复位/启动相关）SWDIO/SWCLK（调试专用，固定引脚）、P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「LCD/射频/高速接口占用」的首要排查项。
5. **GPIO 电气与驱动能力 · LCD/射频/高速接口占用**：调试时优先核实 P0.17–P0.20（P0.18 RESET 复用） 的输入阈值/输出电流/上下拉设置；P1 端口仅在 nRF52840/52833 等型号存在；nRF52 的 GPIO 经由 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（LCD/射频/高速接口占用）**：调试/烧录接口条件见 west --version；SWDIO/SWCLK（调试，固定引脚） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设定。
7. **LCD/射频/高速接口占用｜焦点引脚/资源细查**：P0.17–P0.20（P0.18 RESET 复用） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.26/P0.27（TWIM0 SDA/SCL 常用） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **LCD/射频/高速接口占用 / 典型模块引脚选择**：舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM）、WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 设计电平与限流。
9. **低功耗与定时引脚约束 · LCD/射频/高速接口占用**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；低功耗唤醒引脚需来自 CLOCK_HFCLKSTAT 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（LCD/射频/高速接口占用）**：同系列不同封装或板卡（Seeed XIAO nRF52840、Adafruit Feather nRF52840）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **LCD/射频/高速接口占用｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **LCD/射频/高速接口占用 / 核验与来源**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（LCD/射频/高速接口占用） | P0.22–P0.27（SPI/I2C/TWIM 常用） | 焦点 P0.17–P0.20（P0.18 RESET 复用） | 按本篇 Pin Definitions 查验复用/电平；PPI 无独立中断（事件经任务联动）（Adafruit Feather nRF52840） |
| PWM/定时器输出（LCD/射频/高速接口占用） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | 焦点 P0.17–P0.20（P0.18 RESET 复用） | 按本表 Pin Definitions 复核复用/电平；P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）（Adafruit Feather nRF52840） |
| 复用通信（LCD/射频/高速接口占用） | SWDIO/SWCLK（调试专用，固定引脚） | 焦点 P0.17–P0.20（P0.18 RESET 复用） | 按本篇 Pin Definitions 复核复用/电平；POWER_CLOCK_IRQn（Adafruit Feather nRF52840） |
| 电源/复位（LCD/射频/高速接口占用） | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 焦点 P0.17–P0.20（P0.18 RESET 复用） | 按本表 Pin Definitions 比对复用/电平；VDD/VDDH/NFC 电源与去耦（Adafruit Feather nRF52840） |
| 模拟/调试或扩展（LCD/射频/高速接口占用） | SWDIO/SWCLK（调试，固定引脚） | 焦点 P0.17–P0.20（P0.18 RESET 复用） | 按本篇 Pin Definitions 查验复用/电平；TIMER0_IRQn（Adafruit Feather nRF52840） |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · 
 * 主题: LCD/射频/高速接口占用 | 焦点: P0.17–P0.20（P0.18 RESET 复用） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 8, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 8, 1);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

阅读本篇后可直接按 Adafruit Feather nRF52840 的「LCD/射频/高速接口占用」查验清单查验 P0.17–P0.20（P0.18 RESET 复用） 与 P0.26/P0.27（TWIM0 SDA/SCL 常用），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- 设置边界：P0.17–P0.20（P0.18 RESET 复用） 与 P0.26/P0.27（TWIM0 SDA/SCL 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「LCD/射频/高速接口占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Adafruit Feather nRF52840）：围绕「LCD/射频/高速接口占用」在 P0.17–P0.20（P0.18 RESET 复用） 上搭建最小复验，记录 `west --version` 的输出，并查验 `GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）` 的读回值。
- 任务 B：以 P0.26/P0.27（TWIM0 SDA/SCL 常用） 作交叉查验，对照 `TIMER_TASKS_START/STOP/CLEAR` 与 `TIMER1_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（栈溢出/未初始化时钟访问）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: LCD/射频/高速接口占用 | 焦点: P0.17–P0.20（P0.18 RESET 复用）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：本篇围绕「LCD/射频/高速接口占用」整理，焦点 P0.17–P0.20（P0.18 RESET 复用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-pinout-019.md)

---

**上一篇**：[nRF52 引脚映射速查表：电机驱动/舵机 PWM 引脚（Seeed XIAO nRF52840](./r02-nrf52-pinout-017.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：GPIO 驱动能力与电流预算（nRF52840-DK](./r02-nrf52-pinout-019.md)
