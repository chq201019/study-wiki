---
title: "nRF52 引脚映射速查表：启动/Strapping 与复位引脚（Adafruit Feather nRF52840）"
description: "nRF52 引脚映射速查表：启动/Strapping 与复位引脚；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/gpio"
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

# nRF52 引脚映射速查表：启动/Strapping 与复位引脚（Adafruit Feather nRF52840）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：nRF52 适用 Adafruit Feather nRF52840；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；GPIO 寄存器按端口 0/1 组织；P0.00–P0.31 + P1.00–P1.15（nRF52840，共 48 GPIO；P0.18 可作 RESET 设置）。本篇聚焦「启动/Strapping 与复位引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：GPIO_OUTSET、GPIO_OUTCLR 决定引脚方向与复用；nRF52 的 GPIO 经由 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道。本篇焦点资源为 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭），需与 P0.13–P0.16（LED/按键/DK 外设） 一并查验是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；定时器资源：Watchdog（WDT）；PWM 资源：nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或使用 I2S/PDM 等。常用向量/通道参考 GPIOTE_IRQn、TIMER0_IRQn，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；重点引脚（含复位/启动相关）P0.17–P0.20（P0.18 RESET 复用）、P0.22–P0.27（SPI/I2C/TWIM 常用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 的输入阈值/输出电流/上下拉设定；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定；P1 端口仅在 nRF52840/52833 等型号存在；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；P0.26/P0.27（TWIM0 SDA/SCL 常用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设定。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.13–P0.16（LED/按键/DK 外设） 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：低功耗唤醒按键（SENSE + System OFF）、继电器模块（P0.17 + 三极管）、按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：CONSTLAT/DCDC 设定；低功耗唤醒引脚需来自 CLOCK_LFCLKSRC/LFCLKSTAT 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（Adafruit Feather nRF52840、nRF52840-DK）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | P0.11（按钮/普通 IO 常用） | 焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 按本表 Pin Definitions 查验复用/电平；GPIOTE_IRQn（Adafruit Feather nRF52840） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | P0.13–P0.16（LED/按键/DK 外设） | 焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 按本表 Pin Definitions 查验复用/电平；P0.22–P0.27（SPI/I2C/TWIM 常用）（Adafruit Feather nRF52840） |
| 复用通信（启动/Strapping 与复位引脚） | P0.17–P0.20（P0.18 RESET 复用） | 焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 按本表 Pin Definitions 查验复用/电平；TIMER1_IRQn（Adafruit Feather nRF52840） |
| 电源/复位（启动/Strapping 与复位引脚） | P0.22–P0.27（SPI/I2C/TWIM 常用） | 焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 按本表 Pin Definitions 复核复用/电平；SWDIO/SWCLK（调试专用，固定引脚）（Adafruit Feather nRF52840） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | 焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 按本篇 Pin Definitions 复核复用/电平；RTC0_IRQn（Adafruit Feather nRF52840） |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · 
 * 主题: 启动/Strapping 与复位引脚 | 焦点: P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 11, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 11, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

阅读本页后可直接按 Adafruit Feather nRF52840 的「启动/Strapping 与复位引脚」查验清单比对 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 P0.13–P0.16（LED/按键/DK 外设），以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- 设置边界：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 P0.13–P0.16（LED/按键/DK 外设） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Adafruit Feather nRF52840）：围绕「启动/Strapping 与复位引脚」在 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `GPIO_OUT` 的读回值。
- 任务 B：以 P0.13–P0.16（LED/按键/DK 外设） 作交叉排查，对照 `RTC_EVENTS_COMPARE[n]` 与 `RTC1_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 启动/Strapping 与复位引脚 | 焦点: P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-pinout-007.md)

---

**上一篇**：[nRF52 引脚映射速查表：低功耗唤醒引脚（Seeed XIAO nRF52840 ·](./r02-nrf52-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：ADC/模拟输入与参考电压（nRF52840-DK](./r02-nrf52-pinout-007.md)
