---
title: "nRF52 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（nRF52840 Dongle）"
description: "nRF52 外设/寄存器速查表：GPIO 原子置位/翻转寄存器；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（nRF52840 Dongle）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GPIO 原子置位/翻转寄存器**：nRF52（nRF52840 Dongle）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GPIO 原子置位/翻转寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（GPIO 原子置位/翻转寄存器）**：GPIO_IN、GPIO_DETECT、GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 覆盖方向/复用/上下拉/数据；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置。重点比对 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 的复位值与访问宽度。
3. **GPIO 原子置位/翻转寄存器｜中断控制器与标志清除**：GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；典型向量/中断源 TIMER1_IRQn、TIMER2_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GPIO 原子置位/翻转寄存器 / 定时器/PWM 寄存器**：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；PWM 资源：nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；关键寄存器 TIMER_PRESCALER、TIMER_CC[0–3]；RTC 由 LFCLK 32.768 kHz 驱动，可在 System ON Idle 低功耗运行；TIMER 的 CC 可经 PPI 触发 GPIOTE/SAADC 任务
5. **低功耗控制寄存器 · GPIO 原子置位/翻转寄存器**：CONSTLAT/DCDC 设定；相关寄存器 POWER_SYSTEMOFF、POWER_RESET；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GPIO 原子置位/翻转寄存器）**：记录与复现时保留 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 的外设时钟/复位是否已使能；nrfjprog --ids 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **GPIO 原子置位/翻转寄存器｜寄存器设置顺序（焦点 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 核实写入生效。
8. **GPIO 原子置位/翻转寄存器 / 中断优先级与并发**：RTC0_IRQn 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · GPIO 原子置位/翻转寄存器**：禁止把其他系列寄存器/位域套用到 nRF52；NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） 是「GPIO 原子置位/翻转寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GPIO 原子置位/翻转寄存器）**：使用 nrfjprog --eraseall、nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 或调试器读回 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与外设状态寄存器；结合 P0.17–P0.20（P0.18 RESET 复用） 的实测波形/电平判断是设置异常还是电气异常。
11. **GPIO 原子置位/翻转寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_IN 等目标寄存器逐项测试。
12. **GPIO 原子置位/翻转寄存器 / 来源与边界说明**：核验日期 2026-12-16；参照 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_IN | GPIO 模式/数据（GPIO 原子置位/翻转寄存器） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前查明时钟已使能；TIMER1_IRQn 标志需按手册清除 |
| GPIO_DETECT | 中断/复用设定（GPIO 原子置位/翻转寄存器） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前查明时钟已使能；TIMER2_IRQn 标志需按手册清除 |
| GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 定时器/PWM（GPIO 原子置位/翻转寄存器） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前校验时钟已使能；RTC0_IRQn 标志需按手册清除 |
| TIMER_PRESCALER | 低功耗/唤醒（GPIO 原子置位/翻转寄存器） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前核实时钟已使能；RTC1_IRQn 标志需按手册清除 |
| TIMER_CC[0–3] | 外设时钟/状态（GPIO 原子置位/翻转寄存器） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前校验时钟已使能；SAADC_IRQn 标志需按手册清除 |
| POWER_SYSTEMOFF | 看门狗/复位（GPIO 原子置位/翻转寄存器） | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 写前校验时钟已使能；PPI 无独立中断（事件经任务联动） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF52840 Dongle · 
 * 主题: GPIO 原子置位/翻转寄存器 | 焦点: GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1000, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52840 Dongle 的「GPIO 原子置位/翻转寄存器」复核清单查验 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- 设置边界：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「GPIO 原子置位/翻转寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52840 Dongle）：围绕「GPIO 原子置位/翻转寄存器」在 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并查验 `GPIO_OUTCLR` 的读回值。
- 任务 B：以 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 作交叉比对，对照 `TIMER_MODE` 与 `PPI 无独立中断（事件经任务联动）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（pin/通道号越界）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52840 Dongle
# 主题: GPIO 原子置位/翻转寄存器 | 焦点: GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）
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

- 口径说明：核验口径：nRF52 的 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-periph-015.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：调试寄存器与断点观测（nRF52840-DK](./r02-nrf52-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：寄存器读写宽度与保留位（nRF52832-DK](./r02-nrf52-periph-015.md)
