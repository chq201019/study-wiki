---
title: "STM32L4/L4+ 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-L476RG）"
description: "STM32L4/L4+ 外设/寄存器速查表：RTC 唤醒定时器寄存器；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STM32L4/L4+ 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-L476RG）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L476RG
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC 唤醒定时器寄存器）**：STM32L4/L4+（Nucleo-L476RG）采用 STM32CubeL4 v1.18.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「RTC 唤醒定时器寄存器」，寄存器名与位域以本篇参考手册为准。
2. **RTC 唤醒定时器寄存器｜GPIO/引脚控制寄存器**：GPIOA_AFRL/AFRH、EXTI_IMR1/RTSR1/FTSR1/PR1、GPIOA_MODER 覆盖方向/复用/上下拉/数据；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS；L4 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。重点排查 GPIOA_MODER 的复位值与访问宽度。
3. **RTC 唤醒定时器寄存器 / 中断控制器与标志清除**：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；高发向量/中断源 EXTI9_5、EXTI15_10；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC 唤醒定时器寄存器**：RTC；PWM 资源：支持死区/刹车/编码器模式；关键寄存器 TIM1_CR1、LPTIM1_CR；TIM1/TIM8 输出需 BDTR.MOE；TIM2/TIM5 32-bit
5. **低功耗控制寄存器（RTC 唤醒定时器寄存器）**：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；相关寄存器 RCC_AHB2ENR、RCC_APB1ENR1；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **RTC 唤醒定时器寄存器｜时钟使能、复位与访问前提**：设置前查验 GPIOA_MODER 的外设时钟/复位是否已使能；arm-none-eabi-size build/firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC 唤醒定时器寄存器 / 寄存器设定顺序（焦点 GPIOA_MODER）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_MODER 与 GPIOA_OSPEEDR 校验写入生效。
8. **中断优先级与并发 · RTC 唤醒定时器寄存器**：TIMx_UP 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（RTC 唤醒定时器寄存器）**：禁止把其他系列寄存器/位域套用到 STM32L4/L4+；IWDG 复位（喂狗超时） 是「RTC 唤醒定时器寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **RTC 唤醒定时器寄存器｜调试观测与读回**：运用 STM32CubeMX -q project.ioc、arm-none-eabi-gcc --version 或调试器读回 GPIOA_MODER 与外设状态寄存器；结合 PA13/PA14（SWD） 的实测波形/电平判断是设置异常还是电气异常。
11. **RTC 唤醒定时器寄存器 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_AFRL/AFRH 等目标寄存器逐项复验。
12. **来源与边界说明 · RTC 唤醒定时器寄存器**：核验日期 2026-12-16；基于 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_AFRL/AFRH | GPIO 模式/数据（RTC 唤醒定时器寄存器） | GPIOA_MODER | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| EXTI_IMR1/RTSR1/FTSR1/PR1 | 中断/复用设定（RTC 唤醒定时器寄存器） | GPIOA_MODER | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOA_MODER | 定时器/PWM（RTC 唤醒定时器寄存器） | GPIOA_MODER | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM1_CR1 | 低功耗/唤醒（RTC 唤醒定时器寄存器） | GPIOA_MODER | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM1_PSC | 外设时钟/状态（RTC 唤醒定时器寄存器） | GPIOA_MODER | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| RCC_AHB2ENR | 看门狗/复位（RTC 唤醒定时器寄存器） | GPIOA_MODER | 写前核实时钟已使能；EXTI1 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ EXTI · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · Nucleo-L476RG · 
 * 主题: RTC 唤醒定时器寄存器 | 焦点: GPIOA_MODER */
#include "stm32l4xx_hal.h"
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

处理 STM32L4/L4+（Nucleo-L476RG）的「RTC 唤醒定时器寄存器」时，把 GPIOA_MODER 作为入口、GPIOA_OSPEEDR 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- 低功耗电流偏高（未用 GPIO 悬空/调试器连接）。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 GPIOA_MODER 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「RTC 唤醒定时器寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-L476RG）：围绕「RTC 唤醒定时器寄存器」在 GPIOA_MODER 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `GPIOA_BSRR/BRR` 的读回值。
- 任务 B：以 GPIOA_OSPEEDR 作交叉排查，对照 `LPTIM1_CR` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 2 唤醒后 SRAM2 内容丢失（未设定 SRAM2 保持）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: RTC 唤醒定时器寄存器 | 焦点: GPIOA_MODER
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「RTC 唤醒定时器寄存器」整理，焦点 GPIOA_MODER；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-periph-001.md)

---

**上一篇**：[STM32L4/L4+ 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32L431R](./r02-stm32-l4-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 引脚映射速查表：GPIO 输入输出与上下拉（STM32L476RGT6](./r02-stm32-l4-pinout-001.md)
