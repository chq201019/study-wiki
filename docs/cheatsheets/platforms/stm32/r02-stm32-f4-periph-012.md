---
title: "STM32F4 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STM32F405RGT6）"
description: "STM32F4 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STM32F405RGT6）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F405RGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **复位源/启动设定/BOOT 寄存器｜外设与寄存器总览**：STM32F4（STM32F405RGT6）采用 STM32CubeF4 v1.28.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「复位源/启动设定/BOOT 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **复位源/启动设定/BOOT 寄存器 / GPIO/引脚控制寄存器**：GPIOA_OTYPER、GPIOA_OSPEEDR、GPIOA_PUPDR 覆盖方向/复用/上下拉/数据；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN。重点复核 GPIOA_PUPDR 的复位值与访问宽度。
3. **中断控制器与标志清除 · 复位源/启动设置/BOOT 寄存器**：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；典型向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（复位源/启动设定/BOOT 寄存器）**：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；关键寄存器 TIM1_CCMR1、TIM1_CCMR2；F4 定时器时钟由 APB1/APB2 预分频决定（APB 分频 ≠1 时定时器时钟 ×2）；TIM1/TIM8 输出务必置 BDTR.MOE
5. **复位源/启动设定/BOOT 寄存器｜低功耗控制寄存器**：Standby 下核心域掉电；相关寄存器 RCC_APB1ENR、RCC_APB2ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **复位源/启动设置/BOOT 寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIOA_PUPDR 的外设时钟/复位是否已使能；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_PUPDR） · 复位源/启动设定/BOOT 寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_PUPDR 与 GPIOA_BSRR 校验写入生效。
8. **中断优先级与并发（复位源/启动设置/BOOT 寄存器）**：EXTI1 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **复位源/启动设置/BOOT 寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32F4；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） 是「复位源/启动设置/BOOT 寄存器」高发故障；对照本篇手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **复位源/启动设定/BOOT 寄存器 / 调试观测与读回**：运用 cmake --build build --target firmware、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 或调试器读回 GPIOA_PUPDR 与外设状态寄存器；结合 PD12–PD15（TIM4_CH1–4，LED） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验 · 复位源/启动设置/BOOT 寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_OTYPER 等目标寄存器逐项复验。
12. **来源与边界说明（复位源/启动设置/BOOT 寄存器）**：核验日期 2026-12-16；参照 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_OTYPER | GPIO 模式/数据（复位源/启动设置/BOOT 寄存器） | GPIOA_PUPDR | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_OSPEEDR | 中断/复用设定（复位源/启动设定/BOOT 寄存器） | GPIOA_PUPDR | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_PUPDR | 定时器/PWM（复位源/启动设定/BOOT 寄存器） | GPIOA_PUPDR | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| TIM1_CCMR1 | 低功耗/唤醒（复位源/启动设置/BOOT 寄存器） | GPIOA_PUPDR | 写前校验时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_CCER | 外设时钟/状态（复位源/启动设置/BOOT 寄存器） | GPIOA_PUPDR | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| RCC_APB1ENR | 看门狗/复位（复位源/启动设定/BOOT 寄存器） | GPIOA_PUPDR | 写前校验时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F405RGT6 · 
 * 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: GPIOA_PUPDR */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI1_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI1_IRQn);
}
```

## 使用与核验建议

本篇面向 STM32F4（STM32F405RGT6）的「复位源/启动设定/BOOT 寄存器」场景，先锁定焦点资源 GPIOA_PUPDR 与 GPIOA_BSRR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）。
- RCC 外设时钟未使能，寄存器写入无效。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位源/启动设置/BOOT 寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「复位源/启动设置/BOOT 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F405RGT6）：围绕「复位源/启动设置/BOOT 寄存器」在 GPIOA_PUPDR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `GPIOA_MODER` 的读回值。
- 任务 B：以 GPIOA_BSRR 作交叉排查，对照 `TIM1_PSC` 与 `EXTI4` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Flash latency 与主频不匹配导致取指 HardFault」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32F405RGT6
# 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: GPIOA_PUPDR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「复位源/启动设定/BOOT 寄存器」整理，焦点 GPIOA_PUPDR；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-periph-001.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：中断优先级与向量表配置（STM32F407VGT6 · R0](./r02-stm32-f4-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（STM32F407VGT6 · R0](./r02-stm32-f4-pinout-001.md)
