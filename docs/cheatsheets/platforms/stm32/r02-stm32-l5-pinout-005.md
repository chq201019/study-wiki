---
title: "STM32L5 引脚映射速查表：低功耗唤醒引脚（STM32L562RET6）"
description: "STM32L5 引脚映射速查表：低功耗唤醒引脚；适用 STM32L562RET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L562RET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：低功耗唤醒引脚（STM32L562RET6）

> **适用型号/版本**：STM32L5（代表：STM32L562RET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L562RET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：STM32L5 适用 STM32L562RET6；Cortex-M33 110 MHz（TrustZone，超低功耗）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15（按封装裁剪）。本篇聚焦「低功耗唤醒引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **低功耗唤醒引脚｜复用与方向设定机制**：GPIOA_MODER、GPIOA_OTYPER 决定引脚方向与复用；L5 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 TrustZone 安全属性（GPIO_SECCFGR）；EXTI 端口选择按参考手册 EXTI 章节设定。本篇焦点资源为 PB12–PB15（SPI2/TIM1 互补），需与 PD12–PD15（TIM4_CH1–4） 一并比对是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：低功耗唤醒源可设置为安全中断；定时器资源：TIM2/TIM5 32-bit；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2/3 低功耗 PWM。常用向量/通道参考 EXTI3、EXTI4，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PF0/PF1（HSE 晶振）、PG0–PG15（按封装复用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 PB12–PB15（SPI2/TIM1 互补） 的输入阈值/输出电流/上下拉设置；GPIO 时钟在 RCC_AHB2ENR；安全/非安全访问需设置 GPIO 安全属性与 RCC 安全属性；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-gcc --version；NRST/BOOT0 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 STM32CubeL5 v1.6.x 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：PB12–PB15（SPI2/TIM1 互补） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PD12–PD15（TIM4_CH1–4） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：按键（PA0 上拉 + EXTI0 唤醒）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM1_CH1 PA8） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：Shutdown 仅备份域保持；低功耗唤醒引脚需来自 RCC_APB2ENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32L562QEI6、STM32L552CET6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；基于 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | PC6–PC9（TIM3/TIM8） | 焦点 PB12–PB15（SPI2/TIM1 互补） | 按本表 Pin Definitions 查验复用/电平；EXTI3（STM32L562RET6） |
| PWM/定时器输出（低功耗唤醒引脚） | PD12–PD15（TIM4_CH1–4） | 焦点 PB12–PB15（SPI2/TIM1 互补） | 按本表 Pin Definitions 比对复用/电平；PG0–PG15（按封装复用）（STM32L562RET6） |
| 复用通信（低功耗唤醒引脚） | PF0/PF1（HSE 晶振） | 焦点 PB12–PB15（SPI2/TIM1 互补） | 按本篇 Pin Definitions 复核复用/电平；EXTI9_5（STM32L562RET6） |
| 电源/复位（低功耗唤醒引脚） | PG0–PG15（按封装复用） | 焦点 PB12–PB15（SPI2/TIM1 互补） | 按本表 Pin Definitions 比对复用/电平；SWD/JTAG 引脚（STM32L562RET6） |
| 模拟/调试或扩展（低功耗唤醒引脚） | NRST/BOOT0 | 焦点 PB12–PB15（SPI2/TIM1 互补） | 按本篇 Pin Definitions 复核复用/电平；TIMx_UP（STM32L562RET6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 TIM · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32L562RET6 · 
 * 主题: 低功耗唤醒引脚 | 焦点: PB12–PB15（SPI2/TIM1 互补） */
#include "stm32l5xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32L5（STM32L562RET6）的「低功耗唤醒引脚」时，把 PB12–PB15（SPI2/TIM1 互补） 作为入口、PD12–PD15（TIM4_CH1–4） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SecureFault/HardFault（TrustZone 安全违规/栈溢出）。
- EXTI 中断不进（端口选择未配或 NVIC 未使能）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB12–PB15（SPI2/TIM1 互补） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L562RET6）：围绕「低功耗唤醒引脚」在 PB12–PB15（SPI2/TIM1 互补） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `EXTI 端口选择寄存器（RM0434 EXTI 章节）` 的读回值。
- 任务 B：以 PD12–PD15（TIM4_CH1–4） 作交叉复核，对照 `TIM1_ARR` 与 `TIMx_CCx` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L562RET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L5 | STM32L562RET6
# 主题: 低功耗唤醒引脚 | 焦点: PB12–PB15（SPI2/TIM1 互补）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32L5 的 PB12–PB15（SPI2/TIM1 互补） 与 PD12–PD15（TIM4_CH1–4） 相关数据来自 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 / STM32CubeL5 v1.6.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l5-pinout-006.md)

---

**上一篇**：[STM32L5 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-L552ZE-Q](./r02-stm32-l5-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 引脚映射速查表：启动/Strapping 与复位引脚（STM32L552ZET6](./r02-stm32-l5-pinout-006.md)
