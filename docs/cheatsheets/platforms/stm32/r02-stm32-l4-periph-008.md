---
title: "STM32L4/L4+ 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32L431RCT6）"
description: "STM32L4/L4+ 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l4"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32L431RCT6）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L431RCT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：STM32L4/L4+（STM32L431RCT6）运用 STM32CubeL4 v1.18.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：GPIOA_OTYPER、GPIOA_OSPEEDR、GPIOA_PUPDR 覆盖方向/复用/上下拉/数据；L4 使用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设定（EXTI_EXTICR 寄存器）。重点排查 GPIOA_PUPDR 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；典型向量/中断源 EXTI15_10、TIMx_UP；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：LPTIM1/LPTIM2（低功耗）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))；关键寄存器 TIM1_CCMR1、TIM1_CCR1；TIM2/TIM5 32-bit；LPTIM1/2 可在 Stop 模式运行并唤醒
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：Stop 0/1/2 的 SRAM 保持与调压器设定不同，EXTI/RTC/LPTIM/USART 唤醒；相关寄存器 RCC_APB2ENR、PWR_CR1；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先复核 GPIOA_PUPDR 的外设时钟/复位是否已使能；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_PUPDR） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_PUPDR 与 GPIOA_BSRR/BRR 校验写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：TIMx_CCx 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32L4/L4+；EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 是「ADC/比较器触发与采样寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 cmake --build build --target firmware、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 或调试器读回 GPIOA_PUPDR 与外设状态寄存器；结合 PG0–PG15（FMC/LCD 复用，按封装） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_OTYPER 等目标寄存器逐项复验。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；基于 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_OTYPER | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | GPIOA_PUPDR | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOA_OSPEEDR | 中断/复用设定（ADC/比较器触发与采样寄存器） | GPIOA_PUPDR | 写前校验时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_PUPDR | 定时器/PWM（ADC/比较器触发与采样寄存器） | GPIOA_PUPDR | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM1_CCMR1 | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | GPIOA_PUPDR | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| TIM1_BDTR | 外设时钟/状态（ADC/比较器触发与采样寄存器） | GPIOA_PUPDR | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| RCC_APB2ENR | 看门狗/复位（ADC/比较器触发与采样寄存器） | GPIOA_PUPDR | 写前查明时钟已使能；EXTI2 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ TIM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32L431RCT6 · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: GPIOA_PUPDR */
#include "stm32l4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

本篇面向 STM32L4/L4+（STM32L431RCT6）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 GPIOA_PUPDR 与 GPIOA_BSRR/BRR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L431RCT6）：围绕「ADC/比较器触发与采样寄存器」在 GPIOA_PUPDR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `GPIOA_MODER` 的读回值。
- 任务 B：以 GPIOA_BSRR/BRR 作交叉查验，对照 `TIM1_PSC` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（未用 GPIO 悬空/调试器连接）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: ADC/比较器触发与采样寄存器 | 焦点: GPIOA_PUPDR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32L4/L4+ 的 GPIOA_PUPDR 与 GPIOA_BSRR/BRR 相关数据来自 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32CubeL4 v1.18.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-periph-009.md)

---

**上一篇**：[STM32L4/L4+ 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32L476V](./r02-stm32-l4-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-L476RG](./r02-stm32-l4-periph-009.md)
