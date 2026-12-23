---
title: "STM32G4 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32G474QET6）"
description: "STM32G4 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32G474QET6）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G474QET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：STM32G4（STM32G474QET6）采用 STM32CubeG4 v1.6.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：GPIOA_AFRL/AFRH、EXTI_IMR1/EMR1/RTSR1/FTSR1、GPIOA_MODER 覆盖方向/复用/上下拉/数据；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN；模拟引脚与 OPAMP/COMP/ADC 共用，复用前须设置 analog 模式。重点排查 GPIOA_MODER 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈；高发向量/中断源 EXTI0、EXTI1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，G474 的 HRTIM1 输出 6 对互补通道；关键寄存器 TIM1_CR1、HRTIM_MCR；HRTIM 独立时钟提供高分辨率互补输出，适合数字电源与 FOC 电机控制；G4 定时器时钟来自 APB1/APB2（分频 ≠1 时 ×2）
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：Sleep / Stop / Standby；相关寄存器 RCC_AHB1ENR、RCC_AHB2ENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 GPIOA_MODER 的外设时钟/复位是否已使能；arm-none-eabi-size build/firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_MODER）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_MODER 与 GPIOA_OSPEEDR 校验写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：EXTI2 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32G4；RCC 外设时钟未使能，寄存器写入无效是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 STM32CubeMX -q project.ioc、arm-none-eabi-gcc --version 或调试器读回 GPIOA_MODER 与外设状态寄存器；结合 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性复核（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_AFRL/AFRH 等目标寄存器逐项复验。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G4 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_AFRL/AFRH | GPIO 模式/数据（低功耗模式与唤醒寄存器） | GPIOA_MODER | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| EXTI_IMR1/EMR1/RTSR1/FTSR1 | 中断/复用设置（低功耗模式与唤醒寄存器） | GPIOA_MODER | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| GPIOA_MODER | 定时器/PWM（低功耗模式与唤醒寄存器） | GPIOA_MODER | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_CR1 | 低功耗/唤醒（低功耗模式与唤醒寄存器） | GPIOA_MODER | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_PSC | 外设时钟/状态（低功耗模式与唤醒寄存器） | GPIOA_MODER | 写前查明时钟已使能；EXTI4 标志需按手册清除 |
| RCC_AHB1ENR | 看门狗/复位（低功耗模式与唤醒寄存器） | GPIOA_MODER | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 EXTI · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G474QET6 · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOA_MODER */
#include "stm32g4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

围绕 STM32G4 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 GPIOA_MODER，再对照 GPIOA_OSPEEDR 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- HardFault_Handler（FPU 上下文/非法访问/栈溢出）。
- 复现边界：的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G474QET6）：围绕「低功耗模式与唤醒寄存器」在 GPIOA_MODER 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_BSRR` 的读回值。
- 任务 B：以 GPIOA_OSPEEDR 作交叉排查，对照 `HRTIM_MCR（G474）` 与 `EXTI9_5` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「模拟引脚未设 analog mode 导致 OPAMP/ADC 异常」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32G474QET6
# 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOA_MODER
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「低功耗模式与唤醒寄存器」整理，焦点 GPIOA_MODER；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-periph-004.md)

---

**上一篇**：[STM32G4 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32G474RET6](./r02-stm32-g4-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-G474RE](./r02-stm32-g4-periph-004.md)
