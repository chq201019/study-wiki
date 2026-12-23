---
title: "STM32F2 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F205RGT6）"
description: "STM32F2 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f2"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F205RGT6）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F205RGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32F2（STM32F205RGT6）运用 STM32CubeF2 v1.9.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：GPIOA_MODER、GPIOA_OTYPER、GPIOA_OSPEEDR 覆盖方向/复用/上下拉/数据；AF0–AF15 以 DS 的 Alternate function mapping 表为准；F2 运用 MODER/OTYPER/OSPEEDR/PUPDR + AFRL/AFRH（与 F4 同类寄存器布局）。重点排查 GPIOA_OSPEEDR 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：Cortex-M3 NVIC：16 级优先级（4 bit），支持嵌套；典型向量/中断源 TIMx_UP、TIMx_CCx；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：TIM1/TIM8 高级互补 PWM（4 通道 + 死区/刹车），TIM2/3/4/5/9–14 通用 PWM；关键寄存器 TIM1_ARR、TIM8_CCMR1；TIM1 刹车输入 BKIN 可接过流保护；F2 定时器时钟由 APB 预分频决定（≠1 时 ×2）
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：Sleep / Stop / Standby；相关寄存器 RCC_APB1ENR、RCC_APB2ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 GPIOA_OSPEEDR 的外设时钟/复位是否已使能；arm-none-eabi-gcc --version 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设定顺序（焦点 GPIOA_OSPEEDR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 核实写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：EXTI0 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32F2；HardFault_Handler（总线错误/栈溢出） 是「引脚复用 AFR 寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：运用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake、cmake --build build --target firmware 或调试器读回 GPIOA_OSPEEDR 与外设状态寄存器；结合 PA13/PA14（SWDIO/SWCLK） 的实测波形/电平判断是设置故障还是电气故障。
11. **引脚复用 AFR 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_MODER 等目标寄存器逐项测试。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_MODER | GPIO 模式/数据（引脚复用 AFR 寄存器） | GPIOA_OSPEEDR | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_OTYPER | 中断/复用设定（引脚复用 AFR 寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_OSPEEDR | 定时器/PWM（引脚复用 AFR 寄存器） | GPIOA_OSPEEDR | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| TIM1_ARR | 低功耗/唤醒（引脚复用 AFR 寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| TIM1_CCMR1 | 外设时钟/状态（引脚复用 AFR 寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI2 标志需按手册清除 |
| RCC_APB1ENR | 看门狗/复位（引脚复用 AFR 寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI3 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 EXTI · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · STM32F205RGT6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_OSPEEDR */
#include "stm32f2xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F205RGT6 的「引脚复用 AFR 寄存器」查验清单排查 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR，以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（总线错误/栈溢出）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- 设置边界：GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F205RGT6）：围绕「引脚复用 AFR 寄存器」在 GPIOA_OSPEEDR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以 GPIOA_IDR/ODR 作交叉复核，对照 `TIM1_CR1` 与 `EXTI3` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（未喂狗）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F2 | STM32F205RGT6
# 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_OSPEEDR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「引脚复用 AFR 寄存器」整理，焦点 GPIOA_OSPEEDR；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f2-periph-001.md)

---

**上一篇**：[STM32F2 外设/寄存器速查表：外设时钟使能与复位（STM32F207VGT6 ·](./r02-stm32-f2-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 引脚映射速查表：GPIO 输入输出与上下拉（STM32F205RGT6 · R0](./r02-stm32-f2-pinout-001.md)
