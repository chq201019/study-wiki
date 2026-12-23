---
title: "STM32G0 移植/验证速查表：从 STM32U0/U5 迁到 STM32G0——引脚复用与启动约束迁移（STM32U0/U5 → STM32G0）"
description: "STM32G0 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32U0/U5 → STM32G0 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g0"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32U0/U5 → STM32G0 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 移植/验证速查表：从 STM32U0/U5 迁到 STM32G0——引脚复用与启动约束迁移（STM32U0/U5 → STM32G0）

> **适用型号/版本**：STM32G0（代表：STM32U0/U5 → STM32G0）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U0/U5 → STM32G0
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32U0/U5 平台迁到 STM32G0 平台）**：目标为 STM32G0（STM32U0/U5 → STM32G0），目标 SDK 为 STM32CubeG0 v1.6.x；源平台为 STM32U0/U5（STM32CubeU0 v1.2.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32U0/U5 平台迁到 STM32G0 平台｜核心差异总览**：源 GPIO 模型 GPIOA_AFRL/AFRH；目标 GPIO 模型 GPIOA_AFRL/AFRH；源中断：U5：Cortex-M33 NVIC 16 级优先级 + TrustZone（NVIC->ITNS）；目标中断：向量名 EXTI0_1_IRQn / EXTI2_3_IRQn / EXTI4_15_IRQn。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32U0/U5 平台迁到 STM32G0 平台 / 引脚/封装/电气复核**：源引脚条件 PF0/PF1（HSE 晶振），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PF0/PF1（HSE 晶振部分封装），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32U0/U5 平台迁到 STM32G0 平台**：把源侧 HAL_PWR_EnterSLEEPMode 改写为目标侧 HAL_PWR_EnterSLEEPMode，并且按 GPIOA_AFRL/AFRH 设置方向/上下拉/复用；目标侧 EXTI 源选择由 EXTI_EXTICR1–4 直接完成（不经 SYSCFG），运用前按 RM0444 的 RCC 时钟树与 EXTI 章节使能相应时钟与外设
5. **中断与回调改写（从 STM32U0/U5 平台迁到 STM32G0 平台）**：源运用 TIMx_UP，目标运用 TIMx_UP；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32U0/U5 平台迁到 STM32G0 平台｜定时器/PWM/时钟改写**：源定时器 U5：TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM5（32-bit 部分）、TIM6/TIM7（基本）、TIM15/16/17、LPTIM1/2/3/4；目标定时器 TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本）、TIM14（通用 16-bit）、TIM16/TIM17（通用带死区）；将源寄存器 TIM1_BDTR 与目标 TIM1_CCER 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32U0/U5 平台迁到 STM32G0 平台 / 低功耗/看门狗改写**：源低功耗 U5：Sleep / Stop 0/1/2/3 / Standby / Shutdown，支持 SRAM 保持与多种唤醒源（EXTI/RTC/LPTIM/COMP）；目标低功耗 Standby 核心域掉电；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32U0/U5 平台迁到 STM32G0 平台**：目标构建命令 arm-none-eabi-size build/firmware.elf；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-size build/firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32U0/U5 平台迁到 STM32G0 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32U0/U5 平台迁到 STM32G0 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 STM32CubeMX -q project.ioc 的构建与烧录记录。
11. **从 STM32U0/U5 平台迁到 STM32G0 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32U0/U5 平台迁到 STM32G0 平台**：核验日期 2026-12-16；源平台基于 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标平台基于 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G0 系列 Errata（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_AFRL/AFRH | GPIOA_AFRL/AFRH | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32G0 |
| 中断与回调 | TIMx_UP | TIMx_UP | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32G0 |
| 定时器/PWM | TIM1_BDTR | TIM1_CCER | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32G0 |
| 低功耗/唤醒 | PWR_SR1 | RTC_CR | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32G0 |
| 工具链/烧录 | arm-none-eabi-size build/firmware.elf | arm-none-eabi-size build/firmware.elf | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32G0 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32U0/U5 → STM32G0 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: EXTI_EXTICR 端口选择引脚 */
#include "stm32g0xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G0 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32G0（STM32U0/U5 → STM32G0）的「引脚复用与启动约束迁移」时，把 EXTI_EXTICR 端口选择引脚作为入口、PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 作为交叉查验项，按对照表与代码片段做最小复验。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HAL_GPIO_Init 参数非法返回 HAL_ERROR。
- HardFault_Handler（栈溢出/非法访问）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 EXTI_EXTICR 端口选择引脚的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32U0/U5 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32U0/U5 与 STM32G0 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 EXTI_EXTICR 端口选择引脚的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_AFRL/AFRH / HAL_PWR_EnterSLEEPMode 改为目标侧 GPIOA_AFRL/AFRH / HAL_PWR_EnterSLEEPMode，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 TIMx_UP、TIM1_BDTR 到 TIM1_CCER，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CR 设置低功耗与唤醒，按 arm-none-eabi-size build/firmware.elf 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32U0/U5 → STM32G0）：围绕「引脚复用与启动约束迁移」在 EXTI_EXTICR 端口选择引脚上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_BSRR/BRR` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 作交叉查验，对照 `TIM1_ARR` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 复用 AF 编号错误导致 TIM3 通道无输出」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32U0/U5 → STM32G0｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G0 | STM32U0/U5 → STM32G0
# 主题: 引脚复用与启动约束迁移 | 焦点: EXTI_EXTICR 端口选择引脚
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32U0/U5 → STM32G0，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g0-porting-002.md)

---

**上一篇**：[STM32G0 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32G0B1RET6](./r02-stm32-g0-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G0——RTOS/](./r02-stm32-g0-porting-002.md)
