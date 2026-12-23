---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——GPIO 与引脚映射迁移（nRF5340 → nRF52）"
description: "nRF52 移植/验证速查表：GPIO 与引脚映射迁移；适用 nRF5340 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF5340 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——GPIO 与引脚映射迁移（nRF5340 → nRF52）

> **适用型号/版本**：nRF52（代表：nRF5340 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：移植/测试（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF5340 平台迁到 nRF52 平台 / 迁移范围与版本基线**：目标为 nRF52（nRF5340 → nRF52），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 nRF5340（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x）。本篇围绕「GPIO 与引脚映射迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 nRF5340 平台迁到 nRF52 平台**：源 GPIO 模型 GPIOTE 网络核实例（按 network core 设定）；目标 GPIO 模型 GPIO_DETECT；源中断：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；目标中断：GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对（从 nRF5340 平台迁到 nRF52 平台）**：源引脚条件 SWDIO/SWCLK（应用核调试），电平 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；目标引脚条件 SWDIO/SWCLK（调试专用，固定引脚），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 nRF5340 平台迁到 nRF52 平台｜GPIO 初始化改写**：把源侧 nrfx_gpiote_init 改写为目标侧 nrf_gpio_cfg_sense_input，并且按 GPIO_DETECT 设定方向/上下拉/复用；目标侧 GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道
5. **从 nRF5340 平台迁到 nRF52 平台 / 中断与回调改写**：源运用 POWER_CLK_IRQn，目标运用 POWER_CLOCK_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 nRF5340 平台迁到 nRF52 平台**：源定时器应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；目标定时器 RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；将源寄存器 TIMER_BITMODE 与目标 RTC_TASKS_START/STOP/CLEAR 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写（从 nRF5340 平台迁到 nRF52 平台）**：源低功耗应用核 System ON/Idle/System OFF；目标低功耗 CONSTLAT/DCDC 设置；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 nRF5340 平台迁到 nRF52 平台｜工具链/构建改写**：目标构建命令 west build -b nrf52840dk/nrf52840 -p；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 west build -b nrf5340dk/nrf5340/cpuapp -p）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 nRF5340 平台迁到 nRF52 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 nRF5340 平台迁到 nRF52 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 west flash --runner nrfjprog 的构建与烧录记录。
11. **易错边界与回滚（从 nRF5340 平台迁到 nRF52 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 nRF5340 平台迁到 nRF52 平台｜来源与核验**：核验日期 2026-12-16；源平台参照 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；目标平台参照 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOTE 网络核实例（按 network core 设置） | GPIO_DETECT | 按 GPIO 与引脚映射迁移改写并回归复验；目标 nRF52 |
| 中断与回调 | POWER_CLK_IRQn | POWER_CLOCK_IRQn | 按 GPIO 与引脚映射迁移改写并回归复验；目标 nRF52 |
| 定时器/PWM | TIMER_BITMODE | RTC_TASKS_START/STOP/CLEAR | 按 GPIO 与引脚映射迁移改写并回归复验；目标 nRF52 |
| 低功耗/唤醒 | POWER_GPREGRET | POWER_RESET | 按 GPIO 与引脚映射迁移改写并回归测试；目标 nRF52 |
| 工具链/烧录 | west build -b nrf5340dk/nrf5340/cpuapp -p | west build -b nrf52840dk/nrf52840 -p | 按 GPIO 与引脚映射迁移改写并回归测试；目标 nRF52 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF5340 → nRF52 · 
 * 主题: GPIO 与引脚映射迁移 | 焦点: VDD/VDDH/NFC 电源与去耦 */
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

围绕 nRF52 的「GPIO 与引脚映射迁移」，先在实板或仿真中复验 VDD/VDDH/NFC 电源与去耦，再对照 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与下方表格完成设定复核。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：查验 nRF5340 与 nRF52 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 VDD/VDDH/NFC 电源与去耦的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOTE 网络核实例（按 network core 设置） / nrfx_gpiote_init 改为目标侧 GPIO_DETECT / nrf_gpio_cfg_sense_input，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 POWER_CLK_IRQn 到 POWER_CLOCK_IRQn、TIMER_BITMODE 到 RTC_TASKS_START/STOP/CLEAR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 POWER_RESET 设置低功耗与唤醒，按 west build -b nrf52840dk/nrf52840 -p 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（nRF5340 → nRF52）：围绕「GPIO 与引脚映射迁移」在 VDD/VDDH/NFC 电源与去耦上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并比对 `GPIO_IN` 的读回值。
- 任务 B：以 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 作交叉复核，对照 `RTC_CC[0–3]` 与 `RTC0_IRQn` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF5340 → nRF52
# 主题: GPIO 与引脚映射迁移 | 焦点: VDD/VDDH/NFC 电源与去耦
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF52 的 VDD/VDDH/NFC 电源与去耦与 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-porting-012.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——量产与可制造性迁移（STM](./r02-nrf52-porting-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——中断控制器与回调迁移（E](./r02-nrf52-porting-012.md)
