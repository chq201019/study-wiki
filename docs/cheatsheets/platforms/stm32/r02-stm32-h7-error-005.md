---
title: "STM32H7 错误码速查表：时钟/波特率偏差（STM32H745ZIT6（双核））"
description: "STM32H7 错误码速查表：时钟/波特率偏差；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h7"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 错误码速查表：时钟/波特率偏差（STM32H745ZIT6（双核））

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（时钟/波特率偏差）**：STM32H7（STM32H745ZIT6（双核））在 STM32CubeH7 v1.11.x 下排查「时钟/波特率偏差」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁） 与 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误高发） 为入口，结合本篇版本手册定位。
2. **时钟/波特率偏差｜典型错误与触发条件**：双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）；Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **时钟/波特率偏差 / 根因定位（寄存器与状态）**：评审与测试时重点看 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 的设置是否与目标系列匹配；GPIOA_BSRR、TIM1_PSC 与 EXTI15_10 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 时钟/波特率偏差**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；arm-none-eabi-size build/firmware.elf；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（时钟/波特率偏差）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **时钟/波特率偏差｜中断相关错误边界**：EXTI0–15 经 SYSCFG_EXTICR 路由；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **时钟/波特率偏差 / 定时器/PWM 错误边界**：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；频率按所选内核时钟 / ((PSC+1)(ARR+1))；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · 时钟/波特率偏差**：Standby 退出等同复位；唤醒失败查验唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（时钟/波特率偏差）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 STM32CubeMX -q project.ioc 的构建产物与日志用于比对。
10. **时钟/波特率偏差｜与其他错误区分**：切勿把「时钟/波特率偏差」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **时钟/波特率偏差 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；SDK/芯片升级后重新复验 Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常是否仍存在、arm-none-eabi-gcc --version 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 时钟/波特率偏差**：核验日期 2026-12-16；基于 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| 双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_BSRR 与日志；EXTI15_10 | 先复核时钟/复位；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler |
| Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常 | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_AFRL/AFRH 与日志；TIMx_UP | 回读状态寄存器；参考 arm-none-eabi-size build/firmware.elf |
| IWDG 复位（喂狗超时） | 时钟/波特率偏差相关现象/触发条件 | 查 SYSCFG_EXTICR1–4 与日志；TIMx_CCx | 比对引脚复用；参考 STM32CubeMX -q project.ioc |
| HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误典型） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_MODER 与日志；EXTI0 | 清标志后重测；参考 arm-none-eabi-gcc --version |
| EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | 时钟/波特率偏差相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI1 | 对照勘误表；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 TIM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H745ZIT6（双核） · 
 * 主题: 时钟/波特率偏差 | 焦点: HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） */
#include "stm32h7xx_hal.h"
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

处理 STM32H7（STM32H745ZIT6（双核））的「时钟/波特率偏差」时，把 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误典型） 作为入口、TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）。
- Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常。
- IWDG 复位（喂狗超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误典型） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「时钟/波特率偏差」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H745ZIT6（双核））：围绕「时钟/波特率偏差」在 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误高发） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 作交叉排查，对照 `TIM5_CCMR1` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 时钟/波特率偏差 | 焦点: HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：核验口径：STM32H7 的 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 相关数据来自 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32CubeH7 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-error-006.md)

---

**上一篇**：[STM32H7 错误码速查表：定时器/PWM 无输出（Nucleo-H743ZI2 ·](./r02-stm32-h7-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 错误码速查表：低功耗无法唤醒/电流偏高（STM32H743ZIT6 ·](./r02-stm32-h7-error-006.md)
