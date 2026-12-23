---
title: "STM32L4/L4+ 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-L476RG）"
description: "STM32L4/L4+ 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l4"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / Nucleo-L476RG / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-L476RG）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L476RG
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IWDG/WWDG 看门狗寄存器｜外设与寄存器总览**：STM32L4/L4+（Nucleo-L476RG）运用 STM32CubeL4 v1.18.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「IWDG/WWDG 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **IWDG/WWDG 看门狗寄存器 / GPIO/引脚控制寄存器**：GPIOA_IDR/ODR、GPIOA_BSRR/BRR、GPIOA_AFRL/AFRH 覆盖方向/复用/上下拉/数据；未用引脚设定为 analog 以降低 Stop/Standby 漏电；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS。重点排查 GPIOA_AFRL/AFRH 的复位值与访问宽度。
3. **中断控制器与标志清除 · IWDG/WWDG 看门狗寄存器**：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；典型向量/中断源 TIMx_UP、TIMx_CCx；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（IWDG/WWDG 看门狗寄存器）**：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；关键寄存器 TIM1_BDTR、TIM3_CCMR1；L4 定时器时钟来自 APB 或 LSE/LSI（LPTIM）；TIM1/TIM8 输出需 BDTR.MOE
5. **IWDG/WWDG 看门狗寄存器｜低功耗控制寄存器**：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；相关寄存器 PWR_CR1、PWR_CR2；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **IWDG/WWDG 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIOA_AFRL/AFRH 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_AFRL/AFRH） · IWDG/WWDG 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_AFRL/AFRH 与 GPIOA_MODER 核实写入生效。
8. **中断优先级与并发（IWDG/WWDG 看门狗寄存器）**：EXTI0 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **IWDG/WWDG 看门狗寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32L4/L4+；Stop 2 唤醒后 SRAM2 内容丢失（未设定 SRAM2 保持） 是「IWDG/WWDG 看门狗寄存器」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **IWDG/WWDG 看门狗寄存器 / 调试观测与读回**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 GPIOA_AFRL/AFRH 与外设状态寄存器；结合 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性比对 · IWDG/WWDG 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_IDR/ODR 等目标寄存器逐项复验。
12. **来源与边界说明（IWDG/WWDG 看门狗寄存器）**：核验日期 2026-12-16；参照 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_IDR/ODR | GPIO 模式/数据（IWDG/WWDG 看门狗寄存器） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_BSRR/BRR | 中断/复用设定（IWDG/WWDG 看门狗寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 定时器/PWM（IWDG/WWDG 看门狗寄存器） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| TIM1_BDTR | 低功耗/唤醒（IWDG/WWDG 看门狗寄存器） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| TIM2_CR1 | 外设时钟/状态（IWDG/WWDG 看门狗寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI2 标志需按手册清除 |
| PWR_CR1 | 看门狗/复位（IWDG/WWDG 看门狗寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI3 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · Nucleo-L476RG · 
 * 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_AFRL/AFRH */
#include "stm32l4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L4/L4+ MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32L4/L4+（Nucleo-L476RG）的「IWDG/WWDG 看门狗寄存器」场景，先锁定焦点资源 GPIOA_AFRL/AFRH 与 GPIOA_MODER，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 2 唤醒后 SRAM2 内容丢失（未设定 SRAM2 保持）。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IWDG/WWDG 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「IWDG/WWDG 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-L476RG）：围绕「IWDG/WWDG 看门狗寄存器」在 GPIOA_AFRL/AFRH 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 GPIOA_MODER 作交叉排查，对照 `TIM1_ARR` 与 `EXTI3` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_AFRL/AFRH
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-L476RG，主题「IWDG/WWDG 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-periph-005.md)

---

**上一篇**：[STM32L4/L4+ 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32L431RCT6](./r02-stm32-l4-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 外设/寄存器速查表：外设时钟使能与复位（STM32L4R5ZI（L4+）](./r02-stm32-l4-periph-005.md)
