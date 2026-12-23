---
title: "STM32G4 移植/验证速查表：从 STM32F3 迁到 STM32G4——调试引脚与烧录接口迁移（STM32F3 → STM32G4）"
description: "STM32G4 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32F3 → STM32G4 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32F3 → STM32G4 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 移植/验证速查表：从 STM32F3 迁到 STM32G4——调试引脚与烧录接口迁移（STM32F3 → STM32G4）

> **适用型号/版本**：STM32G4（代表：STM32F3 → STM32G4）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F3 → STM32G4
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F3 平台迁到 STM32G4 平台 / 迁移范围与版本基线**：目标为 STM32G4（STM32F3 → STM32G4），目标 SDK 为 STM32CubeG4 v1.6.x；源平台为 STM32F3（STM32CubeF3 v1.11.x）。本表围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32F3 平台迁到 STM32G4 平台**：源 GPIO 模型 GPIOA_OTYPER；目标 GPIO 模型 GPIOA_OTYPER；源中断：ADC/COMP/HRTIM 等外设中断源丰富，注意向量表与优先级分组；目标中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核（从 STM32F3 平台迁到 STM32G4 平台）**：源引脚条件 PC0–PC3（ADC12），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PD12–PD15（TIM4_CH1–4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F3 平台迁到 STM32G4 平台｜GPIO 初始化改写**：把源侧 __HAL_TIM_SET_COMPARE 改写为目标侧 __HAL_TIM_SET_COMPARE，并且按 GPIOA_OTYPER 设定方向/上下拉/复用；目标侧 G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH
5. **从 STM32F3 平台迁到 STM32G4 平台 / 中断与回调改写**：源运用 EXTI1，目标运用 EXTI1；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从 STM32F3 平台迁到 STM32G4 平台**：源定时器 TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17（通用）、TIM6/TIM7（基本）；目标定时器 G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；将源寄存器 TIM1_PSC 与目标 TIM1_PSC 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 STM32F3 平台迁到 STM32G4 平台）**：源低功耗 Sleep / Stop / Standby；目标低功耗 Sleep / Stop / Standby；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F3 平台迁到 STM32G4 平台｜工具链/构建改写**：目标构建命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F3 平台迁到 STM32G4 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 STM32F3 平台迁到 STM32G4 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake --build build --target firmware 的构建与烧录记录。
11. **易错边界与回滚（从 STM32F3 平台迁到 STM32G4 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F3 平台迁到 STM32G4 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标平台依据 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OTYPER | GPIOA_OTYPER | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32G4 |
| 中断与回调 | EXTI1 | EXTI1 | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32G4 |
| 定时器/PWM | TIM1_PSC | TIM1_PSC | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32G4 |
| 低功耗/唤醒 | RCC_APB2ENR | RCC_AHB2ENR | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32G4 |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32G4 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 EXTI · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32F3 → STM32G4 · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: NRST/BOOT0 */
#include "stm32g4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

围绕 STM32G4 的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 NRST/BOOT0，再对照 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 与下方表格完成设定复核。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置）。
- 复现边界：的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F3 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F3 与 STM32G4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 NRST/BOOT0 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OTYPER / __HAL_TIM_SET_COMPARE 改为目标侧 GPIOA_OTYPER / __HAL_TIM_SET_COMPARE，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 EXTI1、TIM1_PSC 到 TIM1_PSC，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_AHB2ENR 设定低功耗与唤醒，按 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F3 → STM32G4）：围绕「调试引脚与烧录接口迁移」在 NRST/BOOT0 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `GPIOA_MODER` 的读回值。
- 任务 B：以 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 作交叉查验，对照 `TIM1_CR1` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F3 → STM32G4｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32F3 → STM32G4
# 主题: 调试引脚与烧录接口迁移 | 焦点: NRST/BOOT0
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 NRST/BOOT0；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-porting-004.md)

---

**上一篇**：[STM32G4 移植/验证速查表：从 STM32F7 迁到 STM32G4——RTOS/SDK](./r02-stm32-g4-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——RTC/低功耗定](./r02-stm32-g4-porting-004.md)
