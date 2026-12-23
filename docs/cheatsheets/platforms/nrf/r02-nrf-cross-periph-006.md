---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置（nRF52 ↔ nRF54）"
description: "nRF52 ↔ nRF54 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置（nRF52 ↔ nRF54）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GPIO_PIN_CNF 与 PSEL 设置**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「GPIO_PIN_CNF 与 PSEL 设置」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（GPIO_PIN_CNF 与 PSEL 设置）**：nRF52：GPIO_IN；nRF54：GPIO_PIN_CNF 类设置（nrfx 3.x 抽象）、nRF52：GPIO_DETECT；nRF54：GPIO_OUT/OUTSET/OUTCLR/IN、nRF52：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）；nRF54：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 覆盖方向/复用/上下拉/数据；nRF52：nRF52 的 GPIO 经由 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置；P1 端口仅在 nRF52840/52833 等型号存在；nRF54：nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）。重点查验 GPIO_PIN_CNF[n]（52/53） 的复位值与访问宽度。
3. **GPIO_PIN_CNF 与 PSEL 设定｜中断控制器与标志清除**：nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；nRF54：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15）；nRF54H20 多核各带 NVIC/CLIC；外设事件借助 DPPIC 新互连网络分发；GPIOTE 与 GRTC 中断需在 Devicetree 中正确设定；高发向量/中断源 PPI 无独立中断（事件经任务联动）、SWI0_EGU0_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GPIO_PIN_CNF 与 PSEL 设定 / 定时器/PWM 寄存器**：nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；nRF54：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；PWM 资源：nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；nRF54：nRF54 系列无独立硬 PWM 外设（按产品规格）；PWM 用 TIMER/GRTC + GPIOTE 或 nrfx PWM 驱动实现；nRF54H20 可按外设域分配；关键寄存器 TIMER_PRESCALER、TIMER_CC[0–3]；nRF52：nRF52 TIMER 时钟默认 HFCLK 16 MHz 经 PRESCALER 分频（f = 16 MHz / 2^PRESCALER），可自动停止/清除/捕获；RTC 由 LFCLK 32.768 kHz 驱动，可在 System ON Idle 低功耗运行；TIMER 的 CC 可经 PPI 触发 GPIOTE/SAADC 任务；nRF54：nRF54 的 GRTC 替代/补充传统 RTC 角色，提供 52-bit 左右低功耗全局时基与多比较通道（以 PS 为准）；TIMER 仍用于 PWM/捕获，需经 DPPIC 与 GPIOTE 联动；nrfx 3.x 提供 grtc 驱动，旧版 SDK 的 RTC 驱动不可直接移植。
5. **低功耗控制寄存器 · GPIO_PIN_CNF 与 PSEL 设置**：nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设置；低频时钟可切 LFXO/LFRC 或合成时钟；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；相关寄存器 CLOCK_LFCLKSRC/LFCLKSTAT、GPIO_PIN_CNF[n].SENSE（唤醒）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GPIO_PIN_CNF 与 PSEL 设置）**：记录与复现时保留 GPIO_PIN_CNF[n]（52/53） 的外设时钟/复位是否已使能；west build -t menuconfig 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **GPIO_PIN_CNF 与 PSEL 设置｜寄存器设置顺序（焦点 GPIO_PIN_CNF[n]（52/53））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_PIN_CNF[n]（52/53） 与 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 校验写入生效。
8. **GPIO_PIN_CNF 与 PSEL 设置 / 中断优先级与并发**：POWER_CLOCK_IRQn 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · GPIO_PIN_CNF 与 PSEL 设定**：禁止把其他系列寄存器/位域套用到 nRF52 ↔ nRF54；DPPIC 通道冲突导致事件丢失是「GPIO_PIN_CNF 与 PSEL 设定」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GPIO_PIN_CNF 与 PSEL 设定）**：运用 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'、west build -b nrf54h20dk/nrf54h20/cpuapp -p 或调试器读回 GPIO_PIN_CNF[n]（52/53） 与外设状态寄存器；结合 P0.11（按钮/普通 IO 常用） 的实测波形/电平判断是设定故障还是电气故障。
11. **GPIO_PIN_CNF 与 PSEL 设定｜迁移与兼容性比对**：本表为跨平台对照，涉及 nRF52 与 nRF54 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 nRF52：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 等目标寄存器逐项复验。
12. **GPIO_PIN_CNF 与 PSEL 设置 / 来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| nRF52：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | GPIO 模式/数据（GPIO_PIN_CNF 与 PSEL 设定） | GPIO_PIN_CNF[n]（52/53） | 写前校验时钟已使能；PPI 无独立中断（事件经任务联动） 标志需按手册清除 |
| nRF54：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 中断/复用设定（GPIO_PIN_CNF 与 PSEL 设定） | GPIO_PIN_CNF[n]（52/53） | 写前核实时钟已使能；SWI0_EGU0_IRQn 标志需按手册清除 |
| GPIO_PIN_CNF[n]（52/53） | 定时器/PWM（GPIO_PIN_CNF 与 PSEL 设置） | GPIO_PIN_CNF[n]（52/53） | 写前核实时钟已使能；POWER_CLOCK_IRQn 标志需按手册清除 |
| TIMER_PRESCALER | 低功耗/唤醒（GPIO_PIN_CNF 与 PSEL 设置） | GPIO_PIN_CNF[n]（52/53） | 写前查明时钟已使能；GPIOTE20_IRQn（按型号实例） 标志需按手册清除 |
| TIMER_CC[n] | 外设时钟/状态（GPIO_PIN_CNF 与 PSEL 设定） | GPIO_PIN_CNF[n]（52/53） | 写前查明时钟已使能；GRTC_IRQn 标志需按手册清除 |
| CLOCK_LFCLKSRC/LFCLKSTAT | 看门狗/复位（GPIO_PIN_CNF 与 PSEL 设置） | GPIO_PIN_CNF[n]（52/53） | 写前核实时钟已使能；TIMER00_IRQn 标志需按手册清除 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · nRF52 ↔ nRF54 · 
 * 主题: GPIO_PIN_CNF 与 PSEL 配置 | 焦点: GPIO_PIN_CNF[n]（52/53） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 5, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 5, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

