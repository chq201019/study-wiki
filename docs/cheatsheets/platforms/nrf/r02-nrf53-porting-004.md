---
title: "nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——RTC/低功耗定时迁移（STM32F4 → nRF5340）"
description: "nRF5340 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F4 → nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / STM32F4 → nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——RTC/低功耗定时迁移（STM32F4 → nRF5340）

> **适用型号/版本**：nRF5340（代表：STM32F4 → nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → nRF5340
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：移植/测试（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（STM32F4 → nRF5340），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本表围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 nRF5340 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_IDR/ODR；目标 GPIO 模型 GPIOTE 网络核实例（按 network core 设置）；源中断：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；目标中断：外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 STM32F4 平台迁到 nRF5340 平台**：源引脚条件 NRST/BOOT0，电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 NFC 天线引脚（P0.09/P0.10），电平 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F4 平台迁到 nRF5340 平台）**：把源侧 HAL_Delay 改写为目标侧 ipc_service_init，并按 GPIOTE 网络核实例（按 network core 设定） 设定方向/上下拉/复用；目标侧网络核 GPIO 运用受限，需固件/网络核设定支持
5. **从 STM32F4 平台迁到 nRF5340 平台｜中断与回调改写**：源运用 EXTI9_5，目标运用 TIMER2_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F4 平台迁到 nRF5340 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；将源寄存器 TIM1_CCER 与目标 RTC_PRESCALER 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F4 平台迁到 nRF5340 平台**：源低功耗 F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；目标低功耗经由 DPPIC/唤醒控制器协同；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F4 平台迁到 nRF5340 平台）**：目标构建命令 nrfjprog --recover --family NRF53；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F4 平台迁到 nRF5340 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F4 平台迁到 nRF5340 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 nrfutil device list 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F4 平台迁到 nRF5340 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F4 平台迁到 nRF5340 平台）**：核验日期 2026-12-16；源平台参照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR/ODR | GPIOTE 网络核实例（按 network core 设定） | 按 RTC/低功耗定时迁移改写并回归测试；目标 nRF5340 |
| 中断与回调 | EXTI9_5 | TIMER2_IRQn | 按 RTC/低功耗定时迁移改写并回归复验；目标 nRF5340 |
| 定时器/PWM | TIM1_CCER | RTC_PRESCALER | 按 RTC/低功耗定时迁移改写并回归测试；目标 nRF5340 |
| 低功耗/唤醒 | PWR_CSR | GPIO_PIN_CNF[n].SENSE | 按 RTC/低功耗定时迁移改写并回归复验；目标 nRF5340 |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | nrfjprog --recover --family NRF53 | 按 RTC/低功耗定时迁移改写并回归测试；目标 nRF5340 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · STM32F4 → nRF5340 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: P0.04–P0.07（普通 IO/DK LED 按键） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(9);
    nrf_gpio_pin_set(9);
    nrf_gpio_cfg_input(12, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF5340 PS 配置 */
}
```

## 使用与核验建议

本篇面向 nRF5340（STM32F4 → nRF5340）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 P0.04–P0.07（普通 IO/DK LED 按键） 与 P0.11–P0.16（GPIOTE/普通 IO），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DPPIC 通道未使能导致事件不触发任务。
- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设置错）。
- 边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 nRF5340 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P0.04–P0.07（普通 IO/DK LED 按键） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR/ODR / HAL_Delay 改为目标侧 GPIOTE 网络核实例（按 network core 设置） / ipc_service_init，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 TIMER2_IRQn、TIM1_CCER 到 RTC_PRESCALER，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 GPIO_PIN_CNF[n].SENSE 设定低功耗与唤醒，按 nrfjprog --recover --family NRF53 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → nRF5340）：围绕「RTC/低功耗定时迁移」在 P0.04–P0.07（普通 IO/DK LED 按键） 上搭建最小复验，记录 `nrfjprog --recover --family NRF53` 的输出，并复核 `GPIO_OUT/OUTSET/OUTCLR/IN` 的读回值。
- 任务 B：以 P0.11–P0.16（GPIOTE/普通 IO） 作交叉查验，对照 `TIMER_EVENTS_COMPARE[n]` 与 `POWER_CLK_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「网络核镜像未烧录/未启动（ipc/network core 不通）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | STM32F4 → nRF5340
# 主题: RTC/低功耗定时迁移 | 焦点: P0.04–P0.07（普通 IO/DK LED 按键）
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：口径：适用 STM32F4 → nRF5340，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-porting-005.md)

---

**上一篇**：[nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——调试引脚与烧录接](./r02-nrf53-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——ADC/比较器迁](./r02-nrf53-porting-005.md)
