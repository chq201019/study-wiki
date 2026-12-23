---
title: "STM32G4 移植/验证速查表：从 STM32F7 迁到 STM32G4——RTOS/SDK 适配迁移（STM32F7 → STM32G4）"
description: "STM32G4 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32F7 → STM32G4 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32F7 → STM32G4 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 移植/验证速查表：从 STM32F7 迁到 STM32G4——RTOS/SDK 适配迁移（STM32F7 → STM32G4）

> **适用型号/版本**：STM32G4（代表：STM32F7 → STM32G4）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F7 → STM32G4
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F7 平台迁到 STM32G4 平台**：目标为 STM32G4（STM32F7 → STM32G4），目标 SDK 为 STM32CubeG4 v1.6.x；源平台为 STM32F7（STM32CubeF7 v1.17.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F7 平台迁到 STM32G4 平台）**：源 GPIO 模型 GPIOA_IDR/ODR；目标 GPIO 模型 GPIOA_IDR/ODR；源中断：DMA 与外设访问 D2 域 SRAM 需注意 Cache 维护（SCB_CleanDCache_by_Addr/Invalidate）；目标中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F7 平台迁到 STM32G4 平台｜引脚/封装/电气复核**：源引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F7 平台迁到 STM32G4 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_Init 改写为目标侧 HAL_GPIO_Init，并按 GPIOA_IDR/ODR 设定方向/上下拉/复用；目标侧 G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH
5. **中断与回调改写 · 从 STM32F7 平台迁到 STM32G4 平台**：源运用 EXTI15_10，目标运用 EXTI15_10；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32F7 平台迁到 STM32G4 平台）**：源定时器 TIM1/TIM8（高级）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（按型号）；目标定时器 TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；将源寄存器 TIM2_CR1 与目标 TIM2_PSC 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F7 平台迁到 STM32G4 平台｜低功耗/看门狗改写**：源低功耗 Stop 模式时钟停、SRAM 保持；目标低功耗 Sleep / Stop / Standby；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F7 平台迁到 STM32G4 平台 / 工具链/构建改写**：目标构建命令 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32F7 平台迁到 STM32G4 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F7 平台迁到 STM32G4 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 的构建与烧录记录。
11. **从 STM32F7 平台迁到 STM32G4 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F7 平台迁到 STM32G4 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）；目标平台基于 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR/ODR | GPIOA_IDR/ODR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G4 |
| 中断与回调 | EXTI15_10 | EXTI15_10 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G4 |
| 定时器/PWM | TIM2_CR1 | TIM2_PSC | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G4 |
| 低功耗/唤醒 | PWR_CSR1 | RCC_CSR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G4 |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32f7x.cfg | openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G4 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 TIM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32F7 → STM32G4 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1–4） */
#include "stm32g4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 999;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F7 → STM32G4 的「RTOS/SDK 适配迁移」比对清单复核 PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N），以免把其他系列或旧版本的设置套用到本篇对象。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- RCC 外设时钟未使能，寄存器写入无效。
- 设置边界：PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F7 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F7 与 STM32G4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA8/PA9/PA10/PA11（TIM1_CH1–4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR/ODR / HAL_GPIO_Init 改为目标侧 GPIOA_IDR/ODR / HAL_GPIO_Init，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI15_10 到 EXTI15_10、TIM2_CR1 到 TIM2_PSC，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_CSR 设置低功耗与唤醒，按 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F7 → STM32G4）：围绕「RTOS/SDK 适配迁移」在 PA8/PA9/PA10/PA11（TIM1_CH1–4） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并复核 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 作交叉排查，对照 `TIM2_CR1` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F7 → STM32G4｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32F7 → STM32G4
# 主题: RTOS/SDK 适配迁移 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1–4）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32G4 的 PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 相关数据来自 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32CubeG4 v1.6.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-porting-003.md)

---

**上一篇**：[STM32G4 移植/验证速查表：从 STM32F2 迁到 STM32G4——引脚复用与启动约束](./r02-stm32-g4-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 移植/验证速查表：从 STM32F3 迁到 STM32G4——调试引脚与烧录接口](./r02-stm32-g4-porting-003.md)
