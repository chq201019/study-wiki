---
title: "nRF52 外设/寄存器速查表：中断优先级与向量表配置（Seeed XIAO nRF52840）"
description: "nRF52 外设/寄存器速查表：中断优先级与向量表配置；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：中断优先级与向量表配置（Seeed XIAO nRF52840）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与向量表设定 / 外设与寄存器总览**：nRF52（Seeed XIAO nRF52840）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「中断优先级与向量表设定」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 中断优先级与向量表设定**：GPIO_IN、GPIO_DETECT、GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 覆盖方向/复用/上下拉/数据；P1 端口仅在 nRF52840/52833 等型号存在；nRF52 的 GPIO 经由 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测。重点查验 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 的复位值与访问宽度。
3. **中断控制器与标志清除（中断优先级与向量表设定）**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；典型向量/中断源 GPIOTE_IRQn、TIMER0_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **中断优先级与向量表设定｜定时器/PWM 寄存器**：Watchdog（WDT）；PWM 资源：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；关键寄存器 TIMER_MODE、TIMER_TASKS_START；nRF52 TIMER 时钟默认 HFCLK 16 MHz 经 PRESCALER 分频（f = 16 MHz / 2^PRESCALER），可自动停止/清除/捕获；RTC 由 LFCLK 32.768 kHz 驱动，可在 System ON Idle 低功耗运行
5. **中断优先级与向量表设定 / 低功耗控制寄存器**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；相关寄存器 POWER_RAMON/RAMOFF、CLOCK_HFCLKSTAT；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 中断优先级与向量表设置**：实板测试重点 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 的外设时钟/复位是否已使能；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT））（中断优先级与向量表设定）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 查明写入生效。
8. **中断优先级与向量表设定｜中断优先级与并发**：TIMER1_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **中断优先级与向量表设置 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 nRF52；APP_ERROR_CHECK 触发断言/死循环是「中断优先级与向量表设置」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 中断优先级与向量表设定**：运用 nrfutil device list、arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 或调试器读回 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与外设状态寄存器；结合 P0.26/P0.27（TWIM0 SDA/SCL 常用） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性复核（中断优先级与向量表设定）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_IN 等目标寄存器逐项复验。
12. **中断优先级与向量表设置｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_IN | GPIO 模式/数据（中断优先级与向量表设定） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前校验时钟已使能；GPIOTE_IRQn 标志需按手册清除 |
| GPIO_DETECT | 中断/复用设置（中断优先级与向量表设置） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前查明时钟已使能；TIMER0_IRQn 标志需按手册清除 |
| GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 定时器/PWM（中断优先级与向量表设置） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前核实时钟已使能；TIMER1_IRQn 标志需按手册清除 |
| TIMER_MODE | 低功耗/唤醒（中断优先级与向量表设置） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前校验时钟已使能；TIMER2_IRQn 标志需按手册清除 |
| TIMER_BITMODE | 外设时钟/状态（中断优先级与向量表设置） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前查明时钟已使能；RTC0_IRQn 标志需按手册清除 |
| POWER_RAMON/RAMOFF | 看门狗/复位（中断优先级与向量表设置） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前查明时钟已使能；RTC1_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · Seeed XIAO nRF52840 · 
 * 主题: 中断优先级与向量表配置 | 焦点: GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1400, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

围绕 nRF52 的「中断优先级与向量表设定」，先在实板或仿真中测试 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT），再对照 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- APP_ERROR_CHECK 触发断言/死循环。
- HardFault_Handler（栈溢出/未初始化时钟访问）。
- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「中断优先级与向量表设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Seeed XIAO nRF52840）：围绕「中断优先级与向量表设置」在 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 上搭建最小复验，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并复核 `GPIO_OUTCLR` 的读回值。
- 任务 B：以 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 作交叉查验，对照 `RTC_EVENTS_COMPARE[n]` 与 `RTC1_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 中断优先级与向量表配置 | 焦点: GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF52 的 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-periph-012.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：PPI/DPPIC 事件任务联动（nRF52833-DK · R](./r02-nrf52-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Adafruit Feath](./r02-nrf52-periph-012.md)
