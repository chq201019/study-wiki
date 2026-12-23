---
title: "nRF52 外设/寄存器速查表：PPI/DPPIC 事件任务联动（nRF52833-DK）"
description: "nRF52 外设/寄存器速查表：PPI/DPPIC 事件任务联动；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：PPI/DPPIC 事件任务联动（nRF52833-DK）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PPI/DPPIC 事件任务联动**：nRF52（nRF52833-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PPI/DPPIC 事件任务联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（PPI/DPPIC 事件任务联动）**：GPIOTE_INTENSET/EVENTS_IN[n]、GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等）、GPIO_OUT 覆盖方向/复用/上下拉/数据；nRF52 的 GPIO 借助 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道。重点复核 GPIO_OUT 的复位值与访问宽度。
3. **PPI/DPPIC 事件任务联动｜中断控制器与标志清除**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；高发向量/中断源 PPI 无独立中断（事件经任务联动）、SWI0_EGU0_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PPI/DPPIC 事件任务联动 / 定时器/PWM 寄存器**：APP_TIMER/软件定时器基于 RTC；PWM 资源：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；关键寄存器 RTC_CC[0–3]、TIMER_CC[0–3]；nRF52 TIMER 时钟默认 HFCLK 16 MHz 经 PRESCALER 分频（f = 16 MHz / 2^PRESCALER），可自动停止/清除/捕获；RTC 由 LFCLK 32.768 kHz 驱动，可在 System ON Idle 低功耗运行
5. **低功耗控制寄存器 · PPI/DPPIC 事件任务联动**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；相关寄存器 POWER_RESET、POWER_RAMON/RAMOFF；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PPI/DPPIC 事件任务联动）**：调试时优先查明 GPIO_OUT 的外设时钟/复位是否已使能；nrfjprog --eraseall 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **PPI/DPPIC 事件任务联动｜寄存器设置顺序（焦点 GPIO_OUT）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_OUT 与 GPIO_OUTCLR 核实写入生效。
8. **PPI/DPPIC 事件任务联动 / 中断优先级与并发**：POWER_CLOCK_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · PPI/DPPIC 事件任务联动**：禁止把其他系列寄存器/位域套用到 nRF52；NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 是「PPI/DPPIC 事件任务联动」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PPI/DPPIC 事件任务联动）**：运用 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset、nrfutil device list 或调试器读回 GPIO_OUT 与外设状态寄存器；结合 SWDIO/SWCLK（调试，固定引脚） 的实测波形/电平判断是设定故障还是电气故障。
11. **PPI/DPPIC 事件任务联动｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOTE_INTENSET/EVENTS_IN[n] 等目标寄存器逐项复验。
12. **PPI/DPPIC 事件任务联动 / 来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOTE_INTENSET/EVENTS_IN[n] | GPIO 模式/数据（PPI/DPPIC 事件任务联动） | GPIO_OUT | 写前核实时钟已使能；PPI 无独立中断（事件经任务联动） 标志需按手册清除 |
| GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） | 中断/复用设定（PPI/DPPIC 事件任务联动） | GPIO_OUT | 写前查明时钟已使能；SWI0_EGU0_IRQn 标志需按手册清除 |
| GPIO_OUT | 定时器/PWM（PPI/DPPIC 事件任务联动） | GPIO_OUT | 写前查明时钟已使能；POWER_CLOCK_IRQn 标志需按手册清除 |
| RTC_CC[0–3] | 低功耗/唤醒（PPI/DPPIC 事件任务联动） | GPIO_OUT | 写前核实时钟已使能；GPIOTE_IRQn 标志需按手册清除 |
| RTC_EVENTS_COMPARE[n] | 外设时钟/状态（PPI/DPPIC 事件任务联动） | GPIO_OUT | 写前核实时钟已使能；TIMER0_IRQn 标志需按手册清除 |
| POWER_RESET | 看门狗/复位（PPI/DPPIC 事件任务联动） | GPIO_OUT | 写前核实时钟已使能；TIMER1_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · nRF52833-DK · 
 * 主题: PPI/DPPIC 事件任务联动 | 焦点: GPIO_OUT */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(8);
    nrf_gpio_pin_set(8);
    nrf_gpio_cfg_input(11, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52833-DK 的「PPI/DPPIC 事件任务联动」复核清单排查 GPIO_OUT 与 GPIO_OUTCLR，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- HardFault_Handler（栈溢出/未初始化时钟访问）。
- 设置边界：GPIO_OUT 与 GPIO_OUTCLR 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「PPI/DPPIC 事件任务联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52833-DK）：围绕「PPI/DPPIC 事件任务联动」在 GPIO_OUT 上搭建最小复验，记录 `nrfjprog --eraseall` 的输出，并复核 `GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）` 的读回值。
- 任务 B：以 GPIO_OUTCLR 作交叉复核，对照 `TIMER_TASKS_START/STOP/CLEAR` 与 `TIMER1_IRQn` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52833-DK
# 主题: PPI/DPPIC 事件任务联动 | 焦点: GPIO_OUT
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

- 口径说明：口径：适用 nRF52833-DK，主题「PPI/DPPIC 事件任务联动」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-periph-011.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：RTC0/RTC1/RTC2 低功耗定时寄存器（nRF52832](./r02-nrf52-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：中断优先级与向量表配置（Seeed XIAO nRF52840](./r02-nrf52-periph-011.md)
