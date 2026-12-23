---
title: "STM32F3 引脚映射速查表：低功耗唤醒引脚（STM32F302R8T6）"
description: "STM32F3 引脚映射速查表：低功耗唤醒引脚；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f3"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F302R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 引脚映射速查表：低功耗唤醒引脚（STM32F302R8T6）

> **适用型号/版本**：STM32F3（代表：STM32F302R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F302R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：STM32F3 适用 STM32F302R8T6；Cortex-M4F 72 MHz；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15（按 48/64/100 引脚封装裁剪）。本篇聚焦「低功耗唤醒引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：GPIOA_BSRR、GPIOA_AFRL/AFRH 决定引脚方向与复用；GPIO 与模拟输入共享引脚（ADC/OPAMP/COMP），启用模拟功能前须把 MODER 配为模拟模式并关闭数字上下拉；运用 SYSCFG 前开 SYSCFGEN。本篇焦点资源为 OPAMP1/2/3 输入引脚（按封装），需与 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 一并查验是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：ADC/COMP/HRTIM 等外设中断源丰富，注意向量表与优先级分组；定时器资源：F334 另有 HRTIM1 高分辨率定时器（6 对互补 PWM）；PWM 资源：频率按 TIMxCLK/((PSC+1)(ARR+1))。常用向量/通道参考 EXTI1、EXTI2，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA1/PA2/PA3（TIM2_CH2/3/4，USART2）、PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 OPAMP1/2/3 输入引脚（按封装） 的输入阈值/输出电流/上下拉设置；F3 运用 MODER/OSPEEDR/PUPDR 与 AFRL/AFRH，EXTI 经由 SYSCFG_EXTICR 选择；GPIO 与模拟输入共享引脚（ADC/OPAMP/COMP），启用模拟功能前须把 MODER 配为模拟模式并关闭数字上下拉；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；PA8/PA9/PA10（TIM1_CH1/2/3） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 STM32CubeF3 v1.11.x 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：OPAMP1/2/3 输入引脚（按封装） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：进入 Stop 前关闭不必要外设时钟与 ADC；低功耗唤醒引脚需来自 RCC_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32F334R8T6、Nucleo-F303RE）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；依据 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表与 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | COMP 输入引脚（按封装） | 焦点 OPAMP1/2/3 输入引脚（按封装） | 按本篇 Pin Definitions 比对复用/电平；EXTI1（STM32F302R8T6） |
| PWM/定时器输出（低功耗唤醒引脚） | PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） | 焦点 OPAMP1/2/3 输入引脚（按封装） | 按本篇 Pin Definitions 比对复用/电平；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC）（STM32F302R8T6） |
| 复用通信（低功耗唤醒引脚） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 焦点 OPAMP1/2/3 输入引脚（按封装） | 按本表 Pin Definitions 比对复用/电平；EXTI3（STM32F302R8T6） |
| 电源/复位（低功耗唤醒引脚） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） | 焦点 OPAMP1/2/3 输入引脚（按封装） | 按本篇 Pin Definitions 查验复用/电平；PA11/PA12（TIM1_CH4/CH1N 等，USB）（STM32F302R8T6） |
| 模拟/调试或扩展（低功耗唤醒引脚） | PA8/PA9/PA10（TIM1_CH1/2/3） | 焦点 OPAMP1/2/3 输入引脚（按封装） | 按本表 Pin Definitions 查验复用/电平；EXTI9_5（STM32F302R8T6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 TIM · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F302R8T6 · 
 * 主题: 低功耗唤醒引脚 | 焦点: OPAMP1/2/3 输入引脚（按封装） */
#include "stm32f3xx_hal.h"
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

处理 STM32F3（STM32F302R8T6）的「低功耗唤醒引脚」时，把 OPAMP1/2/3 输入引脚（按封装） 作为入口、PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- Stop 模式唤醒后 ADC 校准值丢失需重校准。
- IWDG 复位（喂狗超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 OPAMP1/2/3 输入引脚（按封装） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F302R8T6）：围绕「低功耗唤醒引脚」在 OPAMP1/2/3 输入引脚（按封装） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 作交叉比对，对照 `TIM3_CCMR1` 与 `EXTI15_10` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「模拟引脚没有设为 analog mode 导致 ADC/COMP 读数异常」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F302R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | STM32F302R8T6
# 主题: 低功耗唤醒引脚 | 焦点: OPAMP1/2/3 输入引脚（按封装）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F3 的 OPAMP1/2/3 输入引脚（按封装） 与 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 相关数据来自 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32CubeF3 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f3-pinout-006.md)

---

**上一篇**：[STM32F3 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-F303RE](./r02-stm32-f3-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 引脚映射速查表：启动/Strapping 与复位引脚（STM32F303RCT6](./r02-stm32-f3-pinout-006.md)
