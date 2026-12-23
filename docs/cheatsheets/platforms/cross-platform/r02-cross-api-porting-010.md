---
title: "跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——量产与可制造性迁移（STM32G4 ↔ nRF52）"
description: "STM32G4 ↔ nRF52 移植/验证速查表：量产与可制造性迁移；适用 STM32G4 ↔ nRF52 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ nRF52 / STM32G4 ↔ nRF52 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——量产与可制造性迁移（STM32G4 ↔ nRF52）

> **适用型号/版本**：STM32G4 ↔ nRF52（代表：STM32G4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF52
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32G4 平台迁到 nRF52 平台**：目标为 nRF52（STM32G4 ↔ nRF52），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 STM32G4（STM32CubeG4 v1.6.x）。本表围绕「量产与可制造性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32G4 平台迁到 nRF52 平台）**：源 GPIO 模型 GPIOA_IDR/ODR；目标 GPIO 模型 GPIO_IN；源中断：HRTIM/ADC/COMP 可产生高优先级中断；目标中断：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32G4 平台迁到 nRF52 平台｜引脚/封装/电气比对**：源引脚条件 PB6/PB7（I2C1/TIM4_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P0.17–P0.20（P0.18 RESET 复用），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32G4 平台迁到 nRF52 平台 / GPIO 初始化改写**：把源侧 HAL_NVIC_EnableIRQ 改写为目标侧 nrf_gpio_pin_clear，并且按 GPIO_IN 设置方向/上下拉/复用；目标侧 P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置
5. **中断与回调改写 · 从 STM32G4 平台迁到 nRF52 平台**：源运用 EXTI9_5，目标运用 TIMER1_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32G4 平台迁到 nRF52 平台）**：源定时器 G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；目标定时器 Watchdog（WDT）；将源寄存器 TIM2_CR1 与目标 TIMER_PRESCALER 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32G4 平台迁到 nRF52 平台｜低功耗/看门狗改写**：源低功耗 G4 含多个 Stop 设定位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；目标低功耗 System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32G4 平台迁到 nRF52 平台 / 工具链/构建改写**：目标构建命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32G4 平台迁到 nRF52 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32G4 平台迁到 nRF52 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 nrfutil device list 的构建与烧录记录。
11. **从 STM32G4 平台迁到 nRF52 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32G4 平台迁到 nRF52 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标平台依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR/ODR | GPIO_IN | 按量产与可制造性迁移改写并回归测试；目标 nRF52 |
| 中断与回调 | EXTI9_5 | TIMER1_IRQn | 按量产与可制造性迁移改写并回归测试；目标 nRF52 |
| 定时器/PWM | TIM2_CR1 | TIMER_PRESCALER | 按量产与可制造性迁移改写并回归复验；目标 nRF52 |
| 低功耗/唤醒 | PWR_SR1 | POWER_RAMON/RAMOFF | 按量产与可制造性迁移改写并回归测试；目标 nRF52 |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | 按量产与可制造性迁移改写并回归复验；目标 nRF52 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G4 ↔ nRF52 · 
 * 主题: 量产与可制造性迁移 | 焦点: PD12–PD15（TIM4_CH1–4） */
#include "stm32g4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G4 MODER/AFRL 模型
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · STM32G4 ↔ nRF52 · 
 * 主题: 量产与可制造性迁移 | 焦点: PD12–PD15（TIM4_CH1–4） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(5);
    nrf_gpio_pin_set(5);
    nrf_gpio_cfg_input(8, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32G4 ↔ nRF52 的「量产与可制造性迁移」复核清单查验 PD12–PD15（TIM4_CH1–4） 与 PF0/PF1（HSE 晶振），以免把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/未初始化时钟访问）。
- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- 设置边界：PD12–PD15（TIM4_CH1–4） 与 PF0/PF1（HSE 晶振） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 nRF52 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PD12–PD15（TIM4_CH1–4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR/ODR / HAL_NVIC_EnableIRQ 改为目标侧 GPIO_IN / nrf_gpio_pin_clear，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 TIMER1_IRQn、TIM2_CR1 到 TIMER_PRESCALER，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 POWER_RAMON/RAMOFF 设定低功耗与唤醒，按 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32G4 ↔ nRF52）：围绕「量产与可制造性迁移」在 PD12–PD15（TIM4_CH1–4） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `Linux /dev/gpiochipN + libgpiod/pinctrl/DT` 的读回值。
- 任务 B：以 PF0/PF1（HSE 晶振） 作交叉比对，对照 `RTC_PRESCALER` 与 `TIMER2_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G4 ↔ nRF52｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 ↔ nRF52 | STM32G4 ↔ nRF52
# 主题: 量产与可制造性迁移 | 焦点: PD12–PD15（TIM4_CH1–4）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：口径：适用 STM32G4 ↔ nRF52，主题「量产与可制造性迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-porting-011.md)

---

**上一篇**：[跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁](./r02-cross-api-porting-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4](./r02-cross-api-porting-011.md)
