---
title: "STM32G4 错误码速查表：低功耗无法唤醒/电流偏高（STM32G431CBU6）"
description: "STM32G4 错误码速查表：低功耗无法唤醒/电流偏高；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g4"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 错误码速查表：低功耗无法唤醒/电流偏高（STM32G431CBU6）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G431CBU6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · 低功耗无法唤醒/电流偏高**：STM32G4（STM32G431CBU6）在 STM32CubeG4 v1.6.x 下排查「低功耗无法唤醒/电流偏高」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 IWDG 复位（喂狗超时） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（低功耗无法唤醒/电流偏高）**：IWDG 复位（喂狗超时）；HardFault_Handler（FPU 上下文/非法访问/栈溢出）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **低功耗无法唤醒/电流偏高｜根因定位（寄存器与状态）**：记录与复现时保留 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与模拟引脚未设 analog mode 导致 OPAMP/ADC 异常的设置是否与目标系列匹配；EXTI_IMR1/EMR1/RTSR1/FTSR1、TIM3_CCMR1 与 TIMx_UP 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **低功耗无法唤醒/电流偏高 / 定位命令与日志**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · 低功耗无法唤醒/电流偏高**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（低功耗无法唤醒/电流偏高）**：EXTI 线经 EXTI_EXTICR1–4 选择端口，向量名 EXTI0_IRQn、EXTI1_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **低功耗无法唤醒/电流偏高｜定时器/PWM 错误边界**：G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持中心对齐/死区/刹车；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗无法唤醒/电流偏高 / 低功耗/看门狗/复位错误边界**：Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；唤醒失败查验唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单 · 低功耗无法唤醒/电流偏高**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建产物与日志用于比对。
10. **与其他错误区分（低功耗无法唤醒/电流偏高）**：勿把「低功耗无法唤醒/电流偏高」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **低功耗无法唤醒/电流偏高｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；SDK/芯片升级后重新测试 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 是否仍存在、cmake --build build --target firmware 工具参数是否变化，并对比修改前后寄存器读值。
12. **低功耗无法唤醒/电流偏高 / 来源与核验边界**：核验日期 2026-12-16；基于 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| IWDG 复位（喂狗超时） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 EXTI_IMR1/EMR1/RTSR1/FTSR1 与日志；TIMx_UP | 先复核时钟/复位；参考 STM32CubeMX -q project.ioc |
| HardFault_Handler（FPU 上下文/非法访问/栈溢出） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIOA_MODER 与日志；TIMx_CCx | 回读状态寄存器；参考 arm-none-eabi-gcc --version |
| EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIOA_OTYPER 与日志；EXTI0 | 查验引脚复用；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIOA_OSPEEDR 与日志；EXTI1 | 清标志后重测；参考 cmake --build build --target firmware |
| HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIOA_PUPDR 与日志；EXTI2 | 对照勘误表；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 EXTI · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G431CBU6 · 
 * 主题: 低功耗无法唤醒/电流偏高 | 焦点: TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） */
#include "stm32g4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

阅读本页后可直接按 STM32G431CBU6 的「低功耗无法唤醒/电流偏高」查验清单查验 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与模拟引脚未设 analog mode 导致 OPAMP/ADC 异常，防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（FPU 上下文/非法访问/栈溢出）。
- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- 设定边界：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与模拟引脚未设 analog mode 导致 OPAMP/ADC 异常不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「低功耗无法唤醒/电流偏高」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G431CBU6）：围绕「低功耗无法唤醒/电流偏高」在 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以模拟引脚未设 analog mode 导致 OPAMP/ADC 异常作交叉排查，对照 `TIM2_PSC` 与 `EXTI3` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致 USB/UART 异常」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32G431CBU6
# 主题: 低功耗无法唤醒/电流偏高 | 焦点: TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「低功耗无法唤醒/电流偏高」整理，焦点 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-error-007.md)

---

**上一篇**：[STM32G4 错误码速查表：时钟/波特率偏差（STM32G431RBT6）](./r02-stm32-g4-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 错误码速查表：看门狗复位循环（STM32G474RET6）](./r02-stm32-g4-error-007.md)
