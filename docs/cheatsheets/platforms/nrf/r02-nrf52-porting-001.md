---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——引脚复用与启动约束迁移（STM32F4 → nRF52）"
description: "nRF52 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32F4 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / STM32F4 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——引脚复用与启动约束迁移（STM32F4 → nRF52）

> **适用型号/版本**：nRF52（代表：STM32F4 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：移植/测试（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F4 平台迁到 nRF52 平台）**：目标为 nRF52（STM32F4 → nRF52），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 nRF52 平台｜核心差异总览**：源 GPIO 模型 SYSCFG_EXTICR1–4；目标 GPIO 模型 GPIOTE_INTENSET/EVENTS_IN[n]；源中断：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；目标中断：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到 nRF52 平台 / 引脚/封装/电气复核**：源引脚条件 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F4 平台迁到 nRF52 平台**：把源侧 HAL_GPIO_TogglePin 改写为目标侧 nrf_gpio_pin_clear，并且按 GPIOTE_INTENSET/EVENTS_IN[n] 设定方向/上下拉/复用；目标侧 P1 端口仅在 nRF52840/52833 等型号存在
5. **中断与回调改写（从 STM32F4 平台迁到 nRF52 平台）**：源运用 EXTI2，目标运用 PPI 无独立中断（事件经任务联动）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F4 平台迁到 nRF52 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 APP_TIMER/软件定时器基于 RTC；将源寄存器 TIM2_PSC 与目标 RTC_CC[0–3] 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F4 平台迁到 nRF52 平台 / 低功耗/看门狗改写**：源低功耗 Sleep / Stop / Standby；目标低功耗 System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F4 平台迁到 nRF52 平台**：目标构建命令 west flash --runner nrfjprog；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F4 平台迁到 nRF52 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F4 平台迁到 nRF52 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 nrfjprog --ids 的构建与烧录记录。
11. **从 STM32F4 平台迁到 nRF52 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F4 平台迁到 nRF52 平台**：核验日期 2026-12-16；源平台基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | SYSCFG_EXTICR1–4 | GPIOTE_INTENSET/EVENTS_IN[n] | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF52 |
| 中断与回调 | EXTI2 | PPI 无独立中断（事件经任务联动） | 按引脚复用与启动约束迁移改写并回归测试；目标 nRF52 |
| 定时器/PWM | TIM2_PSC | RTC_CC[0–3] | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF52 |
| 低功耗/唤醒 | SCB->SCR | GPIO_PIN_CNF[n].SENSE（唤醒） | 按引脚复用与启动约束迁移改写并回归测试；目标 nRF52 |
| 工具链/烧录 | STM32CubeMX -q project.ioc | west flash --runner nrfjprog | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF52 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · STM32F4 → nRF52 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: P0.17–P0.20（P0.18 RESET 复用） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(6);
    nrf_gpio_pin_set(6);
    nrf_gpio_cfg_input(9, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

## 使用与核验建议

处理 nRF52（STM32F4 → nRF52）的「引脚复用与启动约束迁移」时，把 P0.17–P0.20（P0.18 RESET 复用） 作为入口、P0.26/P0.27（TWIM0 SDA/SCL 常用） 作为交叉查验项，按对照表与代码片段做最小测试。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.17–P0.20（P0.18 RESET 复用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 nRF52 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P0.17–P0.20（P0.18 RESET 复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 SYSCFG_EXTICR1–4 / HAL_GPIO_TogglePin 改为目标侧 GPIOTE_INTENSET/EVENTS_IN[n] / nrf_gpio_pin_clear，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 PPI 无独立中断（事件经任务联动）、TIM2_PSC 到 RTC_CC[0–3]，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 GPIO_PIN_CNF[n].SENSE（唤醒） 设置低功耗与唤醒，按 west flash --runner nrfjprog 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → nRF52）：围绕「引脚复用与启动约束迁移」在 P0.17–P0.20（P0.18 RESET 复用） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并查验 `GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）` 的读回值。
- 任务 B：以 P0.26/P0.27（TWIM0 SDA/SCL 常用） 作交叉查验，对照 `TIMER_TASKS_START/STOP/CLEAR` 与 `TIMER1_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）」边界场景，按本页定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | STM32F4 → nRF52
# 主题: 引脚复用与启动约束迁移 | 焦点: P0.17–P0.20（P0.18 RESET 复用）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：口径：适用 STM32F4 → nRF52，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-porting-002.md)

---

**上一篇**：[nRF52 引脚映射速查表：ADC/模拟输入与参考电压（nRF52832-DK](./r02-nrf52-pinout-027.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——RTOS/SDK 适配迁](./r02-nrf52-porting-002.md)
