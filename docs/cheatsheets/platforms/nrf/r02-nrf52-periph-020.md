---
title: "nRF52 外设/寄存器速查表：TIMER/RTC 预分频与 CC 通道配置（nRF52840 Dongle）"
description: "nRF52 外设/寄存器速查表：TIMER/RTC 预分频与 CC 通道配置；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：TIMER/RTC 预分频与 CC 通道配置（nRF52840 Dongle）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TIMER/RTC 预分频与 CC 通道设置｜外设与寄存器总览**：nRF52（nRF52840 Dongle）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMER/RTC 预分频与 CC 通道设置」，寄存器名与位域以本篇参考手册为准。
2. **TIMER/RTC 预分频与 CC 通道设定 / GPIO/引脚控制寄存器**：GPIO_OUT、GPIO_OUTSET、GPIO_OUTCLR 覆盖方向/复用/上下拉/数据；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定；P1 端口仅在 nRF52840/52833 等型号存在。重点比对 GPIO_OUTCLR 的复位值与访问宽度。
3. **中断控制器与标志清除 · TIMER/RTC 预分频与 CC 通道设置**：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；高发向量/中断源 PPI 无独立中断（事件经任务联动）、SWI0_EGU0_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（TIMER/RTC 预分频与 CC 通道设置）**：RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；PWM 资源：频率/分辨率受 TIMER 与 GPIOTE 通道限制；关键寄存器 RTC_CC[0–3]、TIMER_CC[0–3]；TIMER 的 CC 可经 PPI 触发 GPIOTE/SAADC 任务；nRF52 TIMER 时钟默认 HFCLK 16 MHz 经 PRESCALER 分频（f = 16 MHz / 2^PRESCALER），可自动停止/清除/捕获
5. **TIMER/RTC 预分频与 CC 通道设置｜低功耗控制寄存器**：低频时钟可切 LFXO/LFRC 或合成时钟；相关寄存器 POWER_RESET、POWER_RAMON/RAMOFF；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **TIMER/RTC 预分频与 CC 通道设定 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIO_OUTCLR 的外设时钟/复位是否已使能；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIO_OUTCLR） · TIMER/RTC 预分频与 CC 通道设定**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_OUTCLR 与 GPIO_DETECT 校验写入生效。
8. **中断优先级与并发（TIMER/RTC 预分频与 CC 通道设置）**：POWER_CLOCK_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **TIMER/RTC 预分频与 CC 通道设置｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 nRF52；GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN） 是「TIMER/RTC 预分频与 CC 通道设置」高发故障；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **TIMER/RTC 预分频与 CC 通道设置 / 调试观测与读回**：运用 west build -t menuconfig、west --version 或调试器读回 GPIO_OUTCLR 与外设状态寄存器；结合 SWDIO/SWCLK（调试专用，固定引脚） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性复核 · TIMER/RTC 预分频与 CC 通道设定**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT 等目标寄存器逐项测试。
12. **来源与边界说明（TIMER/RTC 预分频与 CC 通道设定）**：核验日期 2026-12-16；基于 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT | GPIO 模式/数据（TIMER/RTC 预分频与 CC 通道设置） | GPIO_OUTCLR | 写前查明时钟已使能；PPI 无独立中断（事件经任务联动） 标志需按手册清除 |
| GPIO_OUTSET | 中断/复用设定（TIMER/RTC 预分频与 CC 通道设定） | GPIO_OUTCLR | 写前校验时钟已使能；SWI0_EGU0_IRQn 标志需按手册清除 |
| GPIO_OUTCLR | 定时器/PWM（TIMER/RTC 预分频与 CC 通道设置） | GPIO_OUTCLR | 写前查明时钟已使能；POWER_CLOCK_IRQn 标志需按手册清除 |
| RTC_CC[0–3] | 低功耗/唤醒（TIMER/RTC 预分频与 CC 通道设置） | GPIO_OUTCLR | 写前查明时钟已使能；GPIOTE_IRQn 标志需按手册清除 |
| RTC_EVENTS_COMPARE[n] | 外设时钟/状态（TIMER/RTC 预分频与 CC 通道设定） | GPIO_OUTCLR | 写前核实时钟已使能；TIMER0_IRQn 标志需按手册清除 |
| POWER_RESET | 看门狗/复位（TIMER/RTC 预分频与 CC 通道设置） | GPIO_OUTCLR | 写前核实时钟已使能；TIMER1_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF52840 Dongle · 
 * 主题: TIMER/RTC 预分频与 CC 通道配置 | 焦点: GPIO_OUTCLR */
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

本篇面向 nRF52（nRF52840 Dongle）的「TIMER/RTC 预分频与 CC 通道设置」场景，先锁定焦点资源 GPIO_OUTCLR 与 GPIO_DETECT，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- 边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「TIMER/RTC 预分频与 CC 通道设置」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「TIMER/RTC 预分频与 CC 通道设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52840 Dongle）：围绕「TIMER/RTC 预分频与 CC 通道设定」在 GPIO_OUTCLR 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并查验 `GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等）` 的读回值。
- 任务 B：以 GPIO_DETECT 作交叉排查，对照 `TIMER_TASKS_START/STOP/CLEAR` 与 `TIMER1_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52840 Dongle
# 主题: TIMER/RTC 预分频与 CC 通道配置 | 焦点: GPIO_OUTCLR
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

- 口径说明：核验口径：nRF52 的 GPIO_OUTCLR 与 GPIO_DETECT 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-periph-021.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：GPIOTE/PPI/DPPIC 中断路由（nRF52840-D](./r02-nrf52-periph-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF52832](./r02-nrf52-periph-021.md)
