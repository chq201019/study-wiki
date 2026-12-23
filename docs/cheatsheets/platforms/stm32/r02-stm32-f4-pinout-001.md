---
title: "STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（STM32F407VGT6）"
description: "STM32F4 引脚映射速查表：GPIO 输入输出与上下拉；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（STM32F407VGT6）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F407VGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：STM32F4 适用 STM32F407VGT6；Cortex-M4F 84–180 MHz（F407 168 MHz）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11（按封装裁剪）。本篇聚焦「GPIO 输入输出与上下拉」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设定机制**：GPIOA_PUPDR、GPIOA_IDR/ODR 决定引脚方向与复用；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH。本表焦点资源为 PA13/PA14（SWDIO/SWCLK），需与 PB6/PB7（I2C1，TIM4_CH1/CH2） 一并查验是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：EXTI0–15 经 SYSCFG_EXTICR 路由；定时器资源：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)。常用向量/通道参考 TIMx_CCx、EXTI0，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）、PC6–PC9（TIM3/TIM8 复用，SDIO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前排查 PA13/PA14（SWDIO/SWCLK） 的输入阈值/输出电流/上下拉设定；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；AF0–AF15 编号查 DS8626 表；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；PD12–PD15（TIM4_CH1–4，LED） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 STM32CubeF4 v1.28.x 的目标设定。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：PA13/PA14（SWDIO/SWCLK） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PB6/PB7（I2C1，TIM4_CH1/CH2） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：ADC 光敏（PA1 ADC123_IN1）、按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：唤醒后 HSE 需重新起振；低功耗唤醒引脚需来自 PWR_CR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32F429IGT6、Discovery STM32F407G-DISC1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；基于 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本篇 Pin Definitions 查验复用/电平；TIMx_CCx（STM32F407VGT6） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | PB6/PB7（I2C1，TIM4_CH1/CH2） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本篇 Pin Definitions 复核复用/电平；PC6–PC9（TIM3/TIM8 复用，SDIO）（STM32F407VGT6） |
| 复用通信（GPIO 输入输出与上下拉） | PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本表 Pin Definitions 查验复用/电平；EXTI1（STM32F407VGT6） |
| 电源/复位（GPIO 输入输出与上下拉） | PC6–PC9（TIM3/TIM8 复用，SDIO） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本篇 Pin Definitions 查验复用/电平；PE0–PE15（FSMC/定时器复用，按封装）（STM32F407VGT6） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | PD12–PD15（TIM4_CH1–4，LED） | 焦点 PA13/PA14（SWDIO/SWCLK） | 按本表 Pin Definitions 查验复用/电平；EXTI3（STM32F407VGT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F407VGT6 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: PA13/PA14（SWDIO/SWCLK） */
#include "stm32f4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_1; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F4 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F4（STM32F407VGT6）的「GPIO 输入输出与上下拉」时，把 PA13/PA14（SWDIO/SWCLK） 作为入口、PB6/PB7（I2C1，TIM4_CH1/CH2） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- Stop 唤醒后 HSE 未就绪导致 USART 波特率异常。
- HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWDIO/SWCLK） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F407VGT6）：围绕「GPIO 输入输出与上下拉」在 PA13/PA14（SWDIO/SWCLK） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并复核 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 PB6/PB7（I2C1，TIM4_CH1/CH2） 作交叉比对，对照 `TIM1_BDTR` 与 `EXTI4` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32F407VGT6
# 主题: GPIO 输入输出与上下拉 | 焦点: PA13/PA14（SWDIO/SWCLK）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F407VGT6，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-pinout-002.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STM32F405RGT](./r02-stm32-f4-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 引脚映射速查表：中断引脚与边沿触发映射（STM32F405RGT6 ·](./r02-stm32-f4-pinout-002.md)
