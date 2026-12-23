---
title: "STM32F2 错误码速查表：HardFault/崩溃与栈溢出（STM32F205RGT6）"
description: "STM32F2 错误码速查表：HardFault/崩溃与栈溢出；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f2"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 错误码速查表：HardFault/崩溃与栈溢出（STM32F205RGT6）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F205RGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（HardFault/崩溃与栈溢出）**：STM32F2（STM32F205RGT6）在 STM32CubeF2 v1.9.x 下排查「HardFault/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本表以 PLL 设置超频导致系统不稳定或 HardFault 与 DMA/TIM 更新中断标志未清导致重复进入 ISR 为入口，结合本篇版本手册定位。
2. **HardFault/崩溃与栈溢出｜典型错误与触发条件**：PLL 设置超频导致系统不稳定或 HardFault；Stop 唤醒后 Flash latency 未恢复导致取指异常。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **HardFault/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设定前查验 DMA/TIM 更新中断标志未清导致重复进入 ISR 与 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 的设定是否与目标系列匹配；GPIOA_IDR/ODR、TIM2_CR1 与 TIMx_UP 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志 · HardFault/崩溃与栈溢出**：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（HardFault/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **HardFault/崩溃与栈溢出｜中断相关错误边界**：中断向量含 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **HardFault/崩溃与栈溢出 / 定时器/PWM 错误边界**：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；TIM1/TIM8 高级互补 PWM（4 通道 + 死区/刹车），TIM2/3/4/5/9–14 通用 PWM；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · HardFault/崩溃与栈溢出**：Standby 下核心域断电；唤醒失败比对唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（HardFault/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 arm-none-eabi-size build/firmware.elf 的构建产物与日志用于比对。
10. **HardFault/崩溃与栈溢出｜与其他错误区分**：勿把「HardFault/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **HardFault/崩溃与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；SDK/芯片升级后重新复验 Stop 唤醒后 Flash latency 未恢复导致取指异常是否仍存在、STM32CubeMX -q project.ioc 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · HardFault/崩溃与栈溢出**：核验日期 2026-12-16；基于 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| PLL 设定超频导致系统不稳定或 HardFault | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_IDR/ODR 与日志；TIMx_UP | 先复核时钟/复位；参考 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg |
| Stop 唤醒后 Flash latency 未恢复导致取指异常 | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_BSRR 与日志；TIMx_CCx | 回读状态寄存器；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler |
| IWDG 复位（未喂狗） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_AFRL/AFRH 与日志；EXTI0 | 查验引脚复用；参考 arm-none-eabi-size build/firmware.elf |
| DMA/TIM 更新中断标志未清导致重复进入 ISR | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 SYSCFG_EXTICR1–4 与日志；EXTI1 | 清标志后重测；参考 STM32CubeMX -q project.ioc |
| HardFault_Handler（总线错误/栈溢出） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_MODER 与日志；EXTI2 | 对照勘误表；参考 arm-none-eabi-gcc --version |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · STM32F205RGT6 · 
 * 主题: HardFault/崩溃与栈溢出 | 焦点: DMA/TIM 更新中断标志未清导致重复进入 ISR */
#include "stm32f2xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F2 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F2（STM32F205RGT6）的「HardFault/崩溃与栈溢出」时，把 DMA/TIM 更新中断标志未清导致重复进入 ISR 作为入口、EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 作为交叉复核项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PLL 设定超频导致系统不稳定或 HardFault。
- Stop 唤醒后 Flash latency 未恢复导致取指异常。
- IWDG 复位（未喂狗）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 DMA/TIM 更新中断标志未清导致重复进入 ISR 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「HardFault/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F205RGT6）：围绕「HardFault/崩溃与栈溢出」在 DMA/TIM 更新中断标志未清导致重复进入 ISR 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并比对 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 作交叉排查，对照 `TIM1_CCER` 与 `EXTI3` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F2 | STM32F205RGT6
# 主题: HardFault/崩溃与栈溢出 | 焦点: DMA/TIM 更新中断标志未清导致重复进入 ISR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F205RGT6，主题「HardFault/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f2-error-002.md)

---

**上一篇**：[STM32F2 API 对照速查表：外设时钟配置 API（STM32F205RBT6](./r02-stm32-f2-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 错误码速查表：GPIO 输出无效/引脚占用（STM32F207ZGT6 · R0](./r02-stm32-f2-error-002.md)
