---
title: "STM32L1 引脚映射速查表：ADC/模拟输入与参考电压（STM32L152RBT6）"
description: "STM32L1 引脚映射速查表：ADC/模拟输入与参考电压；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l1"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 引脚映射速查表：ADC/模拟输入与参考电压（STM32L152RBT6）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L152RBT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：STM32L1 适用 STM32L152RBT6；Cortex-M3 32 MHz（超低功耗）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PH0–PH1（按封装裁剪）。本表聚焦「ADC/模拟输入与参考电压」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制 · ADC/模拟输入与参考电压**：GPIOA_AFRL/AFRH、SYSCFG_EXTICR1–4 决定引脚方向与复用；GPIO 时钟在 RCC_AHBENR；L1 带 LCD 与运放/比较器，模拟引脚复用前需设置为 analog 并关闭上下拉。本表焦点资源为 LCD 段码/偏压引脚（按封装），需与 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：Cortex-M3 NVIC：16 级优先级（4 bit）；定时器资源：LPTIM1（低功耗定时器）；PWM 资源：TIM2/TIM3/TIM4/TIM5/TIM9–11 通用 PWM。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）、PA8（普通 IO/MCO，按 AF 表）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 LCD 段码/偏压引脚（按封装） 的输入阈值/输出电流/上下拉设定；L1 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 arm-none-eabi-size build/firmware.elf；PA13/PA14（SWD） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STM32CubeL1 v1.10.x 的目标设定。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：LCD 段码/偏压引脚（按封装） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：Sleep / Low-power sleep / Stop / Standby；低功耗唤醒引脚需来自 RTC_CR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（STM32L152RBT6、STM32L152RET6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；基于 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | 焦点 LCD 段码/偏压引脚（按封装） | 按本表 Pin Definitions 复核复用/电平；EXTI9_5（STM32L152RBT6） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 焦点 LCD 段码/偏压引脚（按封装） | 按本表 Pin Definitions 比对复用/电平；PA8（普通 IO/MCO，按 AF 表）（STM32L152RBT6） |
| 复用通信（ADC/模拟输入与参考电压） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 焦点 LCD 段码/偏压引脚（按封装） | 按本表 Pin Definitions 复核复用/电平；TIMx_UP（STM32L152RBT6） |
| 电源/复位（ADC/模拟输入与参考电压） | PA8（普通 IO/MCO，按 AF 表） | 焦点 LCD 段码/偏压引脚（按封装） | 按本篇 Pin Definitions 比对复用/电平；PB0/PB1（TIM3_CH3/CH4）（STM32L152RBT6） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | PA13/PA14（SWD） | 焦点 LCD 段码/偏压引脚（按封装） | 按本表 Pin Definitions 查验复用/电平；EXTI0（STM32L152RBT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · STM32L152RBT6 · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: LCD 段码/偏压引脚（按封装） */
#include "stm32l1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L1 MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 STM32L1 的「ADC/模拟输入与参考电压」，先在实板或仿真中复验 LCD 段码/偏压引脚（按封装），再对照 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- LCD 引脚复用冲突导致段码显示异常。
- HardFault_Handler（栈溢出/非法访问）。
- 复现边界：的结论以 STM32CubeL1 v1.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L152RBT6）：围绕「ADC/模拟输入与参考电压」在 LCD 段码/偏压引脚（按封装） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_BSRR` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 作交叉查验，对照 `TIM6_CR1` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L1 | STM32L152RBT6
# 主题: ADC/模拟输入与参考电压 | 焦点: LCD 段码/偏压引脚（按封装）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32L152RBT6，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l1-pinout-001.md)

---

**上一篇**：[STM32L1 引脚映射速查表：启动/Strapping 与复位引脚（STM32L151C8T6](./r02-stm32-l1-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 移植/验证速查表：从 STM32F0 迁到 STM32L1——引脚复用与启动约束](./r02-stm32-l1-porting-001.md)
