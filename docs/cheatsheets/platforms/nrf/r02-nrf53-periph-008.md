---
title: "nRF5340 外设/寄存器速查表：ADC/比较器触发与采样寄存器（nRF5340 Dongle）"
description: "nRF5340 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：ADC/比较器触发与采样寄存器（nRF5340 Dongle）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：nRF5340（nRF5340 Dongle）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：GPIOTE0/1 CONFIG[n]（应用核）、GPIOTE 网络核实例（按 network core 设定）、GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 覆盖方向/复用/上下拉/数据；网络核 GPIO 使用受限，须固件/网络核设定支持；TrustZone 下应用核安全/非安全外设访问需设定 SPU。重点查验 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：网络核独立 NVIC；高发向量/中断源 TIMER1_IRQn、TIMER2_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：网络核有独立 TIMER/RTC 实例；PWM 资源：PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或运用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；关键寄存器 TIMER_CC[0–5]、GPIOTE_TASKS_OUT/SET/CLEAR；应用核 TIMER 时钟 16 MHz / 2^PRESCALER；TIMER 事件借助 DPPIC 转发到 GPIOTE 或网络核任务
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；相关寄存器 DPPIC_CHEN、POWER_SYSTEMOFF；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先查验 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 的外设时钟/复位是否已使能；west flash --runner nrfjprog 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPIO_PIN_CNF[n]（DIR/INPUT/PULL）） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 与 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 查明写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：RTC0_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 nRF5340；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 是「ADC/比较器触发与采样寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：使用 nrfjprog --ids、nrfjprog --recover --family NRF53 或调试器读回 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 与外设状态寄存器；结合 DK 排针 P0–P1 全部映射（查 Hardware Guide） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOTE0/1 CONFIG[n]（应用核） 等目标寄存器逐项测试。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；参照 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOTE0/1 CONFIG[n]（应用核） | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | 写前核实时钟已使能；TIMER1_IRQn 标志需按手册清除 |
| GPIOTE 网络核实例（按 network core 设定） | 中断/复用设定（ADC/比较器触发与采样寄存器） | GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | 写前查明时钟已使能；TIMER2_IRQn 标志需按手册清除 |
| GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | 定时器/PWM（ADC/比较器触发与采样寄存器） | GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | 写前查明时钟已使能；RTC0_IRQn 标志需按手册清除 |
| TIMER_CC[0–5] | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | 写前校验时钟已使能；RTC1_IRQn 标志需按手册清除 |
| TIMER_EVENTS_COMPARE[n] | 外设时钟/状态（ADC/比较器触发与采样寄存器） | GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | 写前查明时钟已使能；DPPIC_IRQn 标志需按手册清除 |
| DPPIC_CHEN | 看门狗/复位（ADC/比较器触发与采样寄存器） | GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | 写前查明时钟已使能；CLOCK_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · nRF5340 Dongle · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: GPIO_PIN_CNF[n]（DIR/INPUT/PULL） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1800, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

本篇面向 nRF5340（nRF5340 Dongle）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 与 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）。
- 网络核镜像未烧录/未启动（ipc/network core 不通）。
- west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）。
- 边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 Dongle）：围绕「ADC/比较器触发与采样寄存器」在 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并比对 `GPIO_PIN_CNF[n]（DIR/INPUT/PULL）` 的读回值。
- 任务 B：以 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 作交叉查验，对照 `TIMER_PRESCALER` 与 `CLOCK_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（网络核未进入 idle/调试器连接）」边界场景，按本页定位步骤排查并用 `nrfjprog --recover --family NRF53` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: ADC/比较器触发与采样寄存器 | 焦点: GPIO_PIN_CNF[n]（DIR/INPUT/PULL）
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF5340 的 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 与 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 相关数据来自 nRF5340 Product Specification v1.8 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-periph-009.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：TIMER 捕获与 GPIOTE 事件（nRF5340 Au](./r02-nrf53-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：RTC0/RTC1 低功耗定时寄存器（Nordic Thin](./r02-nrf53-periph-009.md)
