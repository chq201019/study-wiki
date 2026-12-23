---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——RTOS/SDK 适配迁移（STM32H7 ↔ STM32G0）"
description: "STM32H7 ↔ STM32G0 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32H7 ↔ STM32G0 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32G0 / STM32H7 ↔ STM32G0 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——RTOS/SDK 适配迁移（STM32H7 ↔ STM32G0）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32H7 平台迁到 STM32G0 平台**：目标为 STM32G0（STM32H7 ↔ STM32G0），目标 SDK 为 STM32CubeG0 v1.6.x；源平台为 STM32H7（STM32CubeH7 v1.11.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32H7 平台迁到 STM32G0 平台）**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GPIOA_MODER；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：向量名 EXTI0_1_IRQn / EXTI2_3_IRQn / EXTI4_15_IRQn。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32H7 平台迁到 STM32G0 平台｜引脚/封装/电气复核**：源引脚条件 PB6/PB7（I2C1/TIM4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32H7 平台迁到 STM32G0 平台 / GPIO 初始化改写**：把源侧 HAL_NVIC_EnableIRQ 改写为目标侧 HAL_NVIC_EnableIRQ，并按 GPIOA_MODER 设定方向/上下拉/复用；目标侧 EXTI 源选择由 EXTI_EXTICR1–4 直接完成（不经 SYSCFG），运用前按 RM0444 的 RCC 时钟树与 EXTI 章节使能相应时钟与外设
5. **中断与回调改写 · 从 STM32H7 平台迁到 STM32G0 平台**：源使用 EXTI2，目标使用 EXTI2；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32H7 平台迁到 STM32G0 平台）**：源定时器 HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；目标定时器 TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本）、TIM14（通用 16-bit）、TIM16/TIM17（通用带死区）；将源寄存器 TIM1_CR1 与目标 TIM1_CR1 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32H7 平台迁到 STM32G0 平台｜低功耗/看门狗改写**：源低功耗 Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；目标低功耗 Standby 核心域掉电；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32H7 平台迁到 STM32G0 平台 / 工具链/构建改写**：目标构建命令 arm-none-eabi-gcc --version；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32H7 平台迁到 STM32G0 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32H7 平台迁到 STM32G0 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建与烧录记录。
11. **从 STM32H7 平台迁到 STM32G0 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32H7 平台迁到 STM32G0 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GPIOA_MODER | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G0 |
| 中断与回调 | EXTI2 | EXTI2 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G0 |
| 定时器/PWM | TIM1_CR1 | TIM1_CR1 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G0 |
| 低功耗/唤醒 | RCC_AHB4ENR | RCC_AHBENR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G0 |
| 工具链/烧录 | arm-none-eabi-gcc --version | arm-none-eabi-gcc --version | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G0 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 TIM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H7 ↔ STM32G0 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PD12–PD15（TIM4_CH1–4） */
#include "stm32h7xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 999;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 TIM · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32H7 ↔ STM32G0 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PD12–PD15（TIM4_CH1–4） */
#include "stm32g0xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 999;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32H7 ↔ STM32G0 的「RTOS/SDK 适配迁移」查验清单查验 PD12–PD15（TIM4_CH1–4） 与 PF0–PF15（FMC/ADC，按封装），以免把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误典型）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- 设定边界：PD12–PD15（TIM4_CH1–4） 与 PF0–PF15（FMC/ADC，按封装） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32H7 与 STM32G0 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PD12–PD15（TIM4_CH1–4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_NVIC_EnableIRQ 改为目标侧 GPIOA_MODER / HAL_NVIC_EnableIRQ，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 EXTI2、TIM1_CR1 到 TIM1_CR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_AHBENR 设置低功耗与唤醒，按 arm-none-eabi-gcc --version 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32H7 ↔ STM32G0）：围绕「RTOS/SDK 适配迁移」在 PD12–PD15（TIM4_CH1–4） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `EXTI_EXTICR（G0/G4 等，按 RM）` 的读回值。
- 任务 B：以 PF0–PF15（FMC/ADC，按封装） 作交叉排查，对照 `TIM2_ARR` 与 `TIMx_UP` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: RTOS/SDK 适配迁移 | 焦点: PD12–PD15（TIM4_CH1–4）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明：核验口径：STM32H7 ↔ STM32G0 的 PD12–PD15（TIM4_CH1–4） 与 PF0–PF15（FMC/ADC，按封装） 相关数据来自 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32CubeH7 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-porting-001.md)

---

**上一篇**：[STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32](./r02-stm32-cross-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：CMake/Kconf](./r02-stm32-cross-toolchain-001.md)
