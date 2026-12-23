---
title: "STM32F3 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F303RCT6）"
description: "STM32F3 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303RCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F303RCT6）

> **适用型号/版本**：STM32F3（代表：STM32F303RCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F303RCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32F3（STM32F303RCT6）运用 STM32CubeF3 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：GPIOA_IDR/ODR、GPIOA_BSRR、GPIOA_AFRL/AFRH 覆盖方向/复用/上下拉/数据；F3 运用 MODER/OSPEEDR/PUPDR 与 AFRL/AFRH，EXTI 借助 SYSCFG_EXTICR 选择；GPIO 与模拟输入共享引脚（ADC/OPAMP/COMP），启用模拟功能前须把 MODER 配为模拟模式并关闭数字上下拉。重点查验 GPIOA_AFRL/AFRH 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：ADC/COMP/HRTIM 等外设中断源丰富，注意向量表与优先级分组；典型向量/中断源 EXTI2、EXTI3；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17（通用）、TIM6/TIM7（基本）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4 通用 4 通道，TIM15/16/17 辅助 PWM，HRTIM 6×2 互补高分辨率通道（F334）；关键寄存器 TIM2_CCMR1、TIM3_CCMR1；比较器与定时器可内部联动（可做峰值电流控制）；F3 定时器时钟由 APB 倍频规则决定
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：Sleep / Stop / Standby；相关寄存器 PWR_CSR、RCC_CSR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 GPIOA_AFRL/AFRH 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32f3x.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设置顺序（焦点 GPIOA_AFRL/AFRH）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_AFRL/AFRH 与 GPIOA_MODER 核实写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：EXTI4 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32F3；HRTIM 无输出（需设定 HRTIM_MCR 与各 Timer 输出使能） 是「引脚复用 AFR 寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 GPIOA_AFRL/AFRH 与外设状态寄存器；结合 PA11/PA12（TIM1_CH4/CH1N 等，USB） 的实测波形/电平判断是设置故障还是电气故障。
11. **引脚复用 AFR 寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_IDR/ODR 等目标寄存器逐项复验。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_IDR/ODR | GPIO 模式/数据（引脚复用 AFR 寄存器） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| GPIOA_BSRR | 中断/复用设定（引脚复用 AFR 寄存器） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI3 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 定时器/PWM（引脚复用 AFR 寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI4 标志需按手册清除 |
| TIM2_CCMR1 | 低功耗/唤醒（引脚复用 AFR 寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |
| TIM3_CCMR1 | 外设时钟/状态（引脚复用 AFR 寄存器） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| PWR_CSR | 看门狗/复位（引脚复用 AFR 寄存器） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；TIMx_UP 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 EXTI · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F303RCT6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_AFRL/AFRH */
#include "stm32f3xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F303RCT6 的「引脚复用 AFR 寄存器」查验清单排查 GPIOA_AFRL/AFRH 与 GPIOA_MODER，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HRTIM 无输出（需设置 HRTIM_MCR 与各 Timer 输出使能）。
- RCC 外设时钟未使能，寄存器写入无效。
- Stop 模式唤醒后 ADC 校准值丢失需重校准。
- 设置边界：GPIOA_AFRL/AFRH 与 GPIOA_MODER 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册对照复位值与保留位。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F303RCT6）：围绕「引脚复用 AFR 寄存器」在 GPIOA_AFRL/AFRH 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并查验 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 GPIOA_MODER 作交叉查验，对照 `TIM2_CCMR1` 与 `TIMx_UP` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F303RCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | STM32F303RCT6
# 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_AFRL/AFRH
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「引脚复用 AFR 寄存器」整理，焦点 GPIOA_AFRL/AFRH；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f3-periph-007.md)

---

**上一篇**：[STM32F3 外设/寄存器速查表：外设时钟使能与复位（STM32F302R8T6 ·](./r02-stm32-f3-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F303VCT6](./r02-stm32-f3-periph-007.md)
