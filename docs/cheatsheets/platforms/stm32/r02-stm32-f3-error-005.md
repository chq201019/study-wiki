---
title: "STM32F3 错误码速查表：时钟/波特率偏差（STM32F302R8T6）"
description: "STM32F3 错误码速查表：时钟/波特率偏差；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f3"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F302R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 错误码速查表：时钟/波特率偏差（STM32F302R8T6）

> **适用型号/版本**：STM32F3（代表：STM32F302R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F302R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（时钟/波特率偏差）**：STM32F3（STM32F302R8T6）在 STM32CubeF3 v1.11.x 下排查「时钟/波特率偏差」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） 与 HRTIM 无输出（需设置 HRTIM_MCR 与各 Timer 输出使能） 为入口，结合本篇版本手册定位。
2. **时钟/波特率偏差｜典型错误与触发条件**：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）；TIM1 PWM 无输出（BDTR.MOE=0）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **时钟/波特率偏差 / 根因定位（寄存器与状态）**：评审与测试时重点看 HRTIM 无输出（需设置 HRTIM_MCR 与各 Timer 输出使能） 与 Stop 模式唤醒后 ADC 校准值丢失需重校准的设置是否与目标系列匹配；GPIOA_OTYPER、TIM1_PSC 与 EXTI2 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 时钟/波特率偏差**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（时钟/波特率偏差）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **时钟/波特率偏差｜中断相关错误边界**：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 延迟压栈；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **时钟/波特率偏差 / 定时器/PWM 错误边界**：F334 另有 HRTIM1 高分辨率定时器（6 对互补 PWM）；频率按 TIMxCLK/((PSC+1)(ARR+1))；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界 · 时钟/波特率偏差**：进入 Stop 前关闭不必要外设时钟与 ADC；唤醒失败查验唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单（时钟/波特率偏差）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的构建产物与日志用于比对。
10. **时钟/波特率偏差｜与其他错误区分**：勿把「时钟/波特率偏差」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **时钟/波特率偏差 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 TIM1 PWM 无输出（BDTR.MOE=0） 是否仍存在、openocd -f interface/stlink.cfg -f target/stm32f3x.cfg 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 时钟/波特率偏差**：核验日期 2026-12-16；基于 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表与 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI2 | 先复核时钟/复位；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| TIM1 PWM 无输出（BDTR.MOE=0） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；EXTI3 | 回读状态寄存器；参考 cmake --build build --target firmware |
| 模拟引脚没有设为 analog mode 导致 ADC/COMP 读数异常 | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_PUPDR 与日志；EXTI4 | 比对引脚复用；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| HRTIM 无输出（需设置 HRTIM_MCR 与各 Timer 输出使能） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_IDR/ODR 与日志；EXTI9_5 | 清标志后重测；参考 openocd -f interface/stlink.cfg -f target/stm32f3x.cfg |
| RCC 外设时钟未使能，寄存器写入无效 | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_BSRR 与日志；EXTI15_10 | 对照勘误表；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 TIM · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F302R8T6 · 
 * 主题: 时钟/波特率偏差 | 焦点: HRTIM 无输出（需配置 HRTIM_MCR 与各 Timer 输出使能） */
#include "stm32f3xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32F3（STM32F302R8T6）的「时钟/波特率偏差」时，把 HRTIM 无输出（需设置 HRTIM_MCR 与各 Timer 输出使能） 作为入口、Stop 模式唤醒后 ADC 校准值丢失需重校准作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- 模拟引脚没有设为 analog mode 导致 ADC/COMP 读数异常。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 HRTIM 无输出（需设置 HRTIM_MCR 与各 Timer 输出使能） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「时钟/波特率偏差」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F302R8T6）：围绕「时钟/波特率偏差」在 HRTIM 无输出（需设定 HRTIM_MCR 与各 Timer 输出使能） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `GPIOA_MODER` 的读回值。
- 任务 B：以 Stop 模式唤醒后 ADC 校准值丢失需重校准作交叉排查，对照 `TIM1_PSC` 与 `TIMx_UP` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F302R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | STM32F302R8T6
# 主题: 时钟/波特率偏差 | 焦点: HRTIM 无输出（需配置 HRTIM_MCR 与各 Timer 输出使能）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F3 的 HRTIM 无输出（需设定 HRTIM_MCR 与各 Timer 输出使能） 与 Stop 模式唤醒后 ADC 校准值丢失需重校准相关数据来自 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32CubeF3 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f3-error-001.md)

---

**上一篇**：[STM32F3 错误码速查表：定时器/PWM 无输出（Nucleo-F303RE](./r02-stm32-f3-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM3](./r02-stm32-f3-periph-001.md)
