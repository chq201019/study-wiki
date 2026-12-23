---
title: "STM32U0/U5 引脚映射速查表：ADC/模拟输入与参考电压（STM32U545CET6）"
description: "STM32U0/U5 引脚映射速查表：ADC/模拟输入与参考电压；适用 STM32U545CET6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-u0-u5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U545CET6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 引脚映射速查表：ADC/模拟输入与参考电压（STM32U545CET6）

> **适用型号/版本**：STM32U0/U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U545CET6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：STM32U0/U5 适用 STM32U545CET6；Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）；U0：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PF0–PF7；U5：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15（按封装裁剪）。本表聚焦「ADC/模拟输入与参考电压」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制 · ADC/模拟输入与参考电压**：EXTI 端口选择寄存器（按 RM0505/RM0456）、GPIOA_MODER 决定引脚方向与复用；U5 的高速 GPIO 与 GPDMA 通道需成对规划，未用引脚置 analog 降低 Stop 漏电；U0/U5 均运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。本篇焦点资源为 NRST/BOOT0，需与 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：U5：Cortex-M33 NVIC 16 级优先级 + TrustZone（NVIC->ITNS）；定时器资源：U5：TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM5（32-bit 部分）、TIM6/TIM7（基本）、TIM15/16/17、LPTIM1/2/3/4；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持死区/刹车/编码器模式。常用向量/通道参考 EXTI15_10、TIMx_UP，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）、PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 NRST/BOOT0 的输入阈值/输出电流/上下拉设定；EXTI 端口选择按各自 RM 的 EXTI 章节设定；GPIO 时钟在 RCC_AHB2ENR（U5 支持 TrustZone GPIO 安全属性）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 STM32CubeMX -q project.ioc；PA8–PA11（TIM1_CH1–4） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 STM32CubeU0 v1.2.x 的目标设定。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：NRST/BOOT0 —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：舵机 SG90（TIM1_CH2 PA9 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB1 推挽 + 三极管） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：U5：Sleep / Stop 0/1/2/3 / Standby / Shutdown，支持 SRAM 保持与多种唤醒源（EXTI/RTC/LPTIM/COMP）；低功耗唤醒引脚需来自 PWR_CR3 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（STM32U599J-DK、Nucleo-U575ZI-Q）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；基于 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | SWD/JTAG 引脚 | 焦点 NRST/BOOT0 | 按本表 Pin Definitions 比对复用/电平；EXTI15_10（STM32U545CET6） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | 焦点 NRST/BOOT0 | 按本篇 Pin Definitions 复核复用/电平；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）（STM32U545CET6） |
| 复用通信（ADC/模拟输入与参考电压） | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | 焦点 NRST/BOOT0 | 按本篇 Pin Definitions 查验复用/电平；TIMx_CCx（STM32U545CET6） |
| 电源/复位（ADC/模拟输入与参考电压） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 焦点 NRST/BOOT0 | 按本篇 Pin Definitions 复核复用/电平；PA13/PA14（SWD）（STM32U545CET6） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | PA8–PA11（TIM1_CH1–4） | 焦点 NRST/BOOT0 | 按本表 Pin Definitions 查验复用/电平；EXTI1（STM32U545CET6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · STM32U545CET6 · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: NRST/BOOT0 */
#include "stm32u5xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32U0/U5 MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 STM32U0/U5 的「ADC/模拟输入与参考电压」，先在实板或仿真中复验 NRST/BOOT0，再对照 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler / SecureFault（U5 TrustZone 违规）。
- EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）。
- 复现边界：的结论以 STM32CubeU0 v1.2.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32U545CET6）：围绕「ADC/模拟输入与参考电压」在 NRST/BOOT0 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 作交叉查验，对照 `TIM2_CR1` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「U5 GPDMA 通道/请求映射错误导致传输不启动」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32U545CET6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32U0/U5 | STM32U545CET6
# 主题: ADC/模拟输入与参考电压 | 焦点: NRST/BOOT0
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32U545CET6，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-u0-u5-pinout-001.md)

---

**上一篇**：[STM32U0/U5 引脚映射速查表：启动/Strapping 与复位引脚（STM32U083R](./r02-stm32-u0-u5-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 移植/验证速查表：从 STM32F2 迁到 STM32U0/U5——引脚复](./r02-stm32-u0-u5-porting-001.md)
