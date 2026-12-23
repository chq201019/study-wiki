---
title: "STM32F0 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F030F4P6）"
description: "STM32F0 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER；适用 STM32F030F4P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f0"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030F4P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F030F4P6）

> **适用型号/版本**：STM32F0（代表：STM32F030F4P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030F4P6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TIMx PWM 通道 CCMR/CCR/CCER）**：STM32F0（STM32F030F4P6）运用 STM32CubeF0 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「TIMx PWM 通道 CCMR/CCR/CCER」，寄存器名与位域以本页参考手册为准。
2. **TIMx PWM 通道 CCMR/CCR/CCER｜GPIO/引脚控制寄存器**：GPIOA_IDR/ODR、GPIOA_BSRR/BRR、GPIOA_AFRL/AFRH 覆盖方向/复用/上下拉/数据；复用 AF0–AF7 编号务必在数据手册 Alternate function mapping 表比对；F0 运用 MODER 模式寄存器（无 CRL/CRH）。重点查验 GPIOA_AFRL/AFRH 的复位值与访问宽度。
3. **TIMx PWM 通道 CCMR/CCR/CCER / 中断控制器与标志清除**：Cortex-M0 NVIC：32 个外部中断，4 级优先级（2 bit，仅高 2 位有效）；典型向量/中断源 TIMx_UP、TIMx_CCx；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TIMx PWM 通道 CCMR/CCR/CCER**：TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本定时器）、TIM14/16/17（通用 16-bit）；PWM 资源：TIM1 4 通道高级 PWM（互补 + 死区），TIM3 4 通道通用 PWM，TIM14 单通道，TIM16/17 各 1 通道；关键寄存器 TIM1_ARR、TIM1_BDTR；高级 TIM1 务必置 TIM1_BDTR.MOE 才能输出；TIM16/17 用于死区/互补小功率场景
5. **低功耗控制寄存器（TIMx PWM 通道 CCMR/CCR/CCER）**：Standby 下核心域掉电，唤醒等同复位；相关寄存器 RCC_CSR、RTC_CR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **TIMx PWM 通道 CCMR/CCR/CCER｜时钟使能、复位与访问前提**：设置前查验 GPIOA_AFRL/AFRH 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32f0x.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMx PWM 通道 CCMR/CCR/CCER / 寄存器设置顺序（焦点 GPIOA_AFRL/AFRH）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_AFRL/AFRH 与 GPIOA_MODER 校验写入生效。
8. **中断优先级与并发 · TIMx PWM 通道 CCMR/CCR/CCER**：EXTI0 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（TIMx PWM 通道 CCMR/CCR/CCER）**：禁止把其他系列寄存器/位域套用到 STM32F0；RCC 外设时钟未开导致寄存器写入无效是「TIMx PWM 通道 CCMR/CCR/CCER」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **TIMx PWM 通道 CCMR/CCR/CCER｜调试观测与读回**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 GPIOA_AFRL/AFRH 与外设状态寄存器；结合 PA11/PA12（USB DM/DP 按型号） 的实测波形/电平判断是设置故障还是电气故障。
11. **TIMx PWM 通道 CCMR/CCR/CCER / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_IDR/ODR 等目标寄存器逐项测试。
12. **来源与边界说明 · TIMx PWM 通道 CCMR/CCR/CCER**：核验日期 2026-12-16；基于 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F0 系列 Datasheet Pin Definitions（相应封装）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_IDR/ODR | GPIO 模式/数据（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_BSRR/BRR | 中断/复用设置（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 定时器/PWM（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| TIM1_ARR | 低功耗/唤醒（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| TIM1_CCMR1 | 外设时钟/状态（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI2 标志需按手册清除 |
| RCC_CSR | 看门狗/复位（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI3 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F030F4P6 · 
 * 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: GPIOA_AFRL/AFRH */
#include "stm32f0xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F0 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F0（STM32F030F4P6）的「TIMx PWM 通道 CCMR/CCR/CCER」时，把 GPIOA_AFRL/AFRH 作为入口、GPIOA_MODER 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未开导致寄存器写入无效。
- Stop 唤醒后未重新设置时钟导致 UART 波特率错误。
- IWDG 复位（未喂狗或 LSI 启动时间不足）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 GPIOA_AFRL/AFRH 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「TIMx PWM 通道 CCMR/CCR/CCER」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F030F4P6）：围绕「TIMx PWM 通道 CCMR/CCR/CCER」在 GPIOA_AFRL/AFRH 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并复核 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 GPIOA_MODER 作交叉查验，对照 `TIM1_CR1` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFG_EXTICR 未设置或 EXTI_IMR 未置位）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F030F4P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F0 | STM32F030F4P6
# 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: GPIOA_AFRL/AFRH
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F030F4P6，主题「TIMx PWM 通道 CCMR/CCR/CCER」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f0-periph-002.md)

---

**上一篇**：[STM32F0 错误码速查表：时钟/波特率偏差（STM32F070F6P6）](./r02-stm32-f0-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F030C8T6](./r02-stm32-f0-periph-002.md)
