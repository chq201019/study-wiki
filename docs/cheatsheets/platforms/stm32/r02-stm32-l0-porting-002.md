---
title: "STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——RTOS/SDK 适配迁移（STM32F0 → STM32L0）"
description: "STM32L0 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32F0 → STM32L0 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32F0 → STM32L0 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——RTOS/SDK 适配迁移（STM32F0 → STM32L0）

> **适用型号/版本**：STM32L0（代表：STM32F0 → STM32L0）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F0 → STM32L0
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F0 平台迁到 STM32L0 平台**：目标为 STM32L0（STM32F0 → STM32L0），目标 SDK 为 STM32CubeL0 v1.12.x；源平台为 STM32F0（STM32CubeF0 v1.11.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F0 平台迁到 STM32L0 平台）**：源 GPIO 模型 GPIOA_BSRR/BRR；目标 GPIO 模型 GPIOA_BSRR/BRR；源中断：Cortex-M0 NVIC：32 个外部中断，4 级优先级（2 bit，仅高 2 位有效）；目标中断：向量名 EXTI0_1_IRQn / EXTI2_3_IRQn / EXTI4_15_IRQn。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F0 平台迁到 STM32L0 平台｜引脚/封装/电气比对**：源引脚条件 GPIO port A/B/C/D/F 按封装可用引脚，电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 RTC 唤醒引脚（WKUP），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F0 平台迁到 STM32L0 平台 / GPIO 初始化改写**：把源侧 HAL_RCC_OscConfig 改写为目标侧 HAL_RCC_OscConfig，并且按 GPIOA_BSRR/BRR 设定方向/上下拉/复用；目标侧低功耗下 GPIO 保持与上下拉设定影响漏电，未用引脚应设定为模拟输入或确定电平
5. **中断与回调改写 · 从 STM32F0 平台迁到 STM32L0 平台**：源运用 TIMx_UP，目标运用 TIMx_UP；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32F0 平台迁到 STM32L0 平台）**：源定时器 TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本定时器）、TIM14/16/17（通用 16-bit）；目标定时器 LPTIM1（32-bit 低功耗定时器，Stop 模式可工作）；将源寄存器 TIM1_CCMR1 与目标 TIM21_CCMR1 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F0 平台迁到 STM32L0 平台｜低功耗/看门狗改写**：源低功耗 Standby 下核心域掉电，唤醒等同复位；目标低功耗 L0 支持 BOR/PVD 超低功耗电压监测；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F0 平台迁到 STM32L0 平台 / 工具链/构建改写**：目标构建命令 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32F0 平台迁到 STM32L0 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32F0 平台迁到 STM32L0 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-size build/firmware.elf 的构建与烧录记录。
11. **从 STM32F0 平台迁到 STM32L0 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F0 平台迁到 STM32L0 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR/BRR | GPIOA_BSRR/BRR | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32L0 |
| 中断与回调 | TIMx_UP | TIMx_UP | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32L0 |
| 定时器/PWM | TIM1_CCMR1 | TIM21_CCMR1 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32L0 |
| 低功耗/唤醒 | RTC_CR | RCC_CSR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32L0 |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32L0 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 TIM · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · STM32F0 → STM32L0 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） */
#include "stm32l0xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM2->PSC = 99;
    TIM2->ARR = 1499;
    TIM2->CCR1 = 460;
    TIM2->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM2->CCER |= 1U;              /* CC1E */
    TIM2->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F0 → STM32L0 的「RTOS/SDK 适配迁移」比对清单查验 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 PA13/PA14（SWD），以免把其他系列或旧版本的设定套用到本页对象。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 MSI 未恢复导致 UART 波特率错误。
- IWDG 复位（喂狗超时）。
- GPIO 未用引脚悬空导致低功耗电流偏高。
- 设置边界：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 PA13/PA14（SWD） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F0 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F0 与 STM32L0 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR/BRR / HAL_RCC_OscConfig 改为目标侧 GPIOA_BSRR/BRR / HAL_RCC_OscConfig，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 TIMx_UP、TIM1_CCMR1 到 TIM21_CCMR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_CSR 设定低功耗与唤醒，按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F0 → STM32L0）：围绕「RTOS/SDK 适配迁移」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PA13/PA14（SWD） 作交叉排查，对照 `TIM21_CCMR1` 与 `EXTI3` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F0 → STM32L0｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L0 | STM32F0 → STM32L0
# 主题: RTOS/SDK 适配迁移 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32L0 的 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 PA13/PA14（SWD） 相关数据来自 ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32CubeL0 v1.12.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l0-porting-003.md)

---

**上一篇**：[STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——引脚复用与启动约束](./r02-stm32-l0-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 移植/验证速查表：从 STM32U0/U5 迁到 STM32L0——调试引脚与烧](./r02-stm32-l0-porting-003.md)
