---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——RTOS/SDK 适配迁移（ESP32-S3 → nRF52）"
description: "nRF52 移植/验证速查表：RTOS/SDK 适配迁移；适用 ESP32-S3 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / ESP32-S3 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——RTOS/SDK 适配迁移（ESP32-S3 → nRF52）

> **适用型号/版本**：nRF52（代表：ESP32-S3 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：移植/复验（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ESP32-S3 平台迁到 nRF52 平台**：目标为 nRF52（ESP32-S3 → nRF52），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本表围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ESP32-S3 平台迁到 nRF52 平台）**：源 GPIO 模型 IO_MUX_GPIOx_REG；目标 GPIO 模型 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）；源中断：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；目标中断：GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 nRF52 平台｜引脚/封装/电气比对**：源引脚条件 GPIO1/GPIO2（ADC1/普通 IO），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 P0.17–P0.20（P0.18 RESET 复用），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ESP32-S3 平台迁到 nRF52 平台 / GPIO 初始化改写**：把源侧 ledc_set_duty 改写为目标侧 nrfx_gpiote_in_event_enable，并按 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 设置方向/上下拉/复用；目标侧 nRF52 的 GPIO 经由 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测
5. **中断与回调改写 · 从 ESP32-S3 平台迁到 nRF52 平台**：源使用 RTC WDT，目标使用 TIMER1_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 ESP32-S3 平台迁到 nRF52 平台）**：源定时器 S3 另有 LP 定时器与 esp_timer；目标定时器 TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；将源寄存器 TIMG_RTCCALICFG_REG 与目标 TIMER_PRESCALER 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 ESP32-S3 平台迁到 nRF52 平台｜低功耗/看门狗改写**：源低功耗 ULP-RISC-V 协处理器可在低功耗域运行；目标低功耗 CONSTLAT/DCDC 设定；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ESP32-S3 平台迁到 nRF52 平台 / 工具链/构建改写**：目标构建命令 west build -b nrf52840dk/nrf52840 -p；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 idf.py set-target esp32s3）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 ESP32-S3 平台迁到 nRF52 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 ESP32-S3 平台迁到 nRF52 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 west flash --runner nrfjprog 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 nRF52 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ESP32-S3 平台迁到 nRF52 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | IO_MUX_GPIOx_REG | GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF52 |
| 中断与回调 | RTC WDT | TIMER1_IRQn | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF52 |
| 定时器/PWM | TIMG_RTCCALICFG_REG | TIMER_PRESCALER | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF52 |
| 低功耗/唤醒 | RTC_GPIO_ENABLE_W1TS_REG | CLOCK_LFCLKSRC/LFCLKSTAT | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF52 |
| 工具链/烧录 | idf.py set-target esp32s3 | west build -b nrf52840dk/nrf52840 -p | 按 RTOS/SDK 适配迁移改写并回归测试；目标 nRF52 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · ESP32-S3 → nRF52 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: SWDIO/SWCLK（调试专用，固定引脚） */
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

阅读本篇后可直接按 ESP32-S3 → nRF52 的「RTOS/SDK 适配迁移」复核清单查验 SWDIO/SWCLK（调试专用，固定引脚） 与 SWDIO/SWCLK（调试，固定引脚），以免把其他系列或旧版本的设置套用到本篇对象。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- 设定边界：SWDIO/SWCLK（调试专用，固定引脚） 与 SWDIO/SWCLK（调试，固定引脚） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 nRF52 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 SWDIO/SWCLK（调试专用，固定引脚） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 IO_MUX_GPIOx_REG / ledc_set_duty 改为目标侧 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） / nrfx_gpiote_in_event_enable，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 RTC WDT 到 TIMER1_IRQn、TIMG_RTCCALICFG_REG 到 TIMER_PRESCALER，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCK_LFCLKSRC/LFCLKSTAT 设置低功耗与唤醒，按 west build -b nrf52840dk/nrf52840 -p 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → nRF52）：围绕「RTOS/SDK 适配迁移」在 SWDIO/SWCLK（调试专用，固定引脚） 上搭建最小测试，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并比对 `GPIO_DETECT` 的读回值。
- 任务 B：以 SWDIO/SWCLK（调试，固定引脚） 作交叉查验，对照 `TIMER_MODE` 与 `PPI 无独立中断（事件经任务联动）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）」边界场景，按本页定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | ESP32-S3 → nRF52
# 主题: RTOS/SDK 适配迁移 | 焦点: SWDIO/SWCLK（调试专用，固定引脚）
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

- 口径说明：核验口径：nRF52 的 SWDIO/SWCLK（调试专用，固定引脚） 与 SWDIO/SWCLK（调试，固定引脚） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-porting-003.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——引脚复用与启动约束迁移（S](./r02-nrf52-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——调试引脚与烧录接口迁移（S](./r02-nrf52-porting-003.md)
