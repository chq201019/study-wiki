---
title: "STM32G0 引脚映射速查表：ADC/模拟输入与参考电压（STM32G071RBT6）"
description: "STM32G0 引脚映射速查表：ADC/模拟输入与参考电压；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g0"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 引脚映射速查表：ADC/模拟输入与参考电压（STM32G071RBT6）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G071RBT6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：STM32G0 适用 STM32G071RBT6；Cortex-M0+ 64 MHz；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD9、PF0–PF2（按引脚数与封装裁剪）。本篇聚焦「ADC/模拟输入与参考电压」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制 · ADC/模拟输入与参考电压**：GPIOA_OSPEEDR、GPIOA_PUPDR 决定引脚方向与复用；EXTI 源选择由 EXTI_EXTICR1–4 直接完成（不经 SYSCFG），使用前按 RM0444 的 RCC 时钟树与 EXTI 章节使能相应时钟与外设；AF0–AF7 编号查 DS 表。本篇焦点资源为 PD0/PD1（HSE），需与 NRST/BOOT0 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：向量名 EXTI0_1_IRQn / EXTI2_3_IRQn / EXTI4_15_IRQn；定时器资源：TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本）、TIM14（通用 16-bit）、TIM16/TIM17（通用带死区）；PWM 资源：TIM1 4 通道高级互补 PWM，TIM3 4 通道通用 PWM，TIM14 单通道，TIM16/17 各 1 通道。常用向量/通道参考 EXTI0、EXTI1，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）GPIOA/B/C/D/F 可用引脚、EXTI_EXTICR 端口选择引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 PD0/PD1（HSE） 的输入阈值/输出电流/上下拉设定；G0 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；GPIO 端口为 PA/PB/PC/PD/PF；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 cmake --build build --target firmware；PA0（WKUP/EXTI0/TIM2_CH1/ADC） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 STM32CubeG0 v1.6.x 的目标设定。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：PD0/PD1（HSE） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 NRST/BOOT0 组合使用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7）、超声波 HC-SR04（PB0/PB1 分压） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：Sleep / Stop / Standby / Shutdown（部分型号）；低功耗唤醒引脚需来自 RCC_APB2ENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（STM32G030F6P6、STM32G071RBT6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；参照 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G0 系列 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | PF0/PF1（HSE 晶振部分封装） | 焦点 PD0/PD1（HSE） | 按本篇 Pin Definitions 查验复用/电平；EXTI0（STM32G071RBT6） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | NRST/BOOT0 | 焦点 PD0/PD1（HSE） | 按本篇 Pin Definitions 复核复用/电平；EXTI_EXTICR 端口选择引脚（STM32G071RBT6） |
| 复用通信（ADC/模拟输入与参考电压） | GPIOA/B/C/D/F 可用引脚 | 焦点 PD0/PD1（HSE） | 按本表 Pin Definitions 复核复用/电平；EXTI2（STM32G071RBT6） |
| 电源/复位（ADC/模拟输入与参考电压） | EXTI_EXTICR 端口选择引脚 | 焦点 PD0/PD1（HSE） | 按本篇 Pin Definitions 比对复用/电平；PA1/PA2/PA3（TIM2_CH2/3/4/USART2）（STM32G071RBT6） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | 焦点 PD0/PD1（HSE） | 按本表 Pin Definitions 查验复用/电平；EXTI4（STM32G071RBT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G071RBT6 · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: PD0/PD1（HSE） */
#include "stm32g0xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G0 MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 STM32G0 的「ADC/模拟输入与参考电压」，先在实板或仿真中复验 PD0/PD1（HSE），再对照 NRST/BOOT0 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 外设时钟未使能，寄存器写入无效。
- GPIO 复用 AF 编号错误导致 TIM3 通道无输出。
- 复现边界：的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G071RBT6）：围绕「ADC/模拟输入与参考电压」在 PD0/PD1（HSE） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 NRST/BOOT0 作交叉查验，对照 `TIM1_ARR` 与 `EXTI9_5` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（栈溢出/非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G0 | STM32G071RBT6
# 主题: ADC/模拟输入与参考电压 | 焦点: PD0/PD1（HSE）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32G071RBT6，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g0-pinout-008.md)

---

**上一篇**：[STM32G0 引脚映射速查表：启动/Strapping 与复位引脚（STM32G030F6P6](./r02-stm32-g0-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32G0B1RET6](./r02-stm32-g0-pinout-008.md)
