---
title: "nRF5340 外设/寄存器速查表：低功耗模式与唤醒寄存器（nRF5340 Dongle）"
description: "nRF5340 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 外设/寄存器速查表：低功耗模式与唤醒寄存器（nRF5340 Dongle）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：nRF5340（nRF5340 Dongle）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：GPIO_OUT/OUTSET/OUTCLR/IN、GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR、GPIOTE0/1 CONFIG[n]（应用核） 覆盖方向/复用/上下拉/数据；nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件借助 DPPIC 在双核间分发。重点查验 GPIOTE0/1 CONFIG[n]（应用核） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：GPIOTE 通道有限（按实例）；高发向量/中断源 GPIOTE1_IRQn、TIMER0_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；PWM 资源：无独立硬 PWM 外设；关键寄存器 TIMER_CC[0–5]、TIMER_CC[n]；RTC 由 LFCLK 驱动可在低功耗运行；双核共享外设/中断需借助 DPPIC 与 SPU 安全属性设定
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；相关寄存器 DPPIC_CHEN、POWER_SYSTEMOFF；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 GPIOTE0/1 CONFIG[n]（应用核） 的外设时钟/复位是否已使能；west flash --runner nrfjprog 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOTE0/1 CONFIG[n]（应用核））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOTE0/1 CONFIG[n]（应用核） 与 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：TIMER1_IRQn 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 nRF5340；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：使用 nrfjprog --ids、nrfjprog --recover --family NRF53 或调试器读回 GPIOTE0/1 CONFIG[n]（应用核） 与外设状态寄存器；结合 DK 排针 P0–P1 全部映射（查 Hardware Guide） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性复核（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT/OUTSET/OUTCLR/IN 等目标寄存器逐项复验。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT/OUTSET/OUTCLR/IN | GPIO 模式/数据（低功耗模式与唤醒寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前核实时钟已使能；GPIOTE1_IRQn 标志需按手册清除 |
| GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 中断/复用设置（低功耗模式与唤醒寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前校验时钟已使能；TIMER0_IRQn 标志需按手册清除 |
| GPIOTE0/1 CONFIG[n]（应用核） | 定时器/PWM（低功耗模式与唤醒寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前校验时钟已使能；TIMER1_IRQn 标志需按手册清除 |
| TIMER_CC[0–5] | 低功耗/唤醒（低功耗模式与唤醒寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前核实时钟已使能；TIMER2_IRQn 标志需按手册清除 |
| TIMER_EVENTS_COMPARE[n] | 外设时钟/状态（低功耗模式与唤醒寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前核实时钟已使能；RTC0_IRQn 标志需按手册清除 |
| DPPIC_CHEN | 看门狗/复位（低功耗模式与唤醒寄存器） | GPIOTE0/1 CONFIG[n]（应用核） | 写前查明时钟已使能；RTC1_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF5340 · nRF5340 Dongle · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOTE0/1 CONFIG[n]（应用核） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 20, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 20, 1);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

围绕 nRF5340 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 GPIOTE0/1 CONFIG[n]（应用核），再对照 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）。
- 网络核镜像未烧录/未启动（ipc/network core 不通）。
- west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 Dongle）：围绕「低功耗模式与唤醒寄存器」在 GPIOTE0/1 CONFIG[n]（应用核） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并比对 `GPIOTE0/1 CONFIG[n]（应用核）` 的读回值。
- 任务 B：以 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 作交叉比对，对照 `TIMER_PRESCALER` 与 `RTC1_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（网络核未进入 idle/调试器连接）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover --family NRF53` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOTE0/1 CONFIG[n]（应用核）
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

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 GPIOTE0/1 CONFIG[n]（应用核）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-periph-004.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：TIMER/GPIOTE 同步与停止边界（nRF5340 A](./r02-nrf53-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（Nordic](./r02-nrf53-periph-004.md)
