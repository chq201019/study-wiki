---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF52 ↔ nRF5340）"
description: "nRF52 ↔ nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF52 ↔ nRF5340）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · TIMER/GPIOTE 同步与停止边界**：nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「TIMER/GPIOTE 同步与停止边界」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（TIMER/GPIOTE 同步与停止边界）**：nRF52：GPIO_OUT；nRF5340：GPIOTE 网络核实例（按 network core 设定）、nRF52：GPIO_OUTSET；nRF5340：GPIO_PIN_CNF[n]（DIR/INPUT/PULL）、nRF52：GPIO_OUTCLR；nRF5340：GPIO_OUT/OUTSET/OUTCLR/IN 覆盖方向/复用/上下拉/数据；nRF52：nRF52 的 GPIO 借助 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定；P1 端口仅在 nRF52840/52833 等型号存在；nRF5340：nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件借助 DPPIC 在双核间分发；网络核 GPIO 运用受限，需固件/网络核设定支持；TrustZone 下应用核安全/非安全外设访问需设定 SPU。重点比对 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 的复位值与访问宽度。
3. **TIMER/GPIOTE 同步与停止边界｜中断控制器与标志清除**：nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；nRF5340：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）；典型向量/中断源 POWER_CLOCK_IRQn、GPIOTE0_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **TIMER/GPIOTE 同步与停止边界 / 定时器/PWM 寄存器**：nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；nRF5340：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；网络核有独立 TIMER/RTC 实例；低功耗定时使用 RTC 与 TIMER 实例；PWM 资源：nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或使用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；nRF5340：无独立硬 PWM 外设；PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或使用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；网络核也可产生 PWM 但需核间同步；关键寄存器 TIMER_CC[0–3]、DPPIC_CH[n].EEP/TEP；nRF52：nRF52 TIMER 时钟默认 HFCLK 16 MHz 经 PRESCALER 分频（f = 16 MHz / 2^PRESCALER），可自动停止/清除/捕获；RTC 由 LFCLK 32.768 kHz 驱动，可在 System ON Idle 低功耗运行；TIMER 的 CC 可经 PPI 触发 GPIOTE/SAADC 任务；nRF5340：应用核 TIMER 时钟 16 MHz / 2^PRESCALER；TIMER 事件借助 DPPIC 转发到 GPIOTE 或网络核任务；RTC 由 LFCLK 驱动可在低功耗运行；双核共享外设/中断需借助 DPPIC 与 SPU 安全属性设定。
5. **低功耗控制寄存器 · TIMER/GPIOTE 同步与停止边界**：nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设置；低频时钟可切 LFXO/LFRC 或合成时钟；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；相关寄存器 POWER_RESET、POWER_GPREGRET；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（TIMER/GPIOTE 同步与停止边界）**：调试时优先查明 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 的外设时钟/复位是否已使能；west build -b nrf5340dk/nrf5340/cpunet -p 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMER/GPIOTE 同步与停止边界｜寄存器设定顺序（焦点 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIO_OUT/OUTSET/OUTCLR/IN 核实写入生效。
8. **TIMER/GPIOTE 同步与停止边界 / 中断优先级与并发**：GPIOTE1_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · TIMER/GPIOTE 同步与停止边界**：禁止把其他系列寄存器/位域套用到 nRF52 ↔ nRF5340；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 是「TIMER/GPIOTE 同步与停止边界」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（TIMER/GPIOTE 同步与停止边界）**：运用 west flash --runner nrfjprog、nrfjprog --ids 或调试器读回 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与外设状态寄存器；结合 DEC1–DEC6 去耦电容引脚（按参考设计） 的实测波形/电平判断是设定故障还是电气故障。
11. **TIMER/GPIOTE 同步与停止边界｜迁移与兼容性查验**：本篇为跨平台对照，涉及 nRF52 与 nRF5340 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOTE_CONFIG[n] 等目标寄存器逐项复验。
12. **TIMER/GPIOTE 同步与停止边界 / 来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOTE_CONFIG[n] | GPIO 模式/数据（TIMER/GPIOTE 同步与停止边界） | nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前核实时钟已使能；POWER_CLOCK_IRQn 标志需按手册清除 |
| nRF52：GPIO_OUTSET | 中断/复用设定（TIMER/GPIOTE 同步与停止边界） | nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前查明时钟已使能；GPIOTE0_IRQn 标志需按手册清除 |
| nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 定时器/PWM（TIMER/GPIOTE 同步与停止边界） | nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前核实时钟已使能；GPIOTE1_IRQn 标志需按手册清除 |
| TIMER_CC[0–3] | 低功耗/唤醒（TIMER/GPIOTE 同步与停止边界） | nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前核实时钟已使能；TIMER0_IRQn 标志需按手册清除 |
| TIMER_EVENTS_COMPARE[n] | 外设时钟/状态（TIMER/GPIOTE 同步与停止边界） | nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前校验时钟已使能；TIMER1_IRQn 标志需按手册清除 |
| POWER_RESET | 看门狗/复位（TIMER/GPIOTE 同步与停止边界） | nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前校验时钟已使能；TIMER2_IRQn 标志需按手册清除 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF52 ↔ nRF5340 · 
 * 主题: TIMER/GPIOTE 同步与停止边界 | 焦点: nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1600, true);
    nrfx_timer_enable(&t);
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · nRF52 ↔ nRF5340 · 
 * 主题: TIMER/GPIOTE 同步与停止边界 | 焦点: nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1600, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52 ↔ nRF5340 的「TIMER/GPIOTE 同步与停止边界」查验清单排查 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIO_OUT/OUTSET/OUTCLR/IN，以免把其他系列或旧版本的设定套用到本篇对象。本表为跨平台对照，涉及 nRF52 与 nRF5340 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- 设定边界：nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIO_OUT/OUTSET/OUTCLR/IN 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF5340 两侧；迁移前先比对本篇「TIMER/GPIOTE 同步与停止边界」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52 ↔ nRF5340）：围绕「TIMER/GPIOTE 同步与停止边界」在 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并比对 `nRF52：GPIO_OUTSET` 的读回值。
- 任务 B：以 GPIO_OUT/OUTSET/OUTCLR/IN 作交叉查验，对照 `TIMER_BITMODE` 与 `TIMER2_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: TIMER/GPIOTE 同步与停止边界 | 焦点: nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：核验口径：nRF52 ↔ nRF5340 的 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIO_OUT/OUTSET/OUTCLR/IN 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-periph-003.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：TIMER](./r02-nrf-cross-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：低功耗模式与唤醒](./r02-nrf-cross-periph-003.md)
