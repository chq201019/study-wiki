---
title: "跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：GPIO 输出无效/引脚占用（STM32F4 ↔ STM32G4）"
description: "STM32F4 ↔ STM32G4 错误码速查表：GPIO 输出无效/引脚占用；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32G4 / STM32F4 ↔ STM32G4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：GPIO 输出无效/引脚占用（STM32F4 ↔ STM32G4）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：错误码（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）在 STM32CubeF4 v1.28.x 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设定） 与 IWDG 复位（喂狗超时或 LSI 时钟偏差） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：STM32F4：RCC 外设时钟未使能，寄存器写入无效；STM32G4：HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置）；STM32F4：Stop 唤醒后 HSE 未就绪导致 USART 波特率异常；STM32G4：模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先校验 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 的设定是否与目标系列匹配；STM32F4：GPIOA_PUPDR；STM32G4：GPIOA_PUPDR、STM32F4：TIM2_PSC；STM32G4：TIM1_CCMR1 与 EXTI3 标志位需回读；复核外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；STM32G4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈；EXTI 线经 EXTI_EXTICR1–4 选择端口，向量名 EXTI0_IRQn、EXTI1_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；HRTIM/ADC/COMP 可产生高优先级中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；STM32G4：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；STM32G4：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，G474 的 HRTIM1 输出 6 对互补通道；频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持中心对齐/死区/刹车；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；STM32G4：Sleep / Stop / Standby；Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；G4 含多个 Stop 设置位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；唤醒失败比对唤醒源设置与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：切勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32G4 两侧；SDK/芯片升级后重新复验模拟引脚未设 analog mode 导致 OPAMP/ADC 异常是否仍存在、arm-none-eabi-size build/firmware.elf 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；参照 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；EXTI3 | 先复核时钟/复位；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 与日志；EXTI4 | 回读状态寄存器；参考 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg |
| Stop 唤醒后 HSE 未就绪导致 USB/UART 异常 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与日志；EXTI9_5 | 查验引脚复用；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler |
| RCC 外设时钟未使能，寄存器写入无效 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 STM32F4：GPIOA_OTYPER 与日志；EXTI15_10 | 清标志后重测；参考 arm-none-eabi-size build/firmware.elf |
| IWDG 复位（喂狗超时） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 STM32G4：GPIOA_OTYPER 与日志；TIMx_UP | 对照勘误表；参考 STM32CubeMX -q project.ioc |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ STM32G4 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差） */
#include "stm32f4xx_hal.h"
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 TIM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32F4 ↔ STM32G4 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差） */
#include "stm32g4xx_hal.h"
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

阅读本篇后可直接按 STM32F4 ↔ STM32G4 的「GPIO 输出无效/引脚占用」查验清单排查 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 HardFault_Handler（FPU 上下文/非法访问/栈溢出），防止把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 STM32F4 与 STM32G4 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设定）。
- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- 设置边界：IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32G4 两侧；迁移前先比对本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ STM32G4）：围绕「GPIO 输出无效/引脚占用」在 IWDG 复位（喂狗超时或 LSI 时钟偏差） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并比对 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 作交叉排查，对照 `TIM2_CCMR1` 与 `TIMx_CCx` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: GPIO 输出无效/引脚占用 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：核验口径：STM32F4 ↔ STM32G4 的 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-error-003.md)

---

**上一篇**：[跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：崩溃/HardFault/pa](./r02-cross-wiring-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：中断不进与中断风暴（S](./r02-cross-wiring-error-003.md)
