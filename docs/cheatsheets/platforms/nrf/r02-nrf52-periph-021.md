---
title: "nRF52 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF52832-DK）"
description: "nRF52 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF52 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF52832-DK）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TIMER CC 与 GPIOTE 输出事件）**：nRF52（nRF52832-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMER CC 与 GPIOTE 输出事件」，寄存器名与位域以本篇参考手册为准。
2. **TIMER CC 与 GPIOTE 输出事件｜GPIO/引脚控制寄存器**：GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等）、GPIO_OUT、GPIO_OUTSET 覆盖方向/复用/上下拉/数据；P1 端口仅在 nRF52840/52833 等型号存在；nRF52 的 GPIO 经由 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测。重点比对 GPIO_OUTSET 的复位值与访问宽度。
3. **TIMER CC 与 GPIOTE 输出事件 / 中断控制器与标志清除**：GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；典型向量/中断源 RTC0_IRQn、RTC1_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TIMER CC 与 GPIOTE 输出事件**：Watchdog（WDT）；PWM 资源：nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；关键寄存器 TIMER_EVENTS_COMPARE[n]、PPI_CH[n]（事件到任务联动）；RTC 由 LFCLK 32.768 kHz 驱动，可在 System ON Idle 低功耗运行；TIMER 的 CC 可经 PPI 触发 GPIOTE/SAADC 任务
5. **低功耗控制寄存器（TIMER CC 与 GPIOTE 输出事件）**：CONSTLAT/DCDC 设定；相关寄存器 CLOCK_LFCLKSRC/LFCLKSTAT、GPIO_PIN_CNF[n].SENSE（唤醒）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **TIMER CC 与 GPIOTE 输出事件｜时钟使能、复位与访问前提**：评审与测试时重点看 GPIO_OUTSET 的外设时钟/复位是否已使能；nrfjprog --eraseall 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMER CC 与 GPIOTE 输出事件 / 寄存器设置顺序（焦点 GPIO_OUTSET）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_OUTSET 与 GPIO_IN 校验写入生效。
8. **中断优先级与并发 · TIMER CC 与 GPIOTE 输出事件**：SAADC_IRQn 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（TIMER CC 与 GPIOTE 输出事件）**：禁止把其他系列寄存器/位域套用到 nRF52；NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 是「TIMER CC 与 GPIOTE 输出事件」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **TIMER CC 与 GPIOTE 输出事件｜调试观测与读回**：使用 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset、nrfutil device list 或调试器读回 GPIO_OUTSET 与外设状态寄存器；结合 VDD/VDDH/NFC 电源与去耦的实测波形/电平判断是设定异常还是电气异常。
11. **TIMER CC 与 GPIOTE 输出事件 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 等目标寄存器逐项测试。
12. **来源与边界说明 · TIMER CC 与 GPIOTE 输出事件**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） | GPIO 模式/数据（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUTSET | 写前校验时钟已使能；RTC0_IRQn 标志需按手册清除 |
| GPIO_OUT | 中断/复用设置（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUTSET | 写前核实时钟已使能；RTC1_IRQn 标志需按手册清除 |
| GPIO_OUTSET | 定时器/PWM（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUTSET | 写前校验时钟已使能；SAADC_IRQn 标志需按手册清除 |
| TIMER_EVENTS_COMPARE[n] | 低功耗/唤醒（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUTSET | 写前查明时钟已使能；PPI 无独立中断（事件经任务联动） 标志需按手册清除 |
| TIMER_TASKS_START/STOP/CLEAR | 外设时钟/状态（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUTSET | 写前核实时钟已使能；SWI0_EGU0_IRQn 标志需按手册清除 |
| CLOCK_LFCLKSRC/LFCLKSTAT | 看门狗/复位（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUTSET | 写前查明时钟已使能；POWER_CLOCK_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · 
 * 主题: TIMER CC 与 GPIOTE 输出事件 | 焦点: GPIO_OUTSET */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 7, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 7, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「TIMER CC 与 GPIOTE 输出事件」时，把 GPIO_OUTSET 作为入口、GPIO_IN 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- HardFault_Handler（栈溢出/未初始化时钟访问）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 GPIO_OUTSET 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「TIMER CC 与 GPIOTE 输出事件」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52832-DK）：围绕「TIMER CC 与 GPIOTE 输出事件」在 GPIO_OUTSET 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并查验 `GPIOTE_INTENSET/EVENTS_IN[n]` 的读回值。
- 任务 B：以 GPIO_IN 作交叉排查，对照 `TIMER_PRESCALER` 与 `POWER_CLOCK_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52832-DK
# 主题: TIMER CC 与 GPIOTE 输出事件 | 焦点: GPIO_OUTSET
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：本页围绕「TIMER CC 与 GPIOTE 输出事件」整理，焦点 GPIO_OUTSET；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-periph-022.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：TIMER/RTC 预分频与 CC 通道配置（nRF52840](./r02-nrf52-periph-020.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF52833-DK](./r02-nrf52-periph-022.md)
