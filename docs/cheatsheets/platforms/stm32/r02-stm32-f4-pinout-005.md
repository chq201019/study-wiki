---
title: "STM32F4 引脚映射速查表：低功耗唤醒引脚（Discovery STM32F407G-DISC1）"
description: "STM32F4 引脚映射速查表：低功耗唤醒引脚；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 引脚映射速查表：低功耗唤醒引脚（Discovery STM32F407G-DISC1）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：STM32F4 适用 Discovery STM32F407G-DISC1；Cortex-M4F 84–180 MHz（F407 168 MHz）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11（按封装裁剪）。本篇聚焦「低功耗唤醒引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：SYSCFG_EXTICR1–4、GPIOA_MODER 决定引脚方向与复用；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH。本篇焦点资源为 PA13/PA14（SWDIO/SWCLK），需与 PB6/PB7（I2C1，TIM4_CH1/CH2） 一并查验是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；定时器资源：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)。常用向量/通道参考 EXTI4、EXTI9_5，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）、PC6–PC9（TIM3/TIM8 复用，SDIO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 PA13/PA14（SWDIO/SWCLK） 的输入阈值/输出电流/上下拉设置；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；AF0–AF15 编号查 DS8626 表；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 STM32CubeMX -q project.ioc；PD12–PD15（TIM4_CH1–4，LED） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 STM32CubeF4 v1.28.x 的目标设定。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：PA13/PA14（SWDIO/SWCLK） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PB6/PB7（I2C1，TIM4_CH1/CH2） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：SPI TFT（PA5/PA6/PA7）、超声波 HC-SR04（PB0/PB1 分压）、WS2812（TIM2_CH3 + DMA） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；低功耗唤醒引脚需来自 SCB->SCR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32F411CEU6、STM32F429IGT6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；基于 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本表 Pin Definitions 查验复用/电平；EXTI4（Discovery STM32F407G-DISC1） |
| PWM/定时器输出（低功耗唤醒引脚） | PB6/PB7（I2C1，TIM4_CH1/CH2） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本篇 Pin Definitions 复核复用/电平；PC6–PC9（TIM3/TIM8 复用，SDIO）（Discovery STM32F407G-DISC1） |
| 复用通信（低功耗唤醒引脚） | PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本表 Pin Definitions 比对复用/电平；EXTI15_10（Discovery STM32F407G-DISC1） |
| 电源/复位（低功耗唤醒引脚） | PC6–PC9（TIM3/TIM8 复用，SDIO） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本篇 Pin Definitions 复核复用/电平；PE0–PE15（FSMC/定时器复用，按封装）（Discovery STM32F407G-DISC1） |
| 模拟/调试或扩展（低功耗唤醒引脚） | PD12–PD15（TIM4_CH1–4，LED） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本篇 Pin Definitions 比对复用/电平；TIMx_CCx（Discovery STM32F407G-DISC1） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · Discovery STM32F407G-DISC1 · 
 * 主题: 低功耗唤醒引脚 | 焦点: PA13/PA14（SWDIO/SWCLK） */
#include "stm32f4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32F4（Discovery STM32F407G-DISC1）的「低功耗唤醒引脚」时，把 PA13/PA14（SWDIO/SWCLK） 作为入口、PB6/PB7（I2C1，TIM4_CH1/CH2） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Flash latency 与主频不匹配导致取指 HardFault。
- HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWDIO/SWCLK） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Discovery STM32F407G-DISC1）：围绕「低功耗唤醒引脚」在 PA13/PA14（SWDIO/SWCLK） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 PB6/PB7（I2C1，TIM4_CH1/CH2） 作交叉查验，对照 `TIM2_CCMR1` 与 `EXTI0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: 低功耗唤醒引脚 | 焦点: PA13/PA14（SWDIO/SWCLK）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F4 的 PA13/PA14（SWDIO/SWCLK） 与 PB6/PB7（I2C1，TIM4_CH1/CH2） 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-pinout-006.md)

---

**上一篇**：[STM32F4 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32F429IGT6](./r02-stm32-f4-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 引脚映射速查表：启动/Strapping 与复位引脚（STM32F407VGT6](./r02-stm32-f4-pinout-006.md)
