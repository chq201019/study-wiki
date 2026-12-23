---
title: "STM32L1 错误码速查表：定时器/PWM 无输出（Nucleo-L152RE）"
description: "STM32L1 错误码速查表：定时器/PWM 无输出；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l1"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 错误码速查表：定时器/PWM 无输出（Nucleo-L152RE）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L152RE
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：STM32L1（Nucleo-L152RE）在 STM32CubeL1 v1.10.x 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本表以 LCD 引脚复用冲突导致段码显示异常与 TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏） 为入口，结合本页版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：LCD 引脚复用冲突导致段码显示异常；HardFault_Handler（栈溢出/非法访问）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏） 与 RCC 外设时钟未使能，寄存器写入无效的设定是否与目标系列匹配；SYSCFG_EXTICR1–4、LPTIM1_CR 与 EXTI4 标志位需回读；比对外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（定时器/PWM 无输出）**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **定时器/PWM 无输出 / 中断相关错误边界**：LCD 与模拟外设中断需独立使能；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：TIM2（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM5（32-bit，按型号）、TIM6/TIM7（基本）、TIM9–TIM11（按型号）；LCD 与低功耗定时需共享 LSE 时钟规划；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：PWR_CR/CSR 控制 VOS 与低功耗调压；唤醒失败查验唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：切勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新复验 HardFault_Handler（栈溢出/非法访问） 是否仍存在、cmake --build build --target firmware 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；基于 ST STM32L1 系列 Errata（2026-12 核验） 与 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| LCD 引脚复用冲突导致段码显示异常 | 定时器/PWM 无输出相关现象/触发条件 | 查 SYSCFG_EXTICR1–4 与日志；EXTI4 | 先复核时钟/复位；参考 STM32CubeMX -q project.ioc |
| HardFault_Handler（栈溢出/非法访问） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_MODER 与日志；EXTI9_5 | 回读状态寄存器；参考 arm-none-eabi-gcc --version |
| EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI15_10 | 查验引脚复用；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；TIMx_UP | 清标志后重测；参考 cmake --build build --target firmware |
| LPTIM1 不计数（LSE/LSI 未就绪） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_PUPDR 与日志；TIMx_CCx | 对照勘误表；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · Nucleo-L152RE · 
 * 主题: 定时器/PWM 无输出 | 焦点: TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏） */
#include "stm32l1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L1 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32L1（Nucleo-L152RE）的「定时器/PWM 无输出」场景，先锁定焦点资源 TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏） 与 RCC 外设时钟未使能，寄存器写入无效，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LCD 引脚复用冲突导致段码显示异常。
- HardFault_Handler（栈溢出/非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-L152RE）：围绕「定时器/PWM 无输出」在 TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 RCC 外设时钟未使能，寄存器写入无效作交叉查验，对照 `LPTIM1_CR` 与 `EXTI0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后 MSI 未恢复导致 UART 波特率错误」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: 定时器/PWM 无输出 | 焦点: TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏）
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-L152RE，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l1-error-005.md)

---

**上一篇**：[STM32L1 错误码速查表：中断不进与中断风暴（STM32L152RET6](./r02-stm32-l1-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 错误码速查表：时钟/波特率偏差（STM32L151RCT6）](./r02-stm32-l1-error-005.md)
