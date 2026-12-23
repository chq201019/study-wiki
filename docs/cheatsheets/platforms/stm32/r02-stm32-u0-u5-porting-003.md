---
title: "STM32U0/U5 移植/验证速查表：从 STM32F7 迁到 STM32U0/U5——调试引脚与烧录接口迁移（STM32F7 → STM32U0/U5）"
description: "STM32U0/U5 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32F7 → STM32U0/U5 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-u0-u5"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-u0-u5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32F7 → STM32U0/U5 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 移植/验证速查表：从 STM32F7 迁到 STM32U0/U5——调试引脚与烧录接口迁移（STM32F7 → STM32U0/U5）

> **适用型号/版本**：STM32U0/U5（代表：STM32F7 → STM32U0/U5）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F7 → STM32U0/U5
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 表型/平台组：移植/复验（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F7 平台迁到 STM32U0/U5 平台 / 迁移范围与版本基线**：目标为 STM32U0/U5（STM32F7 → STM32U0/U5），目标 SDK 为 STM32CubeU0 v1.2.x；源平台为 STM32F7（STM32CubeF7 v1.17.x）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32F7 平台迁到 STM32U0/U5 平台**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GPIOA_MODER；源中断：Cortex-M7 NVIC：16 级优先级（4 bit），支持 Cache 一致性维护；目标中断：U0：Cortex-M0+ NVIC 4 级优先级。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核（从 STM32F7 平台迁到 STM32U0/U5 平台）**：源引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F7 平台迁到 STM32U0/U5 平台｜GPIO 初始化改写**：把源侧 HAL_GPIO_Init 改写为目标侧 HAL_GPIO_Init，并且按 GPIOA_MODER 设置方向/上下拉/复用；目标侧 U0/U5 均运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH
5. **从 STM32F7 平台迁到 STM32U0/U5 平台 / 中断与回调改写**：源使用 EXTI2，目标使用 EXTI2；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 STM32F7 平台迁到 STM32U0/U5 平台**：源定时器 TIM1/TIM8（高级）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（按型号）；目标定时器 U0：TIM1（高级）、TIM2/TIM3（通用）、TIM6/TIM7（基本）、TIM14/TIM15/TIM16/TIM17（按型号）、LPTIM1/2；将源寄存器 TIM2_CR1 与目标 TIM2_PSC 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 STM32F7 平台迁到 STM32U0/U5 平台）**：源低功耗 Standby 唤醒等同复位；目标低功耗 U0：Sleep / Low-power sleep / Stop / Standby / Shutdown；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F7 平台迁到 STM32U0/U5 平台｜工具链/构建改写**：目标构建命令 arm-none-eabi-gcc --version；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32F7 平台迁到 STM32U0/U5 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 STM32F7 平台迁到 STM32U0/U5 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建与烧录记录。
11. **易错边界与回滚（从 STM32F7 平台迁到 STM32U0/U5 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F7 平台迁到 STM32U0/U5 平台｜来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）；目标平台基于 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GPIOA_MODER | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32U0/U5 |
| 中断与回调 | EXTI2 | EXTI2 | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32U0/U5 |
| 定时器/PWM | TIM2_CR1 | TIM2_PSC | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32U0/U5 |
| 低功耗/唤醒 | RCC_AHB1ENR | RCC_APB1ENR2 | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32U0/U5 |
| 工具链/烧录 | arm-none-eabi-gcc --version | arm-none-eabi-gcc --version | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32U0/U5 |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 EXTI · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · STM32F7 → STM32U0/U5 · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: PA8–PA11（TIM1_CH1–4） */
#include "stm32u5xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

围绕 STM32U0/U5 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 PA8–PA11（TIM1_CH1–4），再对照 PB0/PB1（TIM3_CH3/4） 与下方表格完成设置复核。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler / SecureFault（U5 TrustZone 违规）。
- EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）。
- TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- 复现边界：的结论以 STM32CubeU0 v1.2.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F7 平台迁到 STM32U0/U5 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F7 与 STM32U0/U5 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA8–PA11（TIM1_CH1–4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_GPIO_Init 改为目标侧 GPIOA_MODER / HAL_GPIO_Init，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 EXTI2、TIM2_CR1 到 TIM2_PSC，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_APB1ENR2 设定低功耗与唤醒，按 arm-none-eabi-gcc --version 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F7 → STM32U0/U5）：围绕「调试引脚与烧录接口迁移」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `EXTI 端口选择寄存器（按 RM0505/RM0456）` 的读回值。
- 任务 B：以 PB0/PB1（TIM3_CH3/4） 作交叉查验，对照 `TIM1_BDTR` 与 `TIMx_UP` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F7 → STM32U0/U5｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32U0/U5 | STM32F7 → STM32U0/U5
# 主题: 调试引脚与烧录接口迁移 | 焦点: PA8–PA11（TIM1_CH1–4）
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

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 PA8–PA11（TIM1_CH1–4）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-u0-u5-porting-001.md)

---

**上一篇**：[STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5—](./r02-stm32-u0-u5-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 工具链命令速查表：CMake/Kconfig 配置（STM32U083RC](./r02-stm32-u0-u5-toolchain-001.md)
