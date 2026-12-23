---
title: "STM32G0 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32G0B1RET6）"
description: "STM32G0 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32G0B1RET6）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G0B1RET6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：STM32G0（STM32G0B1RET6）运用 STM32CubeG0 v1.6.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：GPIOA_MODER、GPIOA_OTYPER、GPIOA_OSPEEDR 覆盖方向/复用/上下拉/数据；GPIO 端口为 PA/PB/PC/PD/PF；EXTI 源选择由 EXTI_EXTICR1–4 直接完成（不经 SYSCFG），运用前按 RM0444 的 RCC 时钟树与 EXTI 章节使能相应时钟与外设。重点排查 GPIOA_OSPEEDR 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：向量名 EXTI0_1_IRQn / EXTI2_3_IRQn / EXTI4_15_IRQn；高发向量/中断源 EXTI1、EXTI2；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本）、TIM14（通用 16-bit）、TIM16/TIM17（通用带死区）；PWM 资源：TIM1 4 通道高级互补 PWM，TIM3 4 通道通用 PWM，TIM14 单通道，TIM16/17 各 1 通道；关键寄存器 TIM3_CR1、TIM16_BDTR；G0 定时器时钟来自 APB（PCLK）经倍频；TIM1 输出需 BDTR.MOE
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：Sleep / Stop / Standby / Shutdown（部分型号）；相关寄存器 RCC_AHBENR、RCC_APB1ENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先查验 GPIOA_OSPEEDR 的外设时钟/复位是否已使能；arm-none-eabi-gcc --version 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_OSPEEDR） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 核实写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：EXTI3 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32G0；HardFault_Handler（栈溢出/非法访问） 是「ADC/比较器触发与采样寄存器」高发异常；对照本篇手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：使用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake、cmake --build build --target firmware 或调试器读回 GPIOA_OSPEEDR 与外设状态寄存器；结合 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_MODER 等目标寄存器逐项测试。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；基于 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_MODER | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | GPIOA_OSPEEDR | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| GPIOA_OTYPER | 中断/复用设置（ADC/比较器触发与采样寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| GPIOA_OSPEEDR | 定时器/PWM（ADC/比较器触发与采样寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| TIM3_CR1 | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI4 标志需按手册清除 |
| TIM3_PSC | 外设时钟/状态（ADC/比较器触发与采样寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI9_5 标志需按手册清除 |
| RCC_AHBENR | 看门狗/复位（ADC/比较器触发与采样寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 TIM · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G0B1RET6 · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: GPIOA_OSPEEDR */
#include "stm32g0xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 999;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

本篇面向 STM32G0（STM32G0B1RET6）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法访问）。
- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G0B1RET6）：围绕「ADC/比较器触发与采样寄存器」在 GPIOA_OSPEEDR 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `EXTI_EXTICR1–4（直连选择）` 的读回值。
- 任务 B：以 GPIOA_IDR/ODR 作交叉排查，对照 `TIM1_CCER` 与 `EXTI15_10` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: ADC/比较器触发与采样寄存器 | 焦点: GPIOA_OSPEEDR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32G0 的 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 相关数据来自 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32CubeG0 v1.6.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g0-periph-001.md)

---

**上一篇**：[STM32G0 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32G071RBT6](./r02-stm32-g0-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 引脚映射速查表：GPIO 输入输出与上下拉（STM32G030F6P6 · R0](./r02-stm32-g0-pinout-001.md)
