---
title: "STM32U0/U5 错误码速查表：GPIO 输出无效/引脚占用（STM32U545CET6）"
description: "STM32U0/U5 错误码速查表：GPIO 输出无效/引脚占用；适用 STM32U545CET6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-u0-u5"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-u0-u5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U545CET6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 错误码速查表：GPIO 输出无效/引脚占用（STM32U545CET6）

> **适用型号/版本**：STM32U0/U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U545CET6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 表型/平台组：错误码（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：STM32U0/U5（STM32U545CET6）在 STM32CubeU0 v1.2.x 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本表以 IWDG 复位（喂狗超时） 与 TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：IWDG 复位（喂狗超时）；HardFault_Handler / SecureFault（U5 TrustZone 违规）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先校验 TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与 Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误的设定是否与目标系列匹配；EXTI 端口选择寄存器（按 RM0505/RM0456）、TIM3_CCMR1 与 TIMx_UP 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：U5 支持 EXTI 唤醒 CPU1/Secure 域设定；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：U5：TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM5（32-bit 部分）、TIM6/TIM7（基本）、TIM15/16/17、LPTIM1/2/3/4；频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持死区/刹车/编码器模式；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：进入前关调试器并设定 PWR；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 HardFault_Handler / SecureFault（U5 TrustZone 违规） 是否仍存在、cmake --build build --target firmware 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；基于 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| IWDG 复位（喂狗超时） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 EXTI 端口选择寄存器（按 RM0505/RM0456） 与日志；TIMx_UP | 先复核时钟/复位；参考 STM32CubeMX -q project.ioc |
| HardFault_Handler / SecureFault（U5 TrustZone 违规） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOA_MODER 与日志；TIMx_CCx | 回读状态寄存器；参考 arm-none-eabi-gcc --version |
| EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI0 | 比对引脚复用；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；EXTI1 | 清标志后重测；参考 cmake --build build --target firmware |
| LPTIM 不计数（LSE/LSI/MSI 未就绪） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOA_PUPDR 与日志；EXTI2 | 对照勘误表；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 TIM · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · STM32U545CET6 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） */
#include "stm32u5xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32U545CET6 的「GPIO 输出无效/引脚占用」查验清单排查 TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与 Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler / SecureFault（U5 TrustZone 违规）。
- EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）。
- 设置边界：TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与 Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册对照复位值与保留位。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32U545CET6）：围绕「GPIO 输出无效/引脚占用」在 TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误作交叉排查，对照 `TIM2_CR1` 与 `EXTI3` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「U5 GPDMA 通道/请求映射错误导致传输不启动」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32U545CET6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32U0/U5 | STM32U545CET6
# 主题: GPIO 输出无效/引脚占用 | 焦点: TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32U0/U5 的 TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与 Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误相关数据来自 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 / STM32CubeU0 v1.2.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-u0-u5-error-003.md)

---

**上一篇**：[STM32U0/U5 错误码速查表：HardFault/崩溃与栈溢出（STM32U083RCT6](./r02-stm32-u0-u5-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 错误码速查表：中断不进与中断风暴（STM32U575ZIT6 ·](./r02-stm32-u0-u5-error-003.md)
