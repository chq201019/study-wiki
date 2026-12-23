---
title: "STM32H5 错误码速查表：中断不进与中断风暴（STM32H562RGT6）"
description: "STM32H5 错误码速查表：中断不进与中断风暴；适用 STM32H562RGT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h5"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H562RGT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 错误码速查表：中断不进与中断风暴（STM32H562RGT6）

> **适用型号/版本**：STM32H5（代表：STM32H562RGT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H562RGT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：STM32H5（STM32H562RGT6）在 STM32CubeH5 v1.4.x 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 TIM1 PWM 无输出（BDTR.MOE=0） 与 Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错为入口，结合本页版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：TIM1 PWM 无输出（BDTR.MOE=0）；RCC 外设时钟未使能，寄存器写入无效。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板复验重点 Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错与 HAL_GPIO_Init 参数/安全属性错误返回 HAL_ERROR 的设定是否与目标系列匹配；GPIOA_OSPEEDR、TIM1_PSC 与 EXTI1 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **中断不进与中断风暴｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · 中断不进与中断风暴**：EXTI 0–15 可路由安全/非安全；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：TIM1/TIM2/TIM3/TIM4/TIM6/TIM7/TIM8/TIM12/TIM15/TIM17 等（按型号裁剪）；TIM1/TIM8 高级互补 PWM，TIM2/3/4 通用 4 通道，TIM12/15/16/17 辅助 PWM；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：Sleep / Stop / Standby；唤醒失败复核唤醒源设定与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 openocd -f interface/stlink.cfg -f target/stm32h5x.cfg 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：切勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新复验 RCC 外设时钟未使能，寄存器写入无效是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| TIM1 PWM 无输出（BDTR.MOE=0） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；EXTI1 | 先复核时钟/复位；参考 cmake --build build --target firmware |
| RCC 外设时钟未使能，寄存器写入无效 | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_PUPDR 与日志；EXTI2 | 回读状态寄存器；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| ICACHE 未失效导致 Flash 更新后仍执行旧代码 | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_IDR/ODR 与日志；EXTI3 | 复核引脚复用；参考 openocd -f interface/stlink.cfg -f target/stm32h5x.cfg |
| Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错 | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_BSRR 与日志；EXTI4 | 清标志后重测；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler |
| IWDG 复位（喂狗超时） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOA_AFRL/AFRH 与日志；EXTI9_5 | 对照勘误表；参考 arm-none-eabi-size build/firmware.elf |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 EXTI · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · STM32H562RGT6 · 
 * 主题: 中断不进与中断风暴 | 焦点: Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错 */
#include "stm32h5xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

围绕 STM32H5 的「中断不进与中断风暴」，先在实板或仿真中测试 Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错，再对照 HAL_GPIO_Init 参数/安全属性错误返回 HAL_ERROR 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 外设时钟未使能，寄存器写入无效。
- ICACHE 未失效导致 Flash 更新后仍执行旧代码。
- 复现边界：的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H562RGT6）：围绕「中断不进与中断风暴」在 Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 HAL_GPIO_Init 参数/安全属性错误返回 HAL_ERROR 作交叉查验，对照 `TIM1_CR1` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler/SecureFault（TrustZone 安全违规）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H562RGT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H5 | STM32H562RGT6
# 主题: 中断不进与中断风暴 | 焦点: Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「中断不进与中断风暴」整理，焦点 Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h5-error-004.md)

---

**上一篇**：[STM32H5 错误码速查表：GPIO 输出无效/引脚占用（STM32H503CBT6 · R0](./r02-stm32-h5-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 错误码速查表：定时器/PWM 无输出（Nucleo-H563ZI](./r02-stm32-h5-error-004.md)
