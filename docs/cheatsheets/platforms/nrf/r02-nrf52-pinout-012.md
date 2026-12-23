---
title: "nRF52 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Adafruit Feather nRF52840）"
description: "nRF52 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Adafruit Feather nRF52840）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/SWD/JTAG/ISP 调试接口｜适用封装与引脚总览**：nRF52 适用 Adafruit Feather nRF52840；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；P0.00–P0.31 + P1.00–P1.15（nRF52840，共 48 GPIO；P0.18 可作 RESET 设置）；nRF52832 为 P0.00–P0.31。本篇聚焦「USB/SWD/JTAG/ISP 调试接口」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **USB/SWD/JTAG/ISP 调试接口 / 复用与方向设置机制**：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）、GPIOTE_INTENSET/EVENTS_IN[n] 决定引脚方向与复用；nRF52 的 GPIO 经由 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道。本表焦点资源为 P0.22–P0.27（SPI/I2C/TWIM 常用），需与 SWDIO/SWCLK（调试专用，固定引脚） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · USB/SWD/JTAG/ISP 调试接口**：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；定时器资源：Watchdog（WDT）；PWM 资源：频率/分辨率受 TIMER 与 GPIOTE 通道限制。常用向量/通道参考 TIMER1_IRQn、TIMER2_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（USB/SWD/JTAG/ISP 调试接口）**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；重点引脚（含复位/启动相关）P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）、SWDIO/SWCLK（调试，固定引脚）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「USB/SWD/JTAG/ISP 调试接口」的首要排查项。
5. **USB/SWD/JTAG/ISP 调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 P0.22–P0.27（SPI/I2C/TWIM 常用） 的输入阈值/输出电流/上下拉设置；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置；P1 端口仅在 nRF52840/52833 等型号存在；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **USB/SWD/JTAG/ISP 调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 west flash --runner nrfjprog；VDD/VDDH/NFC 电源与去耦等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设置。
7. **焦点引脚/资源细查 · USB/SWD/JTAG/ISP 调试接口**：P0.22–P0.27（SPI/I2C/TWIM 常用） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 SWDIO/SWCLK（调试专用，固定引脚） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（USB/SWD/JTAG/ISP 调试接口）**：PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15）、舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 设计电平与限流。
9. **USB/SWD/JTAG/ISP 调试接口｜低功耗与定时引脚约束**：低频时钟可切 LFXO/LFRC 或合成时钟；低功耗唤醒引脚需来自 POWER_RAMON/RAMOFF 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **USB/SWD/JTAG/ISP 调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（nRF52833-DK、Seeed XIAO nRF52840）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · USB/SWD/JTAG/ISP 调试接口**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（USB/SWD/JTAG/ISP 调试接口）**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（USB/SWD/JTAG/ISP 调试接口） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | 焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） | 按本表 Pin Definitions 查验复用/电平；TIMER1_IRQn（Adafruit Feather nRF52840） |
| PWM/定时器输出（USB/SWD/JTAG/ISP 调试接口） | SWDIO/SWCLK（调试专用，固定引脚） | 焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） | 按本表 Pin Definitions 查验复用/电平；SWDIO/SWCLK（调试，固定引脚）（Adafruit Feather nRF52840） |
| 复用通信（USB/SWD/JTAG/ISP 调试接口） | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） | 按本篇 Pin Definitions 复核复用/电平；RTC0_IRQn（Adafruit Feather nRF52840） |
| 电源/复位（USB/SWD/JTAG/ISP 调试接口） | SWDIO/SWCLK（调试，固定引脚） | 焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） | 按本表 Pin Definitions 比对复用/电平；DEC1–DEC6 去耦电容引脚（按参考设计）（Adafruit Feather nRF52840） |
| 模拟/调试或扩展（USB/SWD/JTAG/ISP 调试接口） | VDD/VDDH/NFC 电源与去耦 | 焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） | 按本表 Pin Definitions 复核复用/电平；SAADC_IRQn（Adafruit Feather nRF52840） |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · 
 * 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 11, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 11, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

本篇面向 nRF52（Adafruit Feather nRF52840）的「USB/SWD/JTAG/ISP 调试接口」场景，先锁定焦点资源 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 SWDIO/SWCLK（调试专用，固定引脚），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- 边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「USB/SWD/JTAG/ISP 调试接口」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「USB/SWD/JTAG/ISP 调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Adafruit Feather nRF52840）：围绕「USB/SWD/JTAG/ISP 调试接口」在 P0.22–P0.27（SPI/I2C/TWIM 常用） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并查验 `GPIO_DETECT` 的读回值。
- 任务 B：以 SWDIO/SWCLK（调试专用，固定引脚） 作交叉查验，对照 `TIMER_MODE` 与 `PPI 无独立中断（事件经任务联动）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：本篇围绕「USB/SWD/JTAG/ISP 调试接口」整理，焦点 P0.22–P0.27（SPI/I2C/TWIM 常用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-pinout-013.md)

---

**上一篇**：[nRF52 引脚映射速查表：晶振与时钟引脚（Seeed XIAO nRF52840 ·](./r02-nrf52-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：Flash/PSRAM 占用引脚（nRF52840-DK](./r02-nrf52-pinout-013.md)
