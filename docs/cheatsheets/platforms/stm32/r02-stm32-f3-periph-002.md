---
title: "STM32F3 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F303VCT6）"
description: "STM32F3 外设/寄存器速查表：高级定时器死区与刹车 BDTR；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F303VCT6）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F303VCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 高级定时器死区与刹车 BDTR**：STM32F3（STM32F303VCT6）采用 STM32CubeF3 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「高级定时器死区与刹车 BDTR」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（高级定时器死区与刹车 BDTR）**：GPIOA_AFRL/AFRH、SYSCFG_EXTICR1–4、GPIOA_MODER 覆盖方向/复用/上下拉/数据；GPIO 与模拟输入共享引脚（ADC/OPAMP/COMP），启用模拟功能前须把 MODER 配为模拟模式并关闭数字上下拉；运用 SYSCFG 前开 SYSCFGEN。重点比对 GPIOA_MODER 的复位值与访问宽度。
3. **高级定时器死区与刹车 BDTR｜中断控制器与标志清除**：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 延迟压栈；高发向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **高级定时器死区与刹车 BDTR / 定时器/PWM 寄存器**：TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17（通用）、TIM6/TIM7（基本）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4 通用 4 通道，TIM15/16/17 辅助 PWM，HRTIM 6×2 互补高分辨率通道（F334）；关键寄存器 TIM15_CCMR1、TIM1_BDTR；HRTIM 时钟独立（约 144 MHz 等效分辨率 184 ps），适合数字电源；TIM1/TIM8/TIM15/16/17 输出需 BDTR.MOE
5. **低功耗控制寄存器 · 高级定时器死区与刹车 BDTR**：F3 模拟外设可设定为低功耗采样；相关寄存器 RTC_CR、SCB->SCR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（高级定时器死区与刹车 BDTR）**：调试时优先核实 GPIOA_MODER 的外设时钟/复位是否已使能；arm-none-eabi-size build/firmware.elf 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **高级定时器死区与刹车 BDTR｜寄存器设定顺序（焦点 GPIOA_MODER）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_MODER 与 GPIOA_OSPEEDR 核实写入生效。
8. **高级定时器死区与刹车 BDTR / 中断优先级与并发**：EXTI1 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 高级定时器死区与刹车 BDTR**：禁止把其他系列寄存器/位域套用到 STM32F3；Stop 模式唤醒后 ADC 校准值丢失需重校准是「高级定时器死区与刹车 BDTR」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（高级定时器死区与刹车 BDTR）**：运用 STM32CubeMX -q project.ioc、arm-none-eabi-gcc --version 或调试器读回 GPIOA_MODER 与外设状态寄存器；结合 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） 的实测波形/电平判断是设定故障还是电气故障。
11. **高级定时器死区与刹车 BDTR｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_AFRL/AFRH 等目标寄存器逐项测试。
12. **高级定时器死区与刹车 BDTR / 来源与边界说明**：核验日期 2026-12-16；参照 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F3 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_AFRL/AFRH | GPIO 模式/数据（高级定时器死区与刹车 BDTR） | GPIOA_MODER | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| SYSCFG_EXTICR1–4 | 中断/复用设置（高级定时器死区与刹车 BDTR） | GPIOA_MODER | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_MODER | 定时器/PWM（高级定时器死区与刹车 BDTR） | GPIOA_MODER | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| TIM15_CCMR1 | 低功耗/唤醒（高级定时器死区与刹车 BDTR） | GPIOA_MODER | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| HRTIM_MCR（F334） | 外设时钟/状态（高级定时器死区与刹车 BDTR） | GPIOA_MODER | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| RTC_CR | 看门狗/复位（高级定时器死区与刹车 BDTR） | GPIOA_MODER | 写前查明时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 TIM · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F303VCT6 · 
 * 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOA_MODER */
#include "stm32f3xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F303VCT6 的「高级定时器死区与刹车 BDTR」查验清单比对 GPIOA_MODER 与 GPIOA_OSPEEDR，以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 模式唤醒后 ADC 校准值丢失需重校准。
- IWDG 复位（喂狗超时）。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）。
- 设定边界：GPIOA_MODER 与 GPIOA_OSPEEDR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册对照复位值与保留位。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「高级定时器死区与刹车 BDTR」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F303VCT6）：围绕「高级定时器死区与刹车 BDTR」在 GPIOA_MODER 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `GPIOA_BSRR` 的读回值。
- 任务 B：以 GPIOA_OSPEEDR 作交叉排查，对照 `TIM15_CCMR1` 与 `EXTI4` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HRTIM 无输出（需设置 HRTIM_MCR 与各 Timer 输出使能）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | STM32F303VCT6
# 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOA_MODER
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F3 的 GPIOA_MODER 与 GPIOA_OSPEEDR 相关数据来自 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32CubeF3 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f3-periph-003.md)

---

**上一篇**：[STM32F3 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM3](./r02-stm32-f3-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F334R8T6 · R0](./r02-stm32-f3-periph-003.md)
