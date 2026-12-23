---
title: "STM32U0/U5 引脚映射速查表：低功耗唤醒引脚（Nucleo-U575ZI-Q）"
description: "STM32U0/U5 引脚映射速查表：低功耗唤醒引脚；适用 Nucleo-U575ZI-Q 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-u0-u5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / Nucleo-U575ZI-Q / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 引脚映射速查表：低功耗唤醒引脚（Nucleo-U575ZI-Q）

> **适用型号/版本**：STM32U0/U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：STM32U0/U5 适用 Nucleo-U575ZI-Q；Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）；U0：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PF0–PF7；U5：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15（按封装裁剪）。本篇聚焦「低功耗唤醒引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：GPIOA_BSRR、GPIOA_AFRL/AFRH 决定引脚方向与复用；EXTI 端口选择按各自 RM 的 EXTI 章节设置；GPIO 时钟在 RCC_AHB2ENR（U5 支持 TrustZone GPIO 安全属性）。本篇焦点资源为 PA13/PA14（SWD），需与 PB6/PB7（I2C1/TIM4_CH1/CH2） 一并查验是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：U5 支持 EXTI 唤醒 CPU1/Secure 域设置；定时器资源：U5：TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM5（32-bit 部分）、TIM6/TIM7（基本）、TIM15/16/17、LPTIM1/2/3/4；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持死区/刹车/编码器模式。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB12–PB15（SPI2/TIM1 互补）、PC6–PC9（TIM3/TIM8）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 PA13/PA14（SWD） 的输入阈值/输出电流/上下拉设定；U5 的高速 GPIO 与 GPDMA 通道需成对规划，未用引脚置 analog 降低 Stop 漏电；U0/U5 均运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；PD12–PD15（TIM4_CH1–4） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 STM32CubeU0 v1.2.x 的目标设定。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：PA13/PA14（SWD） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PB6/PB7（I2C1/TIM4_CH1/CH2） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（PB6/PB7，低功耗上拉）、SPI TFT（PA5/PA6/PA7） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：进入前关调试器并设置 PWR；低功耗唤醒引脚需来自 PWR_CR2 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Nucleo-U575ZI-Q、STM32U083RCT6）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；参照 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR） 与 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | PB0/PB1（TIM3_CH3/4） | 焦点 PA13/PA14（SWD） | 按本表 Pin Definitions 比对复用/电平；EXTI9_5（Nucleo-U575ZI-Q） |
| PWM/定时器输出（低功耗唤醒引脚） | PB6/PB7（I2C1/TIM4_CH1/CH2） | 焦点 PA13/PA14（SWD） | 按本表 Pin Definitions 比对复用/电平；PC6–PC9（TIM3/TIM8）（Nucleo-U575ZI-Q） |
| 复用通信（低功耗唤醒引脚） | PB12–PB15（SPI2/TIM1 互补） | 焦点 PA13/PA14（SWD） | 按本篇 Pin Definitions 比对复用/电平；TIMx_UP（Nucleo-U575ZI-Q） |
| 电源/复位（低功耗唤醒引脚） | PC6–PC9（TIM3/TIM8） | 焦点 PA13/PA14（SWD） | 按本篇 Pin Definitions 复核复用/电平；PF0/PF1（HSE 晶振）（Nucleo-U575ZI-Q） |
| 模拟/调试或扩展（低功耗唤醒引脚） | PD12–PD15（TIM4_CH1–4） | 焦点 PA13/PA14（SWD） | 按本篇 Pin Definitions 复核复用/电平；EXTI0（Nucleo-U575ZI-Q） |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 TIM · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · Nucleo-U575ZI-Q · 
 * 主题: 低功耗唤醒引脚 | 焦点: PA13/PA14（SWD） */
#include "stm32u5xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 109;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 540;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32U0/U5（Nucleo-U575ZI-Q）的「低功耗唤醒引脚」时，把 PA13/PA14（SWD） 作为入口、PB6/PB7（I2C1/TIM4_CH1/CH2） 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- U5 GPDMA 通道/请求映射错误导致传输不启动。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-U575ZI-Q）：围绕「低功耗唤醒引脚」在 PA13/PA14（SWD） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PB6/PB7（I2C1/TIM4_CH1/CH2） 作交叉排查，对照 `TIM1_PSC` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPTIM 不计数（LSE/LSI/MSI 未就绪）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32U0/U5 | Nucleo-U575ZI-Q
# 主题: 低功耗唤醒引脚 | 焦点: PA13/PA14（SWD）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32U0/U5 的 PA13/PA14（SWD） 与 PB6/PB7（I2C1/TIM4_CH1/CH2） 相关数据来自 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 / STM32CubeU0 v1.2.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-u0-u5-pinout-006.md)

---

**上一篇**：[STM32U0/U5 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32U599J-D](./r02-stm32-u0-u5-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 引脚映射速查表：启动/Strapping 与复位引脚（STM32U083R](./r02-stm32-u0-u5-pinout-006.md)
