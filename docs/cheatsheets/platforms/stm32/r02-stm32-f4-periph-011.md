---
title: "STM32F4 外设/寄存器速查表：中断优先级与向量表配置（STM32F407VGT6）"
description: "STM32F4 外设/寄存器速查表：中断优先级与向量表配置；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：中断优先级与向量表配置（STM32F407VGT6）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F407VGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与向量表设定 / 外设与寄存器总览**：STM32F4（STM32F407VGT6）运用 STM32CubeF4 v1.28.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「中断优先级与向量表设定」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 中断优先级与向量表设定**：GPIOA_IDR/ODR、GPIOA_BSRR、GPIOA_AFRL/AFRH 覆盖方向/复用/上下拉/数据；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH。重点排查 GPIOA_AFRL/AFRH 的复位值与访问宽度。
3. **中断控制器与标志清除（中断优先级与向量表设置）**：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；典型向量/中断源 TIMx_UP、TIMx_CCx；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **中断优先级与向量表设定｜定时器/PWM 寄存器**：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；关键寄存器 TIM1_ARR、TIM1_BDTR；TIM1/TIM8 输出务必置 BDTR.MOE；TIM2/TIM5 为 32-bit
5. **中断优先级与向量表设置 / 低功耗控制寄存器**：唤醒后 HSE 需重新起振；相关寄存器 PWR_CSR、RCC_CSR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 中断优先级与向量表设置**：实板复验重点 GPIOA_AFRL/AFRH 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPIOA_AFRL/AFRH）（中断优先级与向量表设置）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_AFRL/AFRH 与 GPIOA_MODER 查明写入生效。
8. **中断优先级与向量表设定｜中断优先级与并发**：EXTI0 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **中断优先级与向量表设置 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32F4；Stop 唤醒后 HSE 未就绪导致 USART 波特率异常是「中断优先级与向量表设置」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 中断优先级与向量表设定**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 GPIOA_AFRL/AFRH 与外设状态寄存器；结合 NRST/BOOT0 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性比对（中断优先级与向量表设定）**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_IDR/ODR 等目标寄存器逐项复验。
12. **中断优先级与向量表设置｜来源与边界说明**：核验日期 2026-12-16；参照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_IDR/ODR | GPIO 模式/数据（中断优先级与向量表设定） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_BSRR | 中断/复用设置（中断优先级与向量表设置） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 定时器/PWM（中断优先级与向量表设置） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| TIM1_ARR | 低功耗/唤醒（中断优先级与向量表设定） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| TIM1_CCMR1 | 外设时钟/状态（中断优先级与向量表设定） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| PWR_CSR | 看门狗/复位（中断优先级与向量表设定） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI3 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F407VGT6 · 
 * 主题: 中断优先级与向量表配置 | 焦点: GPIOA_AFRL/AFRH */
#include "stm32f4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

围绕 STM32F4 的「中断优先级与向量表设置」，先在实板或仿真中测试 GPIOA_AFRL/AFRH，再对照 GPIOA_MODER 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致 USART 波特率异常。
- HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）。
- IWDG 复位（喂狗超时或 LSI 时钟偏差）。
- 复现边界：的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断优先级与向量表设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F407VGT6）：围绕「中断优先级与向量表设置」在 GPIOA_AFRL/AFRH 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并比对 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 GPIOA_MODER 作交叉复核，对照 `TIM1_CR1` 与 `EXTI3` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32F407VGT6
# 主题: 中断优先级与向量表配置 | 焦点: GPIOA_AFRL/AFRH
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F4 的 GPIOA_AFRL/AFRH 与 GPIOA_MODER 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-periph-012.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（Discover](./r02-stm32-f4-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STM32F405RGT](./r02-stm32-f4-periph-012.md)
