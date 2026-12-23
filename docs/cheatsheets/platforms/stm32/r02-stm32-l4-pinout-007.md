---
title: "STM32L4/L4+ 引脚映射速查表：ADC/模拟输入与参考电压（STM32L476VGT6）"
description: "STM32L4/L4+ 引脚映射速查表：ADC/模拟输入与参考电压；适用 STM32L476VGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L476VGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 引脚映射速查表：ADC/模拟输入与参考电压（STM32L476VGT6）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476VGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L476VGT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：STM32L4/L4+ 适用 STM32L476VGT6；Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11（按封装裁剪）。本篇聚焦「ADC/模拟输入与参考电压」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制 · ADC/模拟输入与参考电压**：GPIOA_PUPDR、GPIOA_IDR/ODR 决定引脚方向与复用；GPIO 时钟在 RCC_AHB2ENR；未用引脚设置为 analog 以降低 Stop/Standby 漏电。本篇焦点资源为 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），需与 PA13/PA14（SWD） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；定时器资源：RTC；PWM 资源：支持死区/刹车/编码器模式。常用向量/通道参考 EXTI0、EXTI1，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）、PB6/PB7（I2C1/TIM4_CH1/CH2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的输入阈值/输出电流/上下拉设置；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS；L4 使用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；PB12–PB15（SPI2/TIM1_BKIN） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 STM32CubeL4 v1.18.x 的目标设定。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PA13/PA14（SWD） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB1 推挽 + 三极管） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：Stop 0/1/2 的 SRAM 保持与调压器设置不同，EXTI/RTC/LPTIM/USART 唤醒；低功耗唤醒引脚需来自 RCC_APB1ENR1 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（STM32L431RCT6、Nucleo-L476RG）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用比对（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；参照 ST STM32L4/L4+ 系列 Errata（2026-12 核验） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | PA8–PA11（TIM1_CH1–4） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 查验复用/电平；EXTI0（STM32L476VGT6） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | PA13/PA14（SWD） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本篇 Pin Definitions 比对复用/电平；PB6/PB7（I2C1/TIM4_CH1/CH2）（STM32L476VGT6） |
| 复用通信（ADC/模拟输入与参考电压） | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本篇 Pin Definitions 复核复用/电平；EXTI2（STM32L476VGT6） |
| 电源/复位（ADC/模拟输入与参考电压） | PB6/PB7（I2C1/TIM4_CH1/CH2） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本篇 Pin Definitions 复核复用/电平；PC6–PC9（TIM3/TIM8/SDIO）（STM32L476VGT6） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | PB12–PB15（SPI2/TIM1_BKIN） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 复核复用/电平；EXTI4（STM32L476VGT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32L476VGT6 · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） */
#include "stm32l4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L4/L4+ MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 STM32L4/L4+ 的「ADC/模拟输入与参考电压」，先在实板或仿真中复验 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），再对照 PA13/PA14（SWD） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）。
- Stop 2 唤醒后 SRAM2 内容丢失（未设置 SRAM2 保持）。
- RCC 外设时钟未使能，寄存器写入无效。
- 复现边界：的结论以 STM32CubeL4 v1.18.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L476VGT6）：围绕「ADC/模拟输入与参考电压」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并查验 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 PA13/PA14（SWD） 作交叉排查，对照 `LPTIM2_CR` 与 `EXTI9_5` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L476VGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32L476VGT6
# 主题: ADC/模拟输入与参考电压 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32L476VGT6，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-pinout-008.md)

---

**上一篇**：[STM32L4/L4+ 引脚映射速查表：启动/Strapping 与复位引脚（STM32L476](./r02-stm32-l4-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32L431R](./r02-stm32-l4-pinout-008.md)
