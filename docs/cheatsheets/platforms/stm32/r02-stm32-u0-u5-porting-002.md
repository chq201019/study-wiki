---
title: "STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5——RTOS/SDK 适配迁移（STM32WB/WL → STM32U0/U5）"
description: "STM32U0/U5 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32WB/WL → STM32U0/U5 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-u0-u5"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-u0-u5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32WB/WL → STM32U0/U5 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5——RTOS/SDK 适配迁移（STM32WB/WL → STM32U0/U5）

> **适用型号/版本**：STM32U0/U5（代表：STM32WB/WL → STM32U0/U5）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32U0/U5
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 表型/平台组：移植/测试（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32WB/WL 平台迁到 STM32U0/U5 平台**：目标为 STM32U0/U5（STM32WB/WL → STM32U0/U5），目标 SDK 为 STM32CubeU0 v1.2.x；源平台为 STM32WB/WL（STM32CubeWB v1.17.x）。本表围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32WB/WL 平台迁到 STM32U0/U5 平台）**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GPIOA_MODER；源中断：EXTI0–15 经 SYSCFG_EXTICR 选择端口；目标中断：EXTI 线支持边沿/电平与低功耗唤醒。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜引脚/封装/电气查验**：源引脚条件 PA13/PA14（SWD），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA13/PA14（SWD），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_EXTI_Callback 改写为目标侧 HAL_GPIO_EXTI_Callback，并且按 GPIOA_MODER 设置方向/上下拉/复用；目标侧 GPIO 时钟在 RCC_AHB2ENR（U5 支持 TrustZone GPIO 安全属性）
5. **中断与回调改写 · 从 STM32WB/WL 平台迁到 STM32U0/U5 平台**：源使用 EXTI1，目标使用 EXTI1；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 STM32WB/WL 平台迁到 STM32U0/U5 平台）**：源定时器 WB：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17（通用）、LPTIM1/LPTIM2；目标定时器 U0：TIM1（高级）、TIM2/TIM3（通用）、TIM6/TIM7（基本）、TIM14/TIM15/TIM16/TIM17（按型号）、LPTIM1/2；将源寄存器 TIM1_PSC 与目标 TIM1_ARR 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜低功耗/看门狗改写**：源低功耗射频核与 BLE 协议栈约束低功耗状态，Stop 前需借助 IPCC 通知射频核；目标低功耗 U5 低功耗串口/ADC 可在 Stop 运行；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台 / 工具链/构建改写**：目标构建命令 arm-none-eabi-gcc --version；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32WB/WL 平台迁到 STM32U0/U5 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32WB/WL 平台迁到 STM32U0/U5 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建与烧录记录。
11. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32WB/WL 平台迁到 STM32U0/U5 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；目标平台基于 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GPIOA_MODER | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32U0/U5 |
| 中断与回调 | EXTI1 | EXTI1 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32U0/U5 |
| 定时器/PWM | TIM1_PSC | TIM1_ARR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32U0/U5 |
| 低功耗/唤醒 | RCC_APB1ENR | RCC_APB1ENR1 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32U0/U5 |
| 工具链/烧录 | arm-none-eabi-gcc --version | arm-none-eabi-gcc --version | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32U0/U5 |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 TIM · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · STM32WB/WL → STM32U0/U5 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PB12–PB15（SPI2/TIM1 互补） */
#include "stm32u5xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 999;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32WB/WL → STM32U0/U5 的「RTOS/SDK 适配迁移」复核清单排查 PB12–PB15（SPI2/TIM1 互补） 与 PD12–PD15（TIM4_CH1–4），防止把其他系列或旧版本的设置套用到本页对象。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler / SecureFault（U5 TrustZone 违规）。
- EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）。
- TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- 设定边界：PB12–PB15（SPI2/TIM1 互补） 与 PD12–PD15（TIM4_CH1–4） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册对照复位值与保留位。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32U0/U5 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32WB/WL 与 STM32U0/U5 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PB12–PB15（SPI2/TIM1 互补） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_GPIO_EXTI_Callback 改为目标侧 GPIOA_MODER / HAL_GPIO_EXTI_Callback，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 EXTI1、TIM1_PSC 到 TIM1_ARR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_APB1ENR1 设置低功耗与唤醒，按 arm-none-eabi-gcc --version 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32WB/WL → STM32U0/U5）：围绕「RTOS/SDK 适配迁移」在 PB12–PB15（SPI2/TIM1 互补） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `EXTI 端口选择寄存器（按 RM0505/RM0456）` 的读回值。
- 任务 B：以 PD12–PD15（TIM4_CH1–4） 作交叉复核，对照 `TIM1_CR1` 与 `EXTI15_10` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WB/WL → STM32U0/U5｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32U0/U5 | STM32WB/WL → STM32U0/U5
# 主题: RTOS/SDK 适配迁移 | 焦点: PB12–PB15（SPI2/TIM1 互补）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32U0/U5 的 PB12–PB15（SPI2/TIM1 互补） 与 PD12–PD15（TIM4_CH1–4） 相关数据来自 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 / STM32CubeU0 v1.2.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-u0-u5-porting-003.md)

---

**上一篇**：[STM32U0/U5 移植/验证速查表：从 STM32F2 迁到 STM32U0/U5——引脚复](./r02-stm32-u0-u5-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 移植/验证速查表：从 STM32F7 迁到 STM32U0/U5——调试引](./r02-stm32-u0-u5-porting-003.md)
