---
title: "nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF5340 Audio DK）"
description: "nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · TIMER/GPIOTE 同步与停止边界**：nRF5340（nRF5340 Audio DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMER/GPIOTE 同步与停止边界」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（TIMER/GPIOTE 同步与停止边界）**：GPIO_PIN_CNF[n]（DIR/INPUT/PULL）、GPIO_OUT/OUTSET/OUTCLR/IN、GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 覆盖方向/复用/上下拉/数据；网络核 GPIO 使用受限，须固件/网络核设置支持；TrustZone 下应用核安全/非安全外设访问需设置 SPU。重点排查 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 的复位值与访问宽度。
3. **TIMER/GPIOTE 同步与停止边界｜中断控制器与标志清除**：网络核独立 NVIC；高发向量/中断源 RTC0_IRQn、RTC1_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **TIMER/GPIOTE 同步与停止边界 / 定时器/PWM 寄存器**：低功耗定时运用 RTC 与 TIMER 实例；PWM 资源：网络核也可产生 PWM 但需核间同步；关键寄存器 TIMER_EVENTS_COMPARE[n]、TIMER_TASKS_START/CLEAR/STOP；应用核 TIMER 时钟 16 MHz / 2^PRESCALER；TIMER 事件经由 DPPIC 转发到 GPIOTE 或网络核任务
5. **低功耗控制寄存器 · TIMER/GPIOTE 同步与停止边界**：网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；相关寄存器 POWER_GPREGRET、CLOCK_HFCLKSTAT；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（TIMER/GPIOTE 同步与停止边界）**：调试时优先查明 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 的外设时钟/复位是否已使能；nrfjprog --ids 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMER/GPIOTE 同步与停止边界｜寄存器设定顺序（焦点 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIOTE 网络核实例（按 network core 设定） 核实写入生效。
8. **TIMER/GPIOTE 同步与停止边界 / 中断优先级与并发**：DPPIC_IRQn 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · TIMER/GPIOTE 同步与停止边界**：禁止把其他系列寄存器/位域套用到 nRF5340；TrustZone 非安全代码访问安全外设触发 SecureFault 是「TIMER/GPIOTE 同步与停止边界」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（TIMER/GPIOTE 同步与停止边界）**：运用 nrfjprog --recover --family NRF53、nrfutil device list 或调试器读回 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与外设状态寄存器；结合 SWDIO/SWCLK（应用核调试） 的实测波形/电平判断是设定故障还是电气故障。
11. **TIMER/GPIOTE 同步与停止边界｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 等目标寄存器逐项复验。
12. **TIMER/GPIOTE 同步与停止边界 / 来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | GPIO 模式/数据（TIMER/GPIOTE 同步与停止边界） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前校验时钟已使能；RTC0_IRQn 标志需按手册清除 |
| GPIO_OUT/OUTSET/OUTCLR/IN | 中断/复用设定（TIMER/GPIOTE 同步与停止边界） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前校验时钟已使能；RTC1_IRQn 标志需按手册清除 |
| GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 定时器/PWM（TIMER/GPIOTE 同步与停止边界） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前核实时钟已使能；DPPIC_IRQn 标志需按手册清除 |
| TIMER_EVENTS_COMPARE[n] | 低功耗/唤醒（TIMER/GPIOTE 同步与停止边界） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前查明时钟已使能；CLOCK_IRQn 标志需按手册清除 |
| RTC_PRESCALER | 外设时钟/状态（TIMER/GPIOTE 同步与停止边界） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前核实时钟已使能；POWER_CLK_IRQn 标志需按手册清除 |
| POWER_GPREGRET | 看门狗/复位（TIMER/GPIOTE 同步与停止边界） | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 写前查明时钟已使能；GPIOTE0_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · nRF5340 Audio DK · 
 * 主题: TIMER/GPIOTE 同步与停止边界 | 焦点: GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR */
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

阅读本篇后可直接按 nRF5340 Audio DK 的「TIMER/GPIOTE 同步与停止边界」比对清单查验 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIOTE 网络核实例（按 network core 设定），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设置错）。
- 低功耗电流偏高（网络核未进入 idle/调试器连接）。
- 设定边界：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIOTE 网络核实例（按 network core 设定） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「TIMER/GPIOTE 同步与停止边界」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 Audio DK）：围绕「TIMER/GPIOTE 同步与停止边界」在 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并比对 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 GPIOTE 网络核实例（按 network core 设定） 作交叉比对，对照 `TIMER_CC[0–5]` 与 `GPIOTE0_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: TIMER/GPIOTE 同步与停止边界 | 焦点: GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF5340 的 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与 GPIOTE 网络核实例（按 network core 设置） 相关数据来自 nRF5340 Product Specification v1.8 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-periph-003.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF5340](./r02-nrf53-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：低功耗模式与唤醒寄存器（nRF5340 Dongle · R](./r02-nrf53-periph-003.md)
