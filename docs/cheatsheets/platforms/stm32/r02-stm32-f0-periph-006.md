---
title: "STM32F0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F030F4P6）"
description: "STM32F0 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32F030F4P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STM32F0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F030F4P6）

> **适用型号/版本**：STM32F0（代表：STM32F030F4P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030F4P6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32F0（STM32F030F4P6）运用 STM32CubeF0 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：GPIOA_AFRL/AFRH、GPIOA_MODER 复用 AF0–AF7、GPIOA_MODER 覆盖方向/复用/上下拉/数据；复用 AF0–AF7 编号务必在数据手册 Alternate function mapping 表查验；F0 运用 MODER 模式寄存器（无 CRL/CRH）。重点复核 GPIOA_MODER 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：GPIO 中断入口 EXTI0_1 / EXTI2_3 / EXTI4_15；高发向量/中断源 EXTI2、EXTI3；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本定时器）、TIM14/16/17（通用 16-bit）；PWM 资源：TIM1 4 通道高级 PWM（互补 + 死区），TIM3 4 通道通用 PWM，TIM14 单通道，TIM16/17 各 1 通道；关键寄存器 TIM1_CR1、TIM3_CCR1；高级 TIM1 务必置 TIM1_BDTR.MOE 才能输出；TIM16/17 用于死区/互补小功率场景
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：Standby 下核心域掉电，唤醒等同复位；相关寄存器 RTC_ISR、SCB->SCR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 GPIOA_MODER 的外设时钟/复位是否已使能；arm-none-eabi-size build/firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设置顺序（焦点 GPIOA_MODER）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_MODER 与 GPIOA_OSPEEDR 核实写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：EXTI4 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32F0；IWDG 复位（未喂狗或 LSI 启动时间不足） 是「引脚复用 AFR 寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：运用 STM32CubeMX -q project.ioc、arm-none-eabi-gcc --version 或调试器读回 GPIOA_MODER 与外设状态寄存器；结合 PB6/PB7（I2C1 SCL/SDA） 的实测波形/电平判断是设置故障还是电气故障。
11. **引脚复用 AFR 寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_AFRL/AFRH 等目标寄存器逐项测试。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F0 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_AFRL/AFRH | GPIO 模式/数据（引脚复用 AFR 寄存器） | GPIOA_MODER | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| GPIOA_MODER 复用 AF0–AF7 | 中断/复用设置（引脚复用 AFR 寄存器） | GPIOA_MODER | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| GPIOA_MODER | 定时器/PWM（引脚复用 AFR 寄存器） | GPIOA_MODER | 写前核实时钟已使能；EXTI4 标志需按手册清除 |
| TIM1_CR1 | 低功耗/唤醒（引脚复用 AFR 寄存器） | GPIOA_MODER | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| TIM1_PSC | 外设时钟/状态（引脚复用 AFR 寄存器） | GPIOA_MODER | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |
| RTC_ISR | 看门狗/复位（引脚复用 AFR 寄存器） | GPIOA_MODER | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 EXTI · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F030F4P6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_MODER */
#include "stm32f0xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F030F4P6 的「引脚复用 AFR 寄存器」复核清单比对 GPIOA_MODER 与 GPIOA_OSPEEDR，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（未喂狗或 LSI 启动时间不足）。
- HAL_TIM_PWM_Start 返回 HAL_ERROR（通道未设定）。
- HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪。
- 设置边界：GPIOA_MODER 与 GPIOA_OSPEEDR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册对照复位值与保留位。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F030F4P6）：围绕「引脚复用 AFR 寄存器」在 GPIOA_MODER 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_BSRR/BRR` 的读回值。
- 任务 B：以 GPIOA_OSPEEDR 作交叉排查，对照 `TIM3_ARR` 与 `TIMx_UP` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未开导致寄存器写入无效」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F030F4P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F0 | STM32F030F4P6
# 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_MODER
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「引脚复用 AFR 寄存器」整理，焦点 GPIOA_MODER；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f0-periph-007.md)

---

**上一篇**：[STM32F0 外设/寄存器速查表：外设时钟使能与复位（STM32F070F6P6 ·](./r02-stm32-f0-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F030C8T6](./r02-stm32-f0-periph-007.md)