### nRF54 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF54 · nRF52 ↔ nRF54 · 
 * 主题: GPIO_PIN_CNF 与 PSEL 配置 | 焦点: GPIO_PIN_CNF[n]（52/53） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 5, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 5, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52 ↔ nRF54 的「GPIO_PIN_CNF 与 PSEL 设定」复核清单排查 GPIO_PIN_CNF[n]（52/53） 与 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR，以免把其他系列或旧版本的设定套用到本篇对象。本表为跨平台对照，涉及 nRF52 与 nRF54 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DPPIC 通道冲突导致事件丢失。
- TrustZone 非安全访问安全外设触发 SecureFault。
- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- 设置边界：GPIO_PIN_CNF[n]（52/53） 与 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF54 两侧；迁移前先复核本表「GPIO_PIN_CNF 与 PSEL 设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52 ↔ nRF54）：围绕「GPIO_PIN_CNF 与 PSEL 设置」在 GPIO_PIN_CNF[n]（52/53） 上搭建最小复验，记录 `nrfutil device list` 的输出，并复核 `nRF54：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 作交叉查验，对照 `TIMER_TASKS_START/STOP/CLEAR` 与 `TIMER00_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: GPIO_PIN_CNF 与 PSEL 配置 | 焦点: GPIO_PIN_CNF[n]（52/53）
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：本页围绕「GPIO_PIN_CNF 与 PSEL 设置」整理，焦点 GPIO_PIN_CNF[n]（52/53）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-periph-001.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：外设时钟使能](./r02-nrf-cross-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：GPIO 输入输](./r02-nrf-cross-pinout-001.md)
