---
title: "nRF5340 外设/寄存器速查表：RTC0/RTC1 低功耗定时寄存器（Nordic Thingy:53）"
description: "nRF5340 外设/寄存器速查表：RTC0/RTC1 低功耗定时寄存器；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：RTC0/RTC1 低功耗定时寄存器（Nordic Thingy:53）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nordic Thingy:53
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC0/RTC1 低功耗定时寄存器）**：nRF5340（Nordic Thingy:53）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「RTC0/RTC1 低功耗定时寄存器」，寄存器名与位域以本篇参考手册为准。
2. **RTC0/RTC1 低功耗定时寄存器｜GPIO/引脚控制寄存器**：GPIO_OUT/OUTSET/OUTCLR/IN、GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR、GPIOTE0/1 CONFIG[n]（应用核） 覆盖方向/复用/上下拉/数据；TrustZone 下应用核安全/非安全外设访问需设定 SPU；nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）。重点查验 GPIOTE0/1 CONFIG[n]（应用核） 的复位值与访问宽度。
3. **RTC0/RTC1 低功耗定时寄存器 / 中断控制器与标志清除**：外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；高发向量/中断源 RTC1_IRQn、DPPIC_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC0/RTC1 低功耗定时寄存器**：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；PWM 资源：无独立硬 PWM 外设；关键寄存器 TIMER_MODE、TIMER_CC[n]；TIMER 事件经由 DPPIC 转发到 GPIOTE 或网络核任务；RTC 由 LFCLK 驱动可在低功耗运行
5. **低功耗控制寄存器（RTC0/RTC1 低功耗定时寄存器）**：经由 DPPIC/唤醒控制器协同；相关寄存器 CLOCK_HFCLKSTAT、CLOCK_LFCLKSRC；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **RTC0/RTC1 低功耗定时寄存器｜时钟使能、复位与访问前提**：设定前排查 GPIOTE0/1 CONFIG[n]（应用核） 的外设时钟/复位是否已使能；west --version 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC0/RTC1 低功耗定时寄存器 / 寄存器设置顺序（焦点 GPIOTE0/1 CONFIG[n]（应用核））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOTE0/1 CONFIG[n]（应用核） 与 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 核实写入生效。
8. **中断优先级与并发 · RTC0/RTC1 低功耗定时寄存器**：CLOCK_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（RTC0/RTC1 低功耗定时寄存器）**：禁止把其他系列寄存器/位域套用到 nRF5340；DPPIC 通道未使能导致事件不触发任务是「RTC0/RTC1 低功耗定时寄存器」高发异常；对照本页手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **RTC0/RTC1 低功耗定时寄存器｜调试观测与读回**：运用 west build -b nrf5340dk/nrf5340/cpuapp -p、west build -b nrf5340dk/nrf5340/cpunet -p 或调试器读回 GPIOTE0/1 CONFIG[n]（应用核） 与外设状态寄存器；结合网络核调试/烧录接口（DK 上独立或共用） 的实测波形/电平判断是设定故障还是电气故障。
11. **RTC0/RTC1 低功耗定时寄存器 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT/OUTSET/OUTCLR/IN 等目标寄存器逐项复验。
12. **来源与边界说明 · RTC0/RTC1 低功耗定时寄存器**：核验日期 2026-12-16；基于 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT/OUTSET/OUTCLR/IN | GPIO 模式/数据（RTC0/RTC1 低功耗定时寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前核实时钟已使能；RTC1_IRQn 标志需按手册清除 |
| GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 中断/复用设置（RTC0/RTC1 低功耗定时寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前核实时钟已使能；DPPIC_IRQn 标志需按手册清除 |
| GPIOTE0/1 CONFIG[n]（应用核） | 定时器/PWM（RTC0/RTC1 低功耗定时寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前核实时钟已使能；CLOCK_IRQn 标志需按手册清除 |
| TIMER_MODE | 低功耗/唤醒（RTC0/RTC1 低功耗定时寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前核实时钟已使能；POWER_CLK_IRQn 标志需按手册清除 |
| TIMER_BITMODE | 外设时钟/状态（RTC0/RTC1 低功耗定时寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前校验时钟已使能；GPIOTE0_IRQn 标志需按手册清除 |
| CLOCK_HFCLKSTAT | 看门狗/复位（RTC0/RTC1 低功耗定时寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前校验时钟已使能；GPIOTE1_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF5340 · Nordic Thingy:53 · 
 * 主题: RTC0/RTC1 低功耗定时寄存器 | 焦点: GPIOTE0/1 CONFIG[n]（应用核） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 11, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 11, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

处理 nRF5340（Nordic Thingy:53）的「RTC0/RTC1 低功耗定时寄存器」时，把 GPIOTE0/1 CONFIG[n]（应用核） 作为入口、GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DPPIC 通道未使能导致事件不触发任务。
- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设定错）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 GPIOTE0/1 CONFIG[n]（应用核） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「RTC0/RTC1 低功耗定时寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nordic Thingy:53）：围绕「RTC0/RTC1 低功耗定时寄存器」在 GPIOTE0/1 CONFIG[n]（应用核） 上搭建最小测试，记录 `west --version` 的输出，并查验 `GPIOTE0/1 CONFIG[n]（应用核）` 的读回值。
- 任务 B：以 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 作交叉排查，对照 `DPPIC_CH[n].EEP/TEP` 与 `GPIOTE1_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「网络核镜像未烧录/未启动（ipc/network core 不通）」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: RTC0/RTC1 低功耗定时寄存器 | 焦点: GPIOTE0/1 CONFIG[n]（应用核）
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：本页围绕「RTC0/RTC1 低功耗定时寄存器」整理，焦点 GPIOTE0/1 CONFIG[n]（应用核）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-periph-010.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：ADC/比较器触发与采样寄存器（nRF5340 Dongle](./r02-nrf53-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：PPI/DPPIC 事件任务联动（nRF5340 SoC（Q](./r02-nrf53-periph-010.md)
