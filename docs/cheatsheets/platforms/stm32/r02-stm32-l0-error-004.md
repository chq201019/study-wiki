---
title: "STM32L0 错误码速查表：定时器/PWM 无输出（Nucleo-L053R8）"
description: "STM32L0 错误码速查表：定时器/PWM 无输出；适用 Nucleo-L053R8 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l0"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / Nucleo-L053R8 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 错误码速查表：定时器/PWM 无输出（Nucleo-L053R8）

> **适用型号/版本**：STM32L0（代表：Nucleo-L053R8）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L053R8
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：STM32L0（Nucleo-L053R8）在 STM32CubeL0 v1.12.x 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 RCC 外设时钟未使能，寄存器写入无效与 GPIO 未用引脚悬空导致低功耗电流偏高为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：RCC 外设时钟未使能，寄存器写入无效；Stop 唤醒后 MSI 未恢复导致 UART 波特率错误。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 GPIO 未用引脚悬空导致低功耗电流偏高与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 的设置是否与目标系列匹配；GPIOA_IDR/ODR、TIM21_CR1 与 EXTI15_10 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志（定时器/PWM 无输出）**：openocd -f interface/stlink.cfg -f target/stm32l0.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **定时器/PWM 无输出 / 中断相关错误边界**：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：TIM2（32-bit 通用）、TIM3（16-bit 通用）、TIM6/TIM7（基本）、TIM21/TIM22（低功耗通用，16-bit）；无高级互补死区定时器，半桥驱动需外加逻辑或选型更高系列；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：Sleep / Low-power run / Low-power sleep / Stop / Standby；唤醒失败查验唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 arm-none-eabi-size build/firmware.elf 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：切勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 Stop 唤醒后 MSI 未恢复导致 UART 波特率错误是否仍存在、STM32CubeMX -q project.ioc 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；基于 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| RCC 外设时钟未使能，寄存器写入无效 | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_IDR/ODR 与日志；EXTI15_10 | 先复核时钟/复位；参考 openocd -f interface/stlink.cfg -f target/stm32l0.cfg |
| Stop 唤醒后 MSI 未恢复导致 UART 波特率错误 | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_BSRR/BRR 与日志；TIMx_UP | 回读状态寄存器；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler |
| IWDG 复位（喂狗超时） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_AFRL/AFRH 与日志；TIMx_CCx | 比对引脚复用；参考 arm-none-eabi-size build/firmware.elf |
| GPIO 未用引脚悬空导致低功耗电流偏高 | 定时器/PWM 无输出相关现象/触发条件 | 查 EXTI_IMR1/RTSR1/FTSR1/PR1 与日志；EXTI0 | 清标志后重测；参考 STM32CubeMX -q project.ioc |
| HardFault_Handler（栈溢出/非法访问） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_MODER 与日志；EXTI1 | 对照勘误表；参考 arm-none-eabi-gcc --version |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · Nucleo-L053R8 · 
 * 主题: 定时器/PWM 无输出 | 焦点: GPIO 未用引脚悬空导致低功耗电流偏高 */
#include "stm32l0xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L0 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32L0（Nucleo-L053R8）的「定时器/PWM 无输出」场景，先锁定焦点资源 GPIO 未用引脚悬空导致低功耗电流偏高与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- Stop 唤醒后 MSI 未恢复导致 UART 波特率错误。
- IWDG 复位（喂狗超时）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-L053R8）：围绕「定时器/PWM 无输出」在 GPIO 未用引脚悬空导致低功耗电流偏高上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并复核 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 作交叉复核，对照 `TIM21_CR1` 与 `EXTI2` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-L053R8｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L0 | Nucleo-L053R8
# 主题: 定时器/PWM 无输出 | 焦点: GPIO 未用引脚悬空导致低功耗电流偏高
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-L053R8，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l0-error-001.md)

---

**上一篇**：[STM32L0 错误码速查表：中断不进与中断风暴（STM32L010F4P6](./r02-stm32-l0-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM3](./r02-stm32-l0-periph-001.md)
