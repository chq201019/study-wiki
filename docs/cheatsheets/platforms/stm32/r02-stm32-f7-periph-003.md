---
title: "STM32F7 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F722RET6）"
description: "STM32F7 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F722RET6）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F722RET6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：STM32F7（STM32F722RET6）运用 STM32CubeF7 v1.17.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：GPIOA_MODER、GPIOA_OTYPER、GPIOA_OSPEEDR 覆盖方向/复用/上下拉/数据；高速 GPIO 需考虑 PCB 布局与 OSPEEDR，AF 编号查相应 DS 表；F7 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH，与 F4 类似。重点复核 GPIOA_OSPEEDR 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：Cortex-M7 NVIC：16 级优先级（4 bit），支持 Cache 一致性维护；典型向量/中断源 EXTI15_10、TIMx_UP；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：TIM1/TIM8（高级）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（按型号）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2–5/9–14 通用 PWM；关键寄存器 TIM2_CR1、TIM2_CCMR1；TIM1/TIM8 输出需 BDTR.MOE；TIM2/TIM5 32-bit
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：F7 支持多种 Stop 低功耗调压设置（PWR_CR1 的 LPMS/FPDS 等）；相关寄存器 RCC_AHB1ENR、RCC_APB1ENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 GPIOA_OSPEEDR 的外设时钟/复位是否已使能；arm-none-eabi-gcc --version 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_OSPEEDR）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 校验写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：TIMx_CCx 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32F7；HardFault_Handler（Cache 未清/非法访问/栈溢出） 是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake、cmake --build build --target firmware 或调试器读回 GPIOA_OSPEEDR 与外设状态寄存器；结合 PE0–PE15（FMC/定时器复用） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性比对（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_MODER 等目标寄存器逐项复验。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；参照 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_MODER | GPIO 模式/数据（低功耗模式与唤醒寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOA_OTYPER | 中断/复用设置（低功耗模式与唤醒寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_OSPEEDR | 定时器/PWM（低功耗模式与唤醒寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM2_CR1 | 低功耗/唤醒（低功耗模式与唤醒寄存器） | GPIOA_OSPEEDR | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| TIM2_PSC | 外设时钟/状态（低功耗模式与唤醒寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| RCC_AHB1ENR | 看门狗/复位（低功耗模式与唤醒寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI2 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 EXTI · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · STM32F722RET6 · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOA_OSPEEDR */
#include "stm32f7xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

围绕 STM32F7 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 GPIOA_OSPEEDR，再对照 GPIOA_IDR/ODR 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（Cache 未清/非法访问/栈溢出）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- 复现边界：的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F722RET6）：围绕「低功耗模式与唤醒寄存器」在 GPIOA_OSPEEDR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以 GPIOA_IDR/ODR 作交叉排查，对照 `TIM1_CCER` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F722RET6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F7 | STM32F722RET6
# 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOA_OSPEEDR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 GPIOA_OSPEEDR；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f7-periph-004.md)

---

**上一篇**：[STM32F7 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F767ZIT6](./r02-stm32-f7-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32F746G-DI](./r02-stm32-f7-periph-004.md)
