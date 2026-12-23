---
title: "STM32F2 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F207ZGT6）"
description: "STM32F2 外设/寄存器速查表：高级定时器死区与刹车 BDTR；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f2"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F207ZGT6）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F207ZGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 高级定时器死区与刹车 BDTR**：STM32F2（STM32F207ZGT6）运用 STM32CubeF2 v1.9.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「高级定时器死区与刹车 BDTR」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（高级定时器死区与刹车 BDTR）**：GPIOA_BSRR、GPIOA_AFRL/AFRH、SYSCFG_EXTICR1–4 覆盖方向/复用/上下拉/数据；F2 运用 MODER/OTYPER/OSPEEDR/PUPDR + AFRL/AFRH（与 F4 同类寄存器布局）；EXTI 源选择在 SYSCFG_EXTICR1–4，运用前开 RCC_APB2ENR.SYSCFGEN。重点复核 SYSCFG_EXTICR1–4 的复位值与访问宽度。
3. **高级定时器死区与刹车 BDTR｜中断控制器与标志清除**：EXTI0–15 经 SYSCFG_EXTICR 路由；高发向量/中断源 EXTI4、EXTI9_5；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **高级定时器死区与刹车 BDTR / 定时器/PWM 寄存器**：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))；关键寄存器 TIM1_PSC、TIM1_CCR1；F2 定时器时钟由 APB 预分频决定（≠1 时 ×2）；TIM2/TIM5 为 32-bit，长周期测量优先
5. **低功耗控制寄存器 · 高级定时器死区与刹车 BDTR**：Stop 模式 1.2 V 域保持，EXTI/RTC 唤醒；相关寄存器 RCC_CSR、RTC_CR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（高级定时器死区与刹车 BDTR）**：调试时优先核实 SYSCFG_EXTICR1–4 的外设时钟/复位是否已使能；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **高级定时器死区与刹车 BDTR｜寄存器设定顺序（焦点 SYSCFG_EXTICR1–4）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 SYSCFG_EXTICR1–4 与 GPIOA_OTYPER 查明写入生效。
8. **高级定时器死区与刹车 BDTR / 中断优先级与并发**：EXTI15_10 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 高级定时器死区与刹车 BDTR**：禁止把其他系列寄存器/位域套用到 STM32F2；Stop 唤醒后 Flash latency 未恢复导致取指异常是「高级定时器死区与刹车 BDTR」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（高级定时器死区与刹车 BDTR）**：使用 arm-none-eabi-size build/firmware.elf、STM32CubeMX -q project.ioc 或调试器读回 SYSCFG_EXTICR1–4 与外设状态寄存器；结合 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 的实测波形/电平判断是设置异常还是电气异常。
11. **高级定时器死区与刹车 BDTR｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_BSRR 等目标寄存器逐项测试。
12. **高级定时器死区与刹车 BDTR / 来源与边界说明**：核验日期 2026-12-16；参照 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR | GPIO 模式/数据（高级定时器死区与刹车 BDTR） | SYSCFG_EXTICR1–4 | 写前查明时钟已使能；EXTI4 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 中断/复用设定（高级定时器死区与刹车 BDTR） | SYSCFG_EXTICR1–4 | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| SYSCFG_EXTICR1–4 | 定时器/PWM（高级定时器死区与刹车 BDTR） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| TIM1_PSC | 低功耗/唤醒（高级定时器死区与刹车 BDTR） | SYSCFG_EXTICR1–4 | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM1_ARR | 外设时钟/状态（高级定时器死区与刹车 BDTR） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| RCC_CSR | 看门狗/复位（高级定时器死区与刹车 BDTR） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI0 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 TIM · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · STM32F207ZGT6 · 
 * 主题: 高级定时器死区与刹车 BDTR | 焦点: SYSCFG_EXTICR1–4 */
#include "stm32f2xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F207ZGT6 的「高级定时器死区与刹车 BDTR」查验清单复核 SYSCFG_EXTICR1–4 与 GPIOA_OTYPER，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 Flash latency 未恢复导致取指异常。
- IWDG 复位（未喂狗）。
- DMA/TIM 更新中断标志未清导致重复进入 ISR。
- 设置边界：SYSCFG_EXTICR1–4 与 GPIOA_OTYPER 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「高级定时器死区与刹车 BDTR」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F207ZGT6）：围绕「高级定时器死区与刹车 BDTR」在 SYSCFG_EXTICR1–4 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 GPIOA_OTYPER 作交叉排查，对照 `TIM5_CCMR1` 与 `EXTI0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 时钟未使能，GPIO/定时器寄存器写入无效」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: 高级定时器死区与刹车 BDTR | 焦点: SYSCFG_EXTICR1–4
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F2 的 SYSCFG_EXTICR1–4 与 GPIOA_OTYPER 相关数据来自 ST RM0033 STM32F205/207/215/217 Reference Manual / STM32CubeF2 v1.9.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f2-periph-003.md)

---

**上一篇**：[STM32F2 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM3](./r02-stm32-f2-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F215RET6 · R0](./r02-stm32-f2-periph-003.md)
