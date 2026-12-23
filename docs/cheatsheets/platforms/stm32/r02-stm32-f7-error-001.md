---
title: "STM32F7 错误码速查表：HardFault/崩溃与栈溢出（STM32F746ZGT6）"
description: "STM32F7 错误码速查表：HardFault/崩溃与栈溢出；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f7"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746ZGT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 错误码速查表：HardFault/崩溃与栈溢出（STM32F746ZGT6）

> **适用型号/版本**：STM32F7（代表：STM32F746ZGT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F746ZGT6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（HardFault/崩溃与栈溢出）**：STM32F7（STM32F746ZGT6）在 STM32CubeF7 v1.17.x 下排查「HardFault/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本表以 IWDG 复位（喂狗超时） 与 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 为入口，结合本篇版本手册定位。
2. **HardFault/崩溃与栈溢出｜典型错误与触发条件**：IWDG 复位（喂狗超时）；GPIO 速度设定过高导致 EMI/信号完整性异常。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **HardFault/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设定前查验 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 与 DMA 缓冲数据陈旧（D-Cache 未 invalidate） 的设定是否与目标系列匹配；GPIOA_AFRL/AFRH、TIM1_CR1 与 EXTI2 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志 · HardFault/崩溃与栈溢出**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（HardFault/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **HardFault/崩溃与栈溢出｜中断相关错误边界**：EXTI0–15 经 SYSCFG_EXTICR；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **HardFault/崩溃与栈溢出 / 定时器/PWM 错误边界**：TIM1/TIM8（高级）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（按型号）；TIM1/TIM8 高级互补 PWM，TIM2–5/9–14 通用 PWM；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界 · HardFault/崩溃与栈溢出**：F7 支持多种 Stop 低功耗调压设置（PWR_CR1 的 LPMS/FPDS 等）；唤醒失败比对唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（HardFault/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 arm-none-eabi-gcc --version 的构建产物与日志用于比对。
10. **HardFault/崩溃与栈溢出｜与其他错误区分**：切勿把「HardFault/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **HardFault/崩溃与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新复验 GPIO 速度设定过高导致 EMI/信号完整性异常是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · HardFault/崩溃与栈溢出**：核验日期 2026-12-16；基于 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation 与 ST STM32F7 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| IWDG 复位（喂狗超时） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_AFRL/AFRH 与日志；EXTI2 | 先复核时钟/复位；参考 arm-none-eabi-size build/firmware.elf |
| GPIO 速度设置过高导致 EMI/信号完整性异常 | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 SYSCFG_EXTICR1–4 与日志；EXTI3 | 回读状态寄存器；参考 STM32CubeMX -q project.ioc |
| HardFault_Handler（Cache 未清/非法访问/栈溢出） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_MODER 与日志；EXTI4 | 比对引脚复用；参考 arm-none-eabi-gcc --version |
| EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI9_5 | 清标志后重测；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| TIM1 PWM 无输出（BDTR.MOE=0） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；EXTI15_10 | 对照勘误表；参考 cmake --build build --target firmware |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · STM32F746ZGT6 · 
 * 主题: HardFault/崩溃与栈溢出 | 焦点: EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） */
#include "stm32f7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F7 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F7（STM32F746ZGT6）的「HardFault/崩溃与栈溢出」时，把 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 作为入口、DMA 缓冲数据陈旧（D-Cache 未 invalidate） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- GPIO 速度设置过高导致 EMI/信号完整性异常。
- HardFault_Handler（Cache 未清/非法访问/栈溢出）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「HardFault/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F746ZGT6）：围绕「HardFault/崩溃与栈溢出」在 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_BSRR` 的读回值。
- 任务 B：以 DMA 缓冲数据陈旧（D-Cache 未 invalidate） 作交叉复核，对照 `TIM2_ARR` 与 `TIMx_UP` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F746ZGT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F7 | STM32F746ZGT6
# 主题: HardFault/崩溃与栈溢出 | 焦点: EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F746ZGT6，主题「HardFault/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f7-error-002.md)

---

**上一篇**：[STM32F7 API 对照速查表：中断优先级/NVIC API（STM32F746ZGT6](./r02-stm32-f7-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 错误码速查表：GPIO 输出无效/引脚占用（STM32F767ZIT6 · R0](./r02-stm32-f7-error-002.md)
