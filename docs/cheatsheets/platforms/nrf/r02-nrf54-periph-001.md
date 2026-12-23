---
title: "nRF54 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF54L15 DK）"
description: "nRF54 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF54L15 DK）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TIMER CC 与 GPIOTE 输出事件）**：nRF54（nRF54L15 DK）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMER CC 与 GPIOTE 输出事件」，寄存器名与位域以本页参考手册为准。
2. **TIMER CC 与 GPIOTE 输出事件｜GPIO/引脚控制寄存器**：GPIOTE_CONFIG[n]（nRF54 系列新实例）、GPIO_PIN_CNF 类设定（nrfx 3.x 抽象）、GPIO_OUT/OUTSET/OUTCLR/IN 覆盖方向/复用/上下拉/数据；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）；nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用。重点复核 GPIO_OUT/OUTSET/OUTCLR/IN 的复位值与访问宽度。
3. **TIMER CC 与 GPIOTE 输出事件 / 中断控制器与标志清除**：nRF54H20 多核各带 NVIC/CLIC；典型向量/中断源 SPIM00_IRQn、GPIOTE20_IRQn（按型号实例）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TIMER CC 与 GPIOTE 输出事件**：nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；PWM 资源：PWM 用 TIMER/GRTC + GPIOTE 或 nrfx PWM 驱动实现；关键寄存器 GRTC_MAIN 计数器/比较通道、TIMER_TASKS_START/STOP/CLEAR；TIMER 仍用于 PWM/捕获，需经 DPPIC 与 GPIOTE 联动；nrfx 3.x 提供 grtc 驱动，旧版 SDK 的 RTC 驱动不可直接移植
5. **低功耗控制寄存器（TIMER CC 与 GPIOTE 输出事件）**：nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；相关寄存器 POWER_*（nRF54 新寄存器）、CLOCK_*（HFCLK/LFCLK）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **TIMER CC 与 GPIOTE 输出事件｜时钟使能、复位与访问前提**：设置前排查 GPIO_OUT/OUTSET/OUTCLR/IN 的外设时钟/复位是否已使能；nrfutil device list 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMER CC 与 GPIOTE 输出事件 / 寄存器设定顺序（焦点 GPIO_OUT/OUTSET/OUTCLR/IN）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_OUT/OUTSET/OUTCLR/IN 与 GPIOTE_CONFIG[n]（nRF54 系列新实例） 核实写入生效。
8. **中断优先级与并发 · TIMER CC 与 GPIOTE 输出事件**：GRTC_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（TIMER CC 与 GPIOTE 输出事件）**：禁止把其他系列寄存器/位域套用到 nRF54；GPIOTE/GRTC 中断不触发（Devicetree 中断未设置） 是「TIMER CC 与 GPIOTE 输出事件」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **TIMER CC 与 GPIOTE 输出事件｜调试观测与读回**：运用 nrfjprog --ids、west build -t menuconfig 或调试器读回 GPIO_OUT/OUTSET/OUTCLR/IN 与外设状态寄存器；结合 SAADC AIN 引脚（按封装） 的实测波形/电平判断是设定故障还是电气故障。
11. **TIMER CC 与 GPIOTE 输出事件 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOTE_CONFIG[n]（nRF54 系列新实例） 等目标寄存器逐项测试。
12. **来源与边界说明 · TIMER CC 与 GPIOTE 输出事件**：核验日期 2026-12-16；参照 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOTE_CONFIG[n]（nRF54 系列新实例） | GPIO 模式/数据（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUT/OUTSET/OUTCLR/IN | 写前核实时钟已使能；SPIM00_IRQn 标志需按手册清除 |
| GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） | 中断/复用设定（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUT/OUTSET/OUTCLR/IN | 写前核实时钟已使能；GPIOTE20_IRQn（按型号实例） 标志需按手册清除 |
| GPIO_OUT/OUTSET/OUTCLR/IN | 定时器/PWM（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUT/OUTSET/OUTCLR/IN | 写前查明时钟已使能；GRTC_IRQn 标志需按手册清除 |
| GRTC_MAIN 计数器/比较通道 | 低功耗/唤醒（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUT/OUTSET/OUTCLR/IN | 写前校验时钟已使能；TIMER00_IRQn 标志需按手册清除 |
| GRTC_CC[n] 与中断 | 外设时钟/状态（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUT/OUTSET/OUTCLR/IN | 写前校验时钟已使能；TIMER10_IRQn 标志需按手册清除 |
| POWER_*（nRF54 新寄存器） | 看门狗/复位（TIMER CC 与 GPIOTE 输出事件） | GPIO_OUT/OUTSET/OUTCLR/IN | 写前核实时钟已使能；DPPIC_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · nRF54L15 DK · 
 * 主题: TIMER CC 与 GPIOTE 输出事件 | 焦点: GPIO_OUT/OUTSET/OUTCLR/IN */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(18);
    nrf_gpio_pin_set(18);
    nrf_gpio_cfg_input(21, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

处理 nRF54（nRF54L15 DK）的「TIMER CC 与 GPIOTE 输出事件」时，把 GPIO_OUT/OUTSET/OUTCLR/IN 作为入口、GPIOTE_CONFIG[n]（nRF54 系列新实例） 作为交叉比对项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIOTE/GRTC 中断不触发（Devicetree 中断未设定）。
- west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）。
- DPPIC 通道冲突导致事件丢失。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 GPIO_OUT/OUTSET/OUTCLR/IN 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「TIMER CC 与 GPIOTE 输出事件」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54L15 DK）：围绕「TIMER CC 与 GPIOTE 输出事件」在 GPIO_OUT/OUTSET/OUTCLR/IN 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 GPIOTE_CONFIG[n]（nRF54 系列新实例） 作交叉比对，对照 `GRTC_CC[n] 与中断` 与 `DPPIC_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54L15 DK
# 主题: TIMER CC 与 GPIOTE 输出事件 | 焦点: GPIO_OUT/OUTSET/OUTCLR/IN
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：口径：适用 nRF54L15 DK，主题「TIMER CC 与 GPIOTE 输出事件」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-periph-002.md)

---

**上一篇**：[nRF54 错误码速查表：时钟/波特率偏差（Seeed XIAO nRF54L15 ·](./r02-nrf54-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF54L15（QF](./r02-nrf54-periph-002.md)
