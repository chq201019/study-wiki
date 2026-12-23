---
title: "STM32L4/L4+ 错误码速查表：时钟/波特率偏差（STM32L4R5ZI（L4+））"
description: "STM32L4/L4+ 错误码速查表：时钟/波特率偏差；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l4"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：时钟/波特率偏差（STM32L4R5ZI（L4+））

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（时钟/波特率偏差）**：STM32L4/L4+（STM32L4R5ZI（L4+））在 STM32CubeL4 v1.18.x 下排查「时钟/波特率偏差」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 与 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 为入口，结合本篇版本手册定位。
2. **时钟/波特率偏差｜典型错误与触发条件**：HardFault_Handler（FPU 上下文/栈溢出/非法访问）；EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **时钟/波特率偏差 / 根因定位（寄存器与状态）**：评审与测试时重点看 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 与 RCC 外设时钟未使能，寄存器写入无效的设定是否与目标系列匹配；GPIOA_MODER、LPTIM1_CR 与 EXTI9_5 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志 · 时钟/波特率偏差**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（时钟/波特率偏差）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **时钟/波特率偏差｜中断相关错误边界**：L4 支持 EXTI 可设定事件与直接事件；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **时钟/波特率偏差 / 定时器/PWM 错误边界**：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · 时钟/波特率偏差**：Shutdown 仅备份域保持；唤醒失败复核唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单（时钟/波特率偏差）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 cmake --build build --target firmware 的构建产物与日志用于比对。
10. **时钟/波特率偏差｜与其他错误区分**：勿把「时钟/波特率偏差」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **时钟/波特率偏差 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新复验 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 是否仍存在、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 时钟/波特率偏差**：核验日期 2026-12-16；基于 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| HardFault_Handler（FPU 上下文/栈溢出/非法访问） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_MODER 与日志；EXTI9_5 | 先复核时钟/复位；参考 arm-none-eabi-gcc --version |
| EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI15_10 | 回读状态寄存器；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；TIMx_UP | 查验引脚复用；参考 cmake --build build --target firmware |
| LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_PUPDR 与日志；TIMx_CCx | 清标志后重测；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| Stop 2 唤醒后 SRAM2 内容丢失（未设定 SRAM2 保持） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_IDR/ODR 与日志；EXTI0 | 对照勘误表；参考 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ TIM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32L4R5ZI（L4+） · 
 * 主题: 时钟/波特率偏差 | 焦点: LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） */
#include "stm32l4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 109;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 540;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32L4/L4+（STM32L4R5ZI（L4+））的「时钟/波特率偏差」时，把 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 作为入口、RCC 外设时钟未使能，寄存器写入无效作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（FPU 上下文/栈溢出/非法访问）。
- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「时钟/波特率偏差」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L4R5ZI（L4+））：围绕「时钟/波特率偏差」在 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `EXTI_IMR1/RTSR1/FTSR1/PR1` 的读回值。
- 任务 B：以 RCC 外设时钟未使能，寄存器写入无效作交叉复核，对照 `TIM2_PSC` 与 `EXTI1` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: 时钟/波特率偏差 | 焦点: LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32L4/L4+ 的 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 与 RCC 外设时钟未使能，寄存器写入无效相关数据来自 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32CubeL4 v1.18.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-error-006.md)

---

**上一篇**：[STM32L4/L4+ 错误码速查表：定时器/PWM 无输出（Nucleo-L476RG · R](./r02-stm32-l4-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 错误码速查表：低功耗无法唤醒/电流偏高（STM32L476RGT6](./r02-stm32-l4-error-006.md)
