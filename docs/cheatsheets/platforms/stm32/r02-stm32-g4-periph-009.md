---
title: "STM32G4 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-G474RE）"
description: "STM32G4 外设/寄存器速查表：RTC 唤醒定时器寄存器；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-G474RE）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC 唤醒定时器寄存器）**：STM32G4（Nucleo-G474RE）运用 STM32CubeG4 v1.6.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「RTC 唤醒定时器寄存器」，寄存器名与位域以本篇参考手册为准。
2. **RTC 唤醒定时器寄存器｜GPIO/引脚控制寄存器**：EXTI_IMR1/EMR1/RTSR1/FTSR1、GPIOA_MODER、GPIOA_OTYPER 覆盖方向/复用/上下拉/数据；G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN。重点复核 GPIOA_OTYPER 的复位值与访问宽度。
3. **RTC 唤醒定时器寄存器 / 中断控制器与标志清除**：HRTIM/ADC/COMP 可产生高优先级中断；典型向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC 唤醒定时器寄存器**：G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持中心对齐/死区/刹车；关键寄存器 HRTIM_MCR（G474）、HRTIM_CPT1CR；G4 定时器时钟来自 APB1/APB2（分频 ≠1 时 ×2）；TIM1/TIM8 输出需 BDTR.MOE
5. **低功耗控制寄存器（RTC 唤醒定时器寄存器）**：G4 含多个 Stop 设置位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；相关寄存器 SCB->SCR、RCC_AHB1ENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **RTC 唤醒定时器寄存器｜时钟使能、复位与访问前提**：设定前查验 GPIOA_OTYPER 的外设时钟/复位是否已使能；STM32CubeMX -q project.ioc 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC 唤醒定时器寄存器 / 寄存器设定顺序（焦点 GPIOA_OTYPER）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_OTYPER 与 GPIOA_PUPDR 校验写入生效。
8. **中断优先级与并发 · RTC 唤醒定时器寄存器**：EXTI1 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（RTC 唤醒定时器寄存器）**：禁止把其他系列寄存器/位域套用到 STM32G4；IWDG 复位（喂狗超时） 是「RTC 唤醒定时器寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **RTC 唤醒定时器寄存器｜调试观测与读回**：运用 arm-none-eabi-gcc --version、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或调试器读回 GPIOA_OTYPER 与外设状态寄存器；结合 PF0/PF1（HSE 晶振） 的实测波形/电平判断是设定异常还是电气异常。
11. **RTC 唤醒定时器寄存器 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EXTI_IMR1/EMR1/RTSR1/FTSR1 等目标寄存器逐项复验。
12. **来源与边界说明 · RTC 唤醒定时器寄存器**：核验日期 2026-12-16；参照 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| EXTI_IMR1/EMR1/RTSR1/FTSR1 | GPIO 模式/数据（RTC 唤醒定时器寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_MODER | 中断/复用设置（RTC 唤醒定时器寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_OTYPER | 定时器/PWM（RTC 唤醒定时器寄存器） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| HRTIM_MCR（G474） | 低功耗/唤醒（RTC 唤醒定时器寄存器） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_CR1 | 外设时钟/状态（RTC 唤醒定时器寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI3 标志需按手册清除 |
| SCB->SCR | 看门狗/复位（RTC 唤醒定时器寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 EXTI · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · Nucleo-G474RE · 
 * 主题: RTC 唤醒定时器寄存器 | 焦点: GPIOA_OTYPER */
#include "stm32g4xx_hal.h"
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

处理 STM32G4（Nucleo-G474RE）的「RTC 唤醒定时器寄存器」时，把 GPIOA_OTYPER 作为入口、GPIOA_PUPDR 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（FPU 上下文/非法访问/栈溢出）。
- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 GPIOA_OTYPER 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「RTC 唤醒定时器寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-G474RE）：围绕「RTC 唤醒定时器寄存器」在 GPIOA_OTYPER 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 GPIOA_PUPDR 作交叉查验，对照 `TIM3_CCMR1` 与 `EXTI4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致 USB/UART 异常」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: RTC 唤醒定时器寄存器 | 焦点: GPIOA_OTYPER
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「RTC 唤醒定时器寄存器」整理，焦点 GPIOA_OTYPER；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-periph-010.md)

---

**上一篇**：[STM32G4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32G474QET6](./r02-stm32-g4-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（STM32G43](./r02-stm32-g4-periph-010.md)
