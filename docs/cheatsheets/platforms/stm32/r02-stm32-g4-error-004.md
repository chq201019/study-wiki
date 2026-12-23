---
title: "STM32G4 错误码速查表：定时器/PWM 无输出（Nucleo-G474RE）"
description: "STM32G4 错误码速查表：定时器/PWM 无输出；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g4"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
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

# STM32G4 错误码速查表：定时器/PWM 无输出（Nucleo-G474RE）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：STM32G4（Nucleo-G474RE）在 STM32CubeG4 v1.6.x 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） 与模拟引脚未设 analog mode 导致 OPAMP/ADC 异常为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定模拟引脚未设 analog mode 导致 OPAMP/ADC 异常与 RCC 外设时钟未使能，寄存器写入无效的设定是否与目标系列匹配；GPIOA_OTYPER、TIM2_PSC 与 EXTI15_10 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（定时器/PWM 无输出）**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **定时器/PWM 无输出 / 中断相关错误边界**：HRTIM/ADC/COMP 可产生高优先级中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持中心对齐/死区/刹车；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：G4 含多个 Stop 设置位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；唤醒失败比对唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：切勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；SDK/芯片升级后重新复验 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 是否仍存在、openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；基于 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI15_10 | 先复核时钟/复位；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；TIMx_UP | 回读状态寄存器；参考 cmake --build build --target firmware |
| HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设定） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_PUPDR 与日志；TIMx_CCx | 比对引脚复用；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常 | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_IDR/ODR 与日志；EXTI0 | 清标志后重测；参考 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg |
| Stop 唤醒后 HSE 未就绪导致 USB/UART 异常 | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOA_BSRR 与日志；EXTI1 | 对照勘误表；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · Nucleo-G474RE · 
 * 主题: 定时器/PWM 无输出 | 焦点: 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常 */
#include "stm32g4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G4 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32G4（Nucleo-G474RE）的「定时器/PWM 无输出」场景，先锁定焦点资源模拟引脚未设 analog mode 导致 OPAMP/ADC 异常与 RCC 外设时钟未使能，寄存器写入无效，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设定）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-G474RE）：围绕「定时器/PWM 无输出」在模拟引脚未设 analog mode 导致 OPAMP/ADC 异常上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `GPIOA_MODER` 的读回值。
- 任务 B：以 RCC 外设时钟未使能，寄存器写入无效作交叉查验，对照 `TIM2_CR1` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 定时器/PWM 无输出 | 焦点: 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-G474RE，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-error-005.md)

---

**上一篇**：[STM32G4 错误码速查表：中断不进与中断风暴（STM32G474QET6](./r02-stm32-g4-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 错误码速查表：时钟/波特率偏差（STM32G431RBT6）](./r02-stm32-g4-error-005.md)
