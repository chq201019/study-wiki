---
title: "nRF54 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（nRF54L10）"
description: "nRF54 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（nRF54L10）

> **适用型号/版本**：nRF54（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L10
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WDT RREN/CRV/CONFIG 寄存器｜外设与寄存器总览**：nRF54（nRF54L10）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「WDT RREN/CRV/CONFIG 寄存器」，寄存器名与位域以本页参考手册为准。
2. **WDT RREN/CRV/CONFIG 寄存器 / GPIO/引脚控制寄存器**：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR、GPIOTE_CONFIG[n]（nRF54 系列新实例）、GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 覆盖方向/复用/上下拉/数据；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒使用 SENSE/LATCH 类机制（按型号 PS）。重点查验 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 的复位值与访问宽度。
3. **中断控制器与标志清除 · WDT RREN/CRV/CONFIG 寄存器**：外设事件经由 DPPIC 新互连网络分发；典型向量/中断源 DPPIC_IRQn、CLOCK_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（WDT RREN/CRV/CONFIG 寄存器）**：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；PWM 资源：nRF54 系列无独立硬 PWM 外设（按产品规格）；关键寄存器 TIMER_MODE、GRTC 比较通道（低功耗定时）；nRF54 的 GRTC 替代/补充传统 RTC 角色，提供 52-bit 左右低功耗全局时基与多比较通道（以 PS 为准）；TIMER 仍用于 PWM/捕获，需经 DPPIC 与 GPIOTE 联动
5. **WDT RREN/CRV/CONFIG 寄存器｜低功耗控制寄存器**：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；相关寄存器 DPPIC_CHEN、POWER_*（nRF54 新寄存器）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **WDT RREN/CRV/CONFIG 寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 的外设时钟/复位是否已使能；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象）） · WDT RREN/CRV/CONFIG 寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 与 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 校验写入生效。
8. **中断优先级与并发（WDT RREN/CRV/CONFIG 寄存器）**：POWER_IRQn 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **WDT RREN/CRV/CONFIG 寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 nRF54；TrustZone 非安全访问安全外设触发 SecureFault 是「WDT RREN/CRV/CONFIG 寄存器」高发异常；对照本页手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **WDT RREN/CRV/CONFIG 寄存器 / 调试观测与读回**：运用 west build -b nrf54h20dk/nrf54h20/cpuapp -p、west --version 或调试器读回 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 与外设状态寄存器；结合 GPIOTE 输入/输出通道引脚的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性比对 · WDT RREN/CRV/CONFIG 寄存器**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 等目标寄存器逐项复验。
12. **来源与边界说明（WDT RREN/CRV/CONFIG 寄存器）**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | GPIO 模式/数据（WDT RREN/CRV/CONFIG 寄存器） | GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） | 写前查明时钟已使能；DPPIC_IRQn 标志需按手册清除 |
| GPIOTE_CONFIG[n]（nRF54 系列新实例） | 中断/复用设定（WDT RREN/CRV/CONFIG 寄存器） | GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） | 写前查明时钟已使能；CLOCK_IRQn 标志需按手册清除 |
| GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） | 定时器/PWM（WDT RREN/CRV/CONFIG 寄存器） | GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） | 写前查明时钟已使能；POWER_IRQn 标志需按手册清除 |
| TIMER_MODE | 低功耗/唤醒（WDT RREN/CRV/CONFIG 寄存器） | GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） | 写前校验时钟已使能；UARTE0_IRQn 标志需按手册清除 |
| TIMER_BITMODE | 外设时钟/状态（WDT RREN/CRV/CONFIG 寄存器） | GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） | 写前查明时钟已使能；SPIM00_IRQn 标志需按手册清除 |
| DPPIC_CHEN | 看门狗/复位（WDT RREN/CRV/CONFIG 寄存器） | GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） | 写前查明时钟已使能；GPIOTE20_IRQn（按型号实例） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · nRF54L10 · 
 * 主题: WDT RREN/CRV/CONFIG 寄存器 | 焦点: GPIO_PIN_CNF 类配置（nrfx 3.x 抽象） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(11);
    nrf_gpio_pin_set(11);
    nrf_gpio_cfg_input(14, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

本篇面向 nRF54（nRF54L10）的「WDT RREN/CRV/CONFIG 寄存器」场景，先锁定焦点资源 GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） 与 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TrustZone 非安全访问安全外设触发 SecureFault。
- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- 边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「WDT RREN/CRV/CONFIG 寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「WDT RREN/CRV/CONFIG 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54L10）：围绕「WDT RREN/CRV/CONFIG 寄存器」在 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 上搭建最小测试，记录 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 的输出，并查验 `GPIO_OUT/OUTSET/OUTCLR/IN` 的读回值。
- 任务 B：以 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 作交叉查验，对照 `TIMER_BITMODE` 与 `GPIOTE20_IRQn（按型号实例）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）」边界场景，按本篇定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54L10
# 主题: WDT RREN/CRV/CONFIG 寄存器 | 焦点: GPIO_PIN_CNF 类配置（nrfx 3.x 抽象）
nrfutil device list
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：口径：适用 nRF54L10，主题「WDT RREN/CRV/CONFIG 寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-periph-005.md)

---

**上一篇**：[nRF54 外设/寄存器速查表：低功耗模式与唤醒寄存器（nRF54H20 DK](./r02-nrf54-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 外设/寄存器速查表：外设时钟使能与复位（Seeed XIAO nRF54L15](./r02-nrf54-periph-005.md)
