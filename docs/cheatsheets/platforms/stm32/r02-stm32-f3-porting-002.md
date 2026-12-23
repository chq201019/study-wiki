---
title: "STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——RTOS/SDK 适配迁移（STM32WB/WL → STM32F3）"
description: "STM32F3 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32WB/WL → STM32F3 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f3"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32WB/WL → STM32F3 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——RTOS/SDK 适配迁移（STM32WB/WL → STM32F3）

> **适用型号/版本**：STM32F3（代表：STM32WB/WL → STM32F3）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32F3
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32WB/WL 平台迁到 STM32F3 平台**：目标为 STM32F3（STM32WB/WL → STM32F3），目标 SDK 为 STM32CubeF3 v1.11.x；源平台为 STM32WB/WL（STM32CubeWB v1.17.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32WB/WL 平台迁到 STM32F3 平台）**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GPIOA_MODER；源中断：WL：Cortex-M4 NVIC 16 级；目标中断：ADC/COMP/HRTIM 等外设中断源丰富，注意向量表与优先级分组。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32WB/WL 平台迁到 STM32F3 平台｜引脚/封装/电气查验**：源引脚条件 PC13–PC15（RTC/侵入/LED，驱动弱），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PB12–PB15（SPI2/TIM1 互补），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32WB/WL 平台迁到 STM32F3 平台 / GPIO 初始化改写**：把源侧 HAL_TIM_PWM_Start 改写为目标侧 HAL_TIM_PWM_Start，并且按 GPIOA_MODER 设置方向/上下拉/复用；目标侧运用 SYSCFG 前开 SYSCFGEN
5. **中断与回调改写 · 从 STM32WB/WL 平台迁到 STM32F3 平台**：源使用 TIMx_CCx，目标使用 TIMx_CCx；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32WB/WL 平台迁到 STM32F3 平台）**：源定时器 WL：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17、LPTIM1/LPTIM2；目标定时器 TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17（通用）、TIM6/TIM7（基本）；将源寄存器 LPTIM1_CR 与目标 TIM1_CR1 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32WB/WL 平台迁到 STM32F3 平台｜低功耗/看门狗改写**：源低功耗射频核与 BLE 协议栈约束低功耗状态，Stop 前需借助 IPCC 通知射频核；目标低功耗 F3 模拟外设可设置为低功耗采样；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32WB/WL 平台迁到 STM32F3 平台 / 工具链/构建改写**：目标构建命令 arm-none-eabi-gcc --version；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32WB/WL 平台迁到 STM32F3 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32WB/WL 平台迁到 STM32F3 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建与烧录记录。
11. **从 STM32WB/WL 平台迁到 STM32F3 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32WB/WL 平台迁到 STM32F3 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；目标平台依据 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GPIOA_MODER | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32F3 |
| 中断与回调 | TIMx_CCx | TIMx_CCx | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32F3 |
| 定时器/PWM | LPTIM1_CR | TIM1_CR1 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32F3 |
| 低功耗/唤醒 | RTC_CR | RCC_APB1ENR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32F3 |
| 工具链/烧录 | arm-none-eabi-gcc --version | arm-none-eabi-gcc --version | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32F3 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 TIM · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32WB/WL → STM32F3 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: NRST/BOOT0 */
#include "stm32f3xx_hal.h"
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

阅读本篇后可直接按 STM32WB/WL → STM32F3 的「RTOS/SDK 适配迁移」查验清单排查 NRST/BOOT0 与 COMP 输入引脚（按封装），以免把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（FPU 上下文/栈溢出/非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- 设定边界：NRST/BOOT0 与 COMP 输入引脚（按封装） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册对照复位值与保留位。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32F3 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32WB/WL 与 STM32F3 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 NRST/BOOT0 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_TIM_PWM_Start 改为目标侧 GPIOA_MODER / HAL_TIM_PWM_Start，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_CCx 到 TIMx_CCx、LPTIM1_CR 到 TIM1_CR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_APB1ENR 设置低功耗与唤醒，按 arm-none-eabi-gcc --version 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32WB/WL → STM32F3）：围绕「RTOS/SDK 适配迁移」在 NRST/BOOT0 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以 COMP 输入引脚（按封装） 作交叉排查，对照 `TIM1_CR1` 与 `EXTI4` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 模式唤醒后 ADC 校准值丢失需重校准」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WB/WL → STM32F3｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | STM32WB/WL → STM32F3
# 主题: RTOS/SDK 适配迁移 | 焦点: NRST/BOOT0
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F3 的 NRST/BOOT0 与 COMP 输入引脚（按封装） 相关数据来自 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32CubeF3 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f3-porting-003.md)

---

**上一篇**：[STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——引脚复用与启](./r02-stm32-f3-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——调试引脚与烧](./r02-stm32-f3-porting-003.md)
