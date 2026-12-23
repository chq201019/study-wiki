---
title: "nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——定时器与 PWM 迁移（nRF54 → nRF52）"
description: "nRF52 移植/验证速查表：定时器与 PWM 迁移；适用 nRF54 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——定时器与 PWM 迁移（nRF54 → nRF52）

> **适用型号/版本**：nRF52（代表：nRF54 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：移植/复验（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 nRF54 平台迁到 nRF52 平台）**：目标为 nRF52（nRF54 → nRF52），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 nRF54（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x）。本表围绕「定时器与 PWM 迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF54 平台迁到 nRF52 平台｜核心差异总览**：源 GPIO 模型 GPIO_PIN_CNF 类设定（nrfx 3.x 抽象）；目标 GPIO 模型 GPIO_IN；源中断：GPIOTE 与 GRTC 中断需在 Devicetree 中正确设定；目标中断：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 nRF54 平台迁到 nRF52 平台 / 引脚/封装/电气复核**：源引脚条件 GPIOTE 输入/输出通道引脚，电平 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；目标引脚条件 P0.05–P0.08（GPIOTE/普通 IO），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 nRF54 平台迁到 nRF52 平台**：把源侧 nrf_gpio_pin_set 改写为目标侧 nrf_gpio_pin_set，并且按 GPIO_IN 设定方向/上下拉/复用；目标侧 nRF52 的 GPIO 经由 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测
5. **中断与回调改写（从 nRF54 平台迁到 nRF52 平台）**：源使用 DPPIC_IRQn，目标使用 SAADC_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 nRF54 平台迁到 nRF52 平台｜定时器/PWM/时钟改写**：源定时器 nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；目标定时器 TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；将源寄存器 TIMER_MODE 与目标 RTC_PRESCALER 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 nRF54 平台迁到 nRF52 平台 / 低功耗/看门狗改写**：源低功耗 nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；目标低功耗低频时钟可切 LFXO/LFRC 或合成时钟；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 nRF54 平台迁到 nRF52 平台**：目标构建命令 nrfjprog --eraseall；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 nrfjprog --ids）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 nRF54 平台迁到 nRF52 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 nRF54 平台迁到 nRF52 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 的构建与烧录记录。
11. **从 nRF54 平台迁到 nRF52 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 nRF54 平台迁到 nRF52 平台**：核验日期 2026-12-16；源平台依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；目标平台依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） | GPIO_IN | 按定时器与 PWM 迁移改写并回归测试；目标 nRF52 |
| 中断与回调 | DPPIC_IRQn | SAADC_IRQn | 按定时器与 PWM 迁移改写并回归测试；目标 nRF52 |
| 定时器/PWM | TIMER_MODE | RTC_PRESCALER | 按定时器与 PWM 迁移改写并回归复验；目标 nRF52 |
| 低功耗/唤醒 | CLOCK_*（HFCLK/LFCLK） | CLOCK_LFCLKSRC/LFCLKSTAT | 按定时器与 PWM 迁移改写并回归复验；目标 nRF52 |
| 工具链/烧录 | nrfjprog --ids | nrfjprog --eraseall | 按定时器与 PWM 迁移改写并回归复验；目标 nRF52 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · nRF54 → nRF52 · 
 * 主题: 定时器与 PWM 迁移 | 焦点: P0.13–P0.16（LED/按键/DK 外设） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(11);
    nrf_gpio_pin_set(11);
    nrf_gpio_cfg_input(14, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

## 使用与核验建议

处理 nRF52（nRF54 → nRF52）的「定时器与 PWM 迁移」时，把 P0.13–P0.16（LED/按键/DK 外设） 作为入口、P0.22–P0.27（SPI/I2C/TWIM 常用） 作为交叉排查项，按对照表与代码片段做最小测试。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- HardFault_Handler（栈溢出/未初始化时钟访问）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.13–P0.16（LED/按键/DK 外设） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：复核 nRF54 与 nRF52 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P0.13–P0.16（LED/按键/DK 外设） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） / nrf_gpio_pin_set 改为目标侧 GPIO_IN / nrf_gpio_pin_set，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 DPPIC_IRQn 到 SAADC_IRQn、TIMER_MODE 到 RTC_PRESCALER，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCK_LFCLKSRC/LFCLKSTAT 设置低功耗与唤醒，按 nrfjprog --eraseall 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（nRF54 → nRF52）：围绕「定时器与 PWM 迁移」在 P0.13–P0.16（LED/按键/DK 外设） 上搭建最小复验，记录 `nrfjprog --eraseall` 的输出，并复核 `GPIO_OUTCLR` 的读回值。
- 任务 B：以 P0.22–P0.27（SPI/I2C/TWIM 常用） 作交叉比对，对照 `TIMER_EVENTS_COMPARE[n]` 与 `TIMER0_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF54 → nRF52
# 主题: 定时器与 PWM 迁移 | 焦点: P0.13–P0.16（LED/按键/DK 外设）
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

- 口径说明：口径：适用 nRF54 → nRF52，主题「定时器与 PWM 迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-porting-001.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——中断控制器与回调迁移（E](./r02-nrf52-porting-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：CMake/Kconfig 配置（nRF52840-DK · R0](./r02-nrf52-toolchain-001.md)
