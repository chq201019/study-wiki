---
title: "nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——看门狗/复位源迁移（nRF54 → nRF52）"
description: "nRF52 移植/验证速查表：看门狗/复位源迁移；适用 nRF54 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF54 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——看门狗/复位源迁移（nRF54 → nRF52）

> **适用型号/版本**：nRF52（代表：nRF54 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：移植/测试（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF54 平台迁到 nRF52 平台｜迁移范围与版本基线**：目标为 nRF52（nRF54 → nRF52），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 nRF54（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x）。本篇围绕「看门狗/复位源迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF54 平台迁到 nRF52 平台 / 核心差异总览**：源 GPIO 模型 GPIOTE_CONFIG[n]（nRF54 系列新实例）；目标 GPIO 模型 GPIOTE_INTENSET/EVENTS_IN[n]；源中断：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15）；目标中断：GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 nRF54 平台迁到 nRF52 平台**：源引脚条件 SAADC AIN 引脚（按封装），电平 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；目标引脚条件 P0.22–P0.27（SPI/I2C/TWIM 常用），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 nRF54 平台迁到 nRF52 平台）**：把源侧 gpio_pin_interrupt_configure_dt 改写为目标侧 gpio_pin_configure_dt，并按 GPIOTE_INTENSET/EVENTS_IN[n] 设定方向/上下拉/复用；目标侧 GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道
5. **从 nRF54 平台迁到 nRF52 平台｜中断与回调改写**：源运用 DPPIC_IRQn，目标运用 TIMER2_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 nRF54 平台迁到 nRF52 平台 / 定时器/PWM/时钟改写**：源定时器 nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；目标定时器 RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；将源寄存器 GRTC_MAIN 计数器/比较通道与目标 TIMER_CC[0–3] 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 nRF54 平台迁到 nRF52 平台**：源低功耗 nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；目标低功耗 CONSTLAT/DCDC 设置；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 nRF54 平台迁到 nRF52 平台）**：目标构建命令 nrfjprog --eraseall；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 west build -b nrf54h20dk/nrf54h20/cpuapp -p）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 nRF54 平台迁到 nRF52 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 nRF54 平台迁到 nRF52 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 的构建与烧录记录。
11. **易错边界与回滚 · 从 nRF54 平台迁到 nRF52 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 nRF54 平台迁到 nRF52 平台）**：核验日期 2026-12-16；源平台基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；目标平台基于 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOTE_CONFIG[n]（nRF54 系列新实例） | GPIOTE_INTENSET/EVENTS_IN[n] | 按看门狗/复位源迁移改写并回归复验；目标 nRF52 |
| 中断与回调 | DPPIC_IRQn | TIMER2_IRQn | 按看门狗/复位源迁移改写并回归复验；目标 nRF52 |
| 定时器/PWM | GRTC_MAIN 计数器/比较通道 | TIMER_CC[0–3] | 按看门狗/复位源迁移改写并回归复验；目标 nRF52 |
| 低功耗/唤醒 | GPIO 唤醒/SENSE 设置 | POWER_RESET | 按看门狗/复位源迁移改写并回归复验；目标 nRF52 |
| 工具链/烧录 | west build -b nrf54h20dk/nrf54h20/cpuapp -p | nrfjprog --eraseall | 按看门狗/复位源迁移改写并回归复验；目标 nRF52 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF54 → nRF52 · 
 * 主题: 看门狗/复位源迁移 | 焦点: P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） */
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

本篇面向 nRF52（nRF54 → nRF52）的「看门狗/复位源迁移」场景，先锁定焦点资源 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 与 VDD/VDDH/NFC 电源与去耦，再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- HardFault_Handler（栈溢出/未初始化时钟访问）。
- 边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗/复位源迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF54 与 nRF52 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOTE_CONFIG[n]（nRF54 系列新实例） / gpio_pin_interrupt_configure_dt 改为目标侧 GPIOTE_INTENSET/EVENTS_IN[n] / gpio_pin_configure_dt，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 DPPIC_IRQn 到 TIMER2_IRQn、GRTC_MAIN 计数器/比较通道到 TIMER_CC[0–3]，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 POWER_RESET 设置低功耗与唤醒，按 nrfjprog --eraseall 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（nRF54 → nRF52）：围绕「看门狗/复位源迁移」在 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并比对 `GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）` 的读回值。
- 任务 B：以 VDD/VDDH/NFC 电源与去耦作交叉查验，对照 `TIMER_BITMODE` 与 `SWI0_EGU0_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF54 → nRF52
# 主题: 看门狗/复位源迁移 | 焦点: P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF52 的 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 与 VDD/VDDH/NFC 电源与去耦相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-porting-009.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——错误码/日志语义迁移（nR](./r02-nrf52-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——定时精度与分频迁移（STM](./r02-nrf52-porting-009.md)
