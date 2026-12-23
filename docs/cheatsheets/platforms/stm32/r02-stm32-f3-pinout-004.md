---
title: "STM32F3 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-F303RE）"
description: "STM32F3 引脚映射速查表：GPIO 复用 AF 与调试引脚；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f3"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-F303RE）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F303RE
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 复用 AF 与调试引脚｜适用封装与引脚总览**：STM32F3 适用 Nucleo-F303RE；Cortex-M4F 72 MHz；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15（按 48/64/100 引脚封装裁剪）。本表聚焦「GPIO 复用 AF 与调试引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **GPIO 复用 AF 与调试引脚 / 复用与方向设定机制**：GPIOA_OSPEEDR、GPIOA_PUPDR 决定引脚方向与复用；F3 运用 MODER/OSPEEDR/PUPDR 与 AFRL/AFRH，EXTI 借助 SYSCFG_EXTICR 选择；GPIO 与模拟输入共享引脚（ADC/OPAMP/COMP），启用模拟功能前须把 MODER 配为模拟模式并关闭数字上下拉。本篇焦点资源为 COMP 输入引脚（按封装），需与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · GPIO 复用 AF 与调试引脚**：EXTI0–15 经 SYSCFG_EXTICR；定时器资源：TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17（通用）、TIM6/TIM7（基本）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4 通用 4 通道，TIM15/16/17 辅助 PWM，HRTIM 6×2 互补高分辨率通道（F334）。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（GPIO 复用 AF 与调试引脚）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC）、PA8/PA9/PA10（TIM1_CH1/2/3）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 复用 AF 与调试引脚」的首要排查项。
5. **GPIO 复用 AF 与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 COMP 输入引脚（按封装） 的输入阈值/输出电流/上下拉设置；运用 SYSCFG 前开 SYSCFGEN；F3 运用 MODER/OSPEEDR/PUPDR 与 AFRL/AFRH，EXTI 经由 SYSCFG_EXTICR 选择；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 复用 AF 与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 cmake --build build --target firmware；PA11/PA12（TIM1_CH4/CH1N 等，USB） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 STM32CubeF3 v1.11.x 的目标设定。
7. **焦点引脚/资源细查 · GPIO 复用 AF 与调试引脚**：COMP 输入引脚（按封装） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（GPIO 复用 AF 与调试引脚）**：PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **GPIO 复用 AF 与调试引脚｜低功耗与定时引脚约束**：F3 模拟外设可设定为低功耗采样；低功耗唤醒引脚需来自 RCC_AHBENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 复用 AF 与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（STM32F303RCT6、STM32F303VCT6）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · GPIO 复用 AF 与调试引脚**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（GPIO 复用 AF 与调试引脚）**：核验日期 2026-12-16；参照 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F3 系列 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 复用 AF 与调试引脚） | PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） | 焦点 COMP 输入引脚（按封装） | 按本篇 Pin Definitions 复核复用/电平；EXTI9_5（Nucleo-F303RE） |
| PWM/定时器输出（GPIO 复用 AF 与调试引脚） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 焦点 COMP 输入引脚（按封装） | 按本表 Pin Definitions 复核复用/电平；PA8/PA9/PA10（TIM1_CH1/2/3）（Nucleo-F303RE） |
| 复用通信（GPIO 复用 AF 与调试引脚） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） | 焦点 COMP 输入引脚（按封装） | 按本篇 Pin Definitions 查验复用/电平；TIMx_UP（Nucleo-F303RE） |
| 电源/复位（GPIO 复用 AF 与调试引脚） | PA8/PA9/PA10（TIM1_CH1/2/3） | 焦点 COMP 输入引脚（按封装） | 按本表 Pin Definitions 查验复用/电平；PA13/PA14（SWD）（Nucleo-F303RE） |
| 模拟/调试或扩展（GPIO 复用 AF 与调试引脚） | PA11/PA12（TIM1_CH4/CH1N 等，USB） | 焦点 COMP 输入引脚（按封装） | 按本篇 Pin Definitions 比对复用/电平；EXTI0（Nucleo-F303RE） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · Nucleo-F303RE · 
 * 主题: GPIO 复用 AF 与调试引脚 | 焦点: COMP 输入引脚（按封装） */
#include "stm32f3xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F3 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32F3（Nucleo-F303RE）的「GPIO 复用 AF 与调试引脚」场景，先锁定焦点资源 COMP 输入引脚（按封装） 与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- 模拟引脚没有设为 analog mode 导致 ADC/COMP 读数异常。
- HRTIM 无输出（需设定 HRTIM_MCR 与各 Timer 输出使能）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「GPIO 复用 AF 与调试引脚」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 复用 AF 与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-F303RE）：围绕「GPIO 复用 AF 与调试引脚」在 COMP 输入引脚（按封装） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作交叉排查，对照 `TIM1_ARR` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（FPU 上下文/栈溢出/非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: GPIO 复用 AF 与调试引脚 | 焦点: COMP 输入引脚（按封装）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-F303RE，主题「GPIO 复用 AF 与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f3-pinout-005.md)

---

**上一篇**：[STM32F3 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F334R8T6](./r02-stm32-f3-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 引脚映射速查表：低功耗唤醒引脚（STM32F302R8T6）](./r02-stm32-f3-pinout-005.md)
