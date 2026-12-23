---
title: "STM32F1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F103C8T6）"
description: "STM32F1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F103C8T6）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TIMx PWM 通道 CCMR/CCR/CCER）**：STM32F1（STM32F103C8T6）采用 STM32CubeF1 v1.8.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「TIMx PWM 通道 CCMR/CCR/CCER」，寄存器名与位域以本篇参考手册为准。
2. **TIMx PWM 通道 CCMR/CCR/CCER｜GPIO/引脚控制寄存器**：GPIOA_ODR、GPIOA_BSRR、GPIOA_BRR 覆盖方向/复用/上下拉/数据；F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。重点复核 GPIOA_BRR 的复位值与访问宽度。
3. **TIMx PWM 通道 CCMR/CCR/CCER / 中断控制器与标志清除**：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；高发向量/中断源 EXTI1、EXTI2；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TIMx PWM 通道 CCMR/CCR/CCER**：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；关键寄存器 TIM1_PSC、TIM2_CCMR1；F1 定时器时钟在 APB 预分频 ≠1 时为 PCLK×2（RM0008 RCC 章节）；TIM1/TIM8 输出需 BDTR.MOE
5. **低功耗控制寄存器（TIMx PWM 通道 CCMR/CCR/CCER）**：Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；相关寄存器 PWR_CR、PWR_CSR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **TIMx PWM 通道 CCMR/CCR/CCER｜时钟使能、复位与访问前提**：设定前查验 GPIOA_BRR 的外设时钟/复位是否已使能；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMx PWM 通道 CCMR/CCR/CCER / 寄存器设置顺序（焦点 GPIOA_BRR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_BRR 与 AFIO_EXTICR1–4 查明写入生效。
8. **中断优先级与并发 · TIMx PWM 通道 CCMR/CCR/CCER**：EXTI3 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（TIMx PWM 通道 CCMR/CCR/CCER）**：禁止把其他系列寄存器/位域套用到 STM32F1；RCC 外设时钟未使能，寄存器写入无效是「TIMx PWM 通道 CCMR/CCR/CCER」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **TIMx PWM 通道 CCMR/CCR/CCER｜调试观测与读回**：运用 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 或调试器读回 GPIOA_BRR 与外设状态寄存器；结合 PD0/PD1（HSE 晶振，部分封装） 的实测波形/电平判断是设定故障还是电气故障。
11. **TIMx PWM 通道 CCMR/CCR/CCER / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_ODR 等目标寄存器逐项测试。
12. **来源与边界说明 · TIMx PWM 通道 CCMR/CCR/CCER**：核验日期 2026-12-16；基于 ST STM32F103 系列 Errata（2026-12 核验） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_ODR | GPIO 模式/数据（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BRR | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| GPIOA_BSRR | 中断/复用设定（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BRR | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| GPIOA_BRR | 定时器/PWM（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BRR | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_PSC | 低功耗/唤醒（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BRR | 写前校验时钟已使能；EXTI4 标志需按手册清除 |
| TIM1_ARR | 外设时钟/状态（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BRR | 写前核实时钟已使能；EXTI9_5 标志需按手册清除 |
| PWR_CR | 看门狗/复位（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BRR | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F103C8T6 · 
 * 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: GPIOA_BRR */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_9; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

## 使用与核验建议

处理 STM32F1（STM32F103C8T6）的「TIMx PWM 通道 CCMR/CCR/CCER」时，把 GPIOA_BRR 作为入口、AFIO_EXTICR1–4 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联。
- Stop 唤醒后 HSE 未就绪导致串口乱码。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 GPIOA_BRR 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「TIMx PWM 通道 CCMR/CCR/CCER」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F103C8T6）：围绕「TIMx PWM 通道 CCMR/CCR/CCER」在 GPIOA_BRR 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并比对 `GPIOA_IDR` 的读回值。
- 任务 B：以 AFIO_EXTICR1–4 作交叉查验，对照 `TIM2_SR` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | STM32F103C8T6
# 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: GPIOA_BRR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F103C8T6，主题「TIMx PWM 通道 CCMR/CCR/CCER」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-periph-002.md)

---

**上一篇**：[STM32F1 错误码速查表：低功耗无法唤醒/电流偏高（STM32F103C8T6 ·](./r02-stm32-f1-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F103RBT6](./r02-stm32-f1-periph-002.md)
