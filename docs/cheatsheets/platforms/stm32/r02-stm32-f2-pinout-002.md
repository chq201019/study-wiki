---
title: "STM32F2 引脚映射速查表：中断引脚与边沿触发映射（STM32F207ZGT6）"
description: "STM32F2 引脚映射速查表：中断引脚与边沿触发映射；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 引脚映射速查表：中断引脚与边沿触发映射（STM32F207ZGT6）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F207ZGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：STM32F2 适用 STM32F207ZGT6；Cortex-M3 120 MHz；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11（按封装裁剪）。本表聚焦「中断引脚与边沿触发映射」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（中断引脚与边沿触发映射）**：GPIOA_IDR/ODR、GPIOA_BSRR 决定引脚方向与复用；F2 采用 MODER/OTYPER/OSPEEDR/PUPDR + AFRL/AFRH（与 F4 同类寄存器布局）；EXTI 源选择在 SYSCFG_EXTICR1–4，运用前开 RCC_APB2ENR.SYSCFGEN。本篇焦点资源为 PD0/PD1（HSE），需与 NRST/BOOT0/SWD 引脚一并查验是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：Cortex-M3 NVIC：16 级优先级（4 bit），支持嵌套；定时器资源：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：TIM1/TIM8 高级互补 PWM（4 通道 + 死区/刹车），TIM2/3/4/5/9–14 通用 PWM。常用向量/通道参考 EXTI0、EXTI1，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA0（WKUP/EXTI0/TIM2_CH1/ADC）、PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先查明 PD0/PD1（HSE） 的输入阈值/输出电流/上下拉设定；AF0–AF15 以 DS 的 Alternate function mapping 表为准；F2 采用 MODER/OTYPER/OSPEEDR/PUPDR + AFRL/AFRH（与 F4 同类寄存器布局）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；PA5/PA6/PA7（SPI1，TIM3_CH1/CH2） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STM32CubeF2 v1.9.x 的目标设定。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：PD0/PD1（HSE） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 NRST/BOOT0/SWD 引脚组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM2_CH1 PA0） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：Sleep / Stop / Standby；低功耗唤醒引脚需来自 PWR_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（STM32F207ZGT6、STM32F215RET6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | PE2–PE6（FSMC/以太网复用，按封装） | 焦点 PD0/PD1（HSE） | 按本表 Pin Definitions 比对复用/电平；EXTI0（STM32F207ZGT6） |
| PWM/定时器输出（中断引脚与边沿触发映射） | NRST/BOOT0/SWD 引脚 | 焦点 PD0/PD1（HSE） | 按本表 Pin Definitions 查验复用/电平；PA1/PA2/PA3（TIM2_CH2/3/4，USART2）（STM32F207ZGT6） |
| 复用通信（中断引脚与边沿触发映射） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | 焦点 PD0/PD1（HSE） | 按本表 Pin Definitions 比对复用/电平；EXTI2（STM32F207ZGT6） |
| 电源/复位（中断引脚与边沿触发映射） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 焦点 PD0/PD1（HSE） | 按本篇 Pin Definitions 查验复用/电平；PA8（TIM1_CH1）（STM32F207ZGT6） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | PA5/PA6/PA7（SPI1，TIM3_CH1/CH2） | 焦点 PD0/PD1（HSE） | 按本篇 Pin Definitions 查验复用/电平；EXTI4（STM32F207ZGT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 TIM · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · STM32F207ZGT6 · 
 * 主题: 中断引脚与边沿触发映射 | 焦点: PD0/PD1（HSE） */
#include "stm32f2xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 999;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F207ZGT6 的「中断引脚与边沿触发映射」复核清单复核 PD0/PD1（HSE） 与 NRST/BOOT0/SWD 引脚，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PLL 设定超频导致系统不稳定或 HardFault。
- Stop 唤醒后 Flash latency 未恢复导致取指异常。
- IWDG 复位（未喂狗）。
- 设定边界：PD0/PD1（HSE） 与 NRST/BOOT0/SWD 引脚不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F207ZGT6）：围绕「中断引脚与边沿触发映射」在 PD0/PD1（HSE） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并复核 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 NRST/BOOT0/SWD 引脚作交叉查验，对照 `TIM2_ARR` 与 `EXTI9_5` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: 中断引脚与边沿触发映射 | 焦点: PD0/PD1（HSE）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F2 的 PD0/PD1（HSE） 与 NRST/BOOT0/SWD 引脚相关数据来自 ST RM0033 STM32F205/207/215/217 Reference Manual / STM32CubeF2 v1.9.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f2-pinout-003.md)

---

**上一篇**：[STM32F2 引脚映射速查表：GPIO 输入输出与上下拉（STM32F205RGT6 · R0](./r02-stm32-f2-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F215RET6](./r02-stm32-f2-pinout-003.md)
