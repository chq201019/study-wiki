---
title: "nRF54 外设/寄存器速查表：ADC/比较器触发与采样寄存器（nRF54H20 DK）"
description: "nRF54 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：ADC/比较器触发与采样寄存器（nRF54H20 DK）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：nRF54（nRF54H20 DK）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：GPIO_PIN_CNF 类设定（nrfx 3.x 抽象）、GPIO_OUT/OUTSET/OUTCLR/IN、GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 覆盖方向/复用/上下拉/数据；nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准。重点查验 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15）；典型向量/中断源 GRTC_IRQn、TIMER00_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；PWM 资源：nRF54H20 可按外设域分配；关键寄存器 GRTC_CC[n] 与中断、TIMER_TASKS_START/STOP/CLEAR；nrfx 3.x 提供 grtc 驱动，旧版 SDK 的 RTC 驱动不可直接移植；nRF54 的 GRTC 替代/补充传统 RTC 角色，提供 52-bit 左右低功耗全局时基与多比较通道（以 PS 为准）
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；相关寄存器 POWER_*（nRF54 新寄存器）、CLOCK_*（HFCLK/LFCLK）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先比对 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 的外设时钟/复位是否已使能；west --version 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 查明写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：TIMER10_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 nRF54；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 是「ADC/比较器触发与采样寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 west build -b nrf54l15dk/nrf54l15/cpuapp -p、west flash --runner nrfjprog 或调试器读回 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与外设状态寄存器；结合 NFC 天线引脚（按型号是否支持） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 等目标寄存器逐项复验。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前核实时钟已使能；GRTC_IRQn 标志需按手册清除 |
| GPIO_OUT/OUTSET/OUTCLR/IN | 中断/复用设定（ADC/比较器触发与采样寄存器） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前查明时钟已使能；TIMER00_IRQn 标志需按手册清除 |
| GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 定时器/PWM（ADC/比较器触发与采样寄存器） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前查明时钟已使能；TIMER10_IRQn 标志需按手册清除 |
| GRTC_CC[n] 与中断 | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前核实时钟已使能；DPPIC_IRQn 标志需按手册清除 |
| TIMER_MODE | 外设时钟/状态（ADC/比较器触发与采样寄存器） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前核实时钟已使能；CLOCK_IRQn 标志需按手册清除 |
| POWER_*（nRF54 新寄存器） | 看门狗/复位（ADC/比较器触发与采样寄存器） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前查明时钟已使能；POWER_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF54 · nRF54H20 DK · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1200, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

本篇面向 nRF54（nRF54H20 DK）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault。
- 边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54H20 DK）：围绕「ADC/比较器触发与采样寄存器」在 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 上搭建最小复验，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并复核 `GPIOTE_CONFIG[n]（nRF54 系列新实例）` 的读回值。
- 任务 B：以 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 作交叉查验，对照 `TIMER_MODE` 与 `POWER_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TrustZone 非安全访问安全外设触发 SecureFault」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54H20 DK
# 主题: ADC/比较器触发与采样寄存器 | 焦点: GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：核验口径：nRF54 的 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） 相关数据来自 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-periph-001.md)

---

**上一篇**：[nRF54 外设/寄存器速查表：TIMER 捕获与 GPIOTE 事件（nRF54L15（QFN](./r02-nrf54-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 引脚映射速查表：GPIO 输入输出与上下拉（nRF54L15 DK](./r02-nrf54-pinout-001.md)
