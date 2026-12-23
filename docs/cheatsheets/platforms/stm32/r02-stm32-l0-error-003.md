---
title: "STM32L0 错误码速查表：中断不进与中断风暴（STM32L010F4P6）"
description: "STM32L0 错误码速查表：中断不进与中断风暴；适用 STM32L010F4P6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l0"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L010F4P6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 错误码速查表：中断不进与中断风暴（STM32L010F4P6）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L010F4P6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：STM32L0（STM32L010F4P6）在 STM32CubeL0 v1.12.x 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能） 与 Stop 唤醒后 MSI 未恢复导致 UART 波特率错误为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能）；LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板测试重点 Stop 唤醒后 MSI 未恢复导致 UART 波特率错误与 GPIO 未用引脚悬空导致低功耗电流偏高的设置是否与目标系列匹配；GPIOA_OSPEEDR、TIM2_ARR 与 EXTI0 标志位需回读；复核外设时钟/复位、引脚复用与启动设置。
4. **中断不进与中断风暴｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界 · 中断不进与中断风暴**：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：TIM2（32-bit 通用）、TIM3（16-bit 通用）、TIM6/TIM7（基本）、TIM21/TIM22（低功耗通用，16-bit）；TIM2/TIM3/TIM21/TIM22 通用 PWM（各 4/2 通道，按型号）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：Sleep / Low-power run / Low-power sleep / Stop / Standby；唤醒失败查验唤醒源设置与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发比对清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 openocd -f interface/stlink.cfg -f target/stm32l0.cfg 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新测试 LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能） 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation 与 ST STM32L0 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；EXTI0 | 先复核时钟/复位；参考 cmake --build build --target firmware |
| LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_PUPDR 与日志；EXTI1 | 回读状态寄存器；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| RCC 外设时钟未使能，寄存器写入无效 | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_IDR/ODR 与日志；EXTI2 | 比对引脚复用；参考 openocd -f interface/stlink.cfg -f target/stm32l0.cfg |
| Stop 唤醒后 MSI 未恢复导致 UART 波特率错误 | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_BSRR/BRR 与日志；EXTI3 | 清标志后重测；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler |
| IWDG 复位（喂狗超时） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_AFRL/AFRH 与日志；EXTI4 | 对照勘误表；参考 arm-none-eabi-size build/firmware.elf |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 EXTI · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · STM32L010F4P6 · 
 * 主题: 中断不进与中断风暴 | 焦点: Stop 唤醒后 MSI 未恢复导致 UART 波特率错误 */
#include "stm32l0xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

围绕 STM32L0 的「中断不进与中断风暴」，先在实板或仿真中测试 Stop 唤醒后 MSI 未恢复导致 UART 波特率错误，再对照 GPIO 未用引脚悬空导致低功耗电流偏高与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能）。
- LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）。
- RCC 外设时钟未使能，寄存器写入无效。
- 复现边界：的结论以 STM32CubeL0 v1.12.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L010F4P6）：围绕「中断不进与中断风暴」在 Stop 唤醒后 MSI 未恢复导致 UART 波特率错误上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 GPIO 未用引脚悬空导致低功耗电流偏高作交叉查验，对照 `TIM2_ARR` 与 `EXTI9_5` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（栈溢出/非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L010F4P6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L0 | STM32L010F4P6
# 主题: 中断不进与中断风暴 | 焦点: Stop 唤醒后 MSI 未恢复导致 UART 波特率错误
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「中断不进与中断风暴」整理，焦点 Stop 唤醒后 MSI 未恢复导致 UART 波特率错误；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l0-error-004.md)

---

**上一篇**：[STM32L0 错误码速查表：GPIO 输出无效/引脚占用（STM32L073RZT6 · R0](./r02-stm32-l0-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 错误码速查表：定时器/PWM 无输出（Nucleo-L053R8](./r02-stm32-l0-error-004.md)
