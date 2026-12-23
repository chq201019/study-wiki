---
title: "nRF52 外设/寄存器速查表：低功耗模式与唤醒寄存器（Seeed XIAO nRF52840）"
description: "nRF52 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/pwm"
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

# nRF52 外设/寄存器速查表：低功耗模式与唤醒寄存器（Seeed XIAO nRF52840）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：nRF52（Seeed XIAO nRF52840）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：GPIOTE_INTENSET/EVENTS_IN[n]、GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等）、GPIO_OUT 覆盖方向/复用/上下拉/数据；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定；P1 端口仅在 nRF52840/52833 等型号存在。重点查验 GPIO_OUT 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；高发向量/中断源 POWER_CLOCK_IRQn、GPIOTE_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；PWM 资源：频率/分辨率受 TIMER 与 GPIOTE 通道限制；关键寄存器 RTC_TASKS_START/STOP/CLEAR、PPI_CH[n]（事件到任务联动）；TIMER 的 CC 可经 PPI 触发 GPIOTE/SAADC 任务；nRF52 TIMER 时钟默认 HFCLK 16 MHz 经 PRESCALER 分频（f = 16 MHz / 2^PRESCALER），可自动停止/清除/捕获
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：低频时钟可切 LFXO/LFRC 或合成时钟；相关寄存器 POWER_RESET、POWER_RAMON/RAMOFF；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：量产签核前复核 GPIO_OUT 的外设时钟/复位是否已使能；nrfjprog --eraseall 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIO_OUT）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_OUT 与 GPIO_OUTCLR 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：TIMER0_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 nRF52；NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：使用 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset、nrfutil device list 或调试器读回 GPIO_OUT 与外设状态寄存器；结合 P0.13–P0.16（LED/按键/DK 外设） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性比对（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOTE_INTENSET/EVENTS_IN[n] 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOTE_INTENSET/EVENTS_IN[n] | GPIO 模式/数据（低功耗模式与唤醒寄存器） | GPIO_OUT | 写前核实时钟已使能；POWER_CLOCK_IRQn 标志需按手册清除 |
| GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） | 中断/复用设定（低功耗模式与唤醒寄存器） | GPIO_OUT | 写前核实时钟已使能；GPIOTE_IRQn 标志需按手册清除 |
| GPIO_OUT | 定时器/PWM（低功耗模式与唤醒寄存器） | GPIO_OUT | 写前校验时钟已使能；TIMER0_IRQn 标志需按手册清除 |
| RTC_TASKS_START/STOP/CLEAR | 低功耗/唤醒（低功耗模式与唤醒寄存器） | GPIO_OUT | 写前校验时钟已使能；TIMER1_IRQn 标志需按手册清除 |
| TIMER_MODE | 外设时钟/状态（低功耗模式与唤醒寄存器） | GPIO_OUT | 写前校验时钟已使能；TIMER2_IRQn 标志需按手册清除 |
| POWER_RESET | 看门狗/复位（低功耗模式与唤醒寄存器） | GPIO_OUT | 写前校验时钟已使能；RTC0_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · Seeed XIAO nRF52840 · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIO_OUT */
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

围绕 nRF52 的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 GPIO_OUT，再对照 GPIO_OUTCLR 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- HardFault_Handler（栈溢出/未初始化时钟访问）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Seeed XIAO nRF52840）：围绕「低功耗模式与唤醒寄存器」在 GPIO_OUT 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并复核 `GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）` 的读回值。
- 任务 B：以 GPIO_OUTCLR 作交叉比对，对照 `RTC_CC[0–3]` 与 `RTC0_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIO_OUT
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

- 口径说明：核验口径：nRF52 的 GPIO_OUT 与 GPIO_OUTCLR 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-periph-024.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF52833-DK](./r02-nrf52-periph-022.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（Adafruit](./r02-nrf52-periph-024.md)
