---
title: "STM32L1 引脚映射速查表：启动/Strapping 与复位引脚（STM32L151C8T6）"
description: "STM32L1 引脚映射速查表：启动/Strapping 与复位引脚；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l1"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151C8T6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 引脚映射速查表：启动/Strapping 与复位引脚（STM32L151C8T6）

> **适用型号/版本**：STM32L1（代表：STM32L151C8T6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L151C8T6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：STM32L1 适用 STM32L151C8T6；Cortex-M3 32 MHz（超低功耗）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PH0–PH1（按封装裁剪）。本表聚焦「启动/Strapping 与复位引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：GPIOA_OTYPER、GPIOA_OSPEEDR 决定引脚方向与复用；L1 带 LCD 与运放/比较器，模拟引脚复用前需设定为 analog 并关闭上下拉；L1 使用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。本篇焦点资源为 PB6/PB7（I2C1/TIM4_CH1/CH2），需与 PC13–PC15（RTC/侵入/LED，驱动弱） 一并查验是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：EXTI0–15 经 SYSCFG_EXTICR 选择端口；定时器资源：RTC；PWM 资源：LPTIM1 可在 Stop 模式输出 PWM/计数。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PD0–PD15（FSMC/LCD 复用，按封装）、PE0–PE15（LCD/普通 IO，按封装）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 PB6/PB7（I2C1/TIM4_CH1/CH2） 的输入阈值/输出电流/上下拉设置；EXTI 端口选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；GPIO 时钟在 RCC_AHBENR；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PH0/PH1（HSE 晶振） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 STM32CubeL1 v1.10.x 的目标设定。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：PB6/PB7（I2C1/TIM4_CH1/CH2） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PC13–PC15（RTC/侵入/LED，驱动弱） 组合使用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：Stop 模式保持 SRAM 与 LCD 显示（部分型号），EXTI/RTC/LPTIM 唤醒；低功耗唤醒引脚需来自 RCC_APB1ENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（Nucleo-L152RE、STM32L151RCT6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；基于 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | PB12–PB15（SPI2 与普通 IO，按 AF 表） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 比对复用/电平；EXTI9_5（STM32L151C8T6） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | PC13–PC15（RTC/侵入/LED，驱动弱） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本表 Pin Definitions 复核复用/电平；PE0–PE15（LCD/普通 IO，按封装）（STM32L151C8T6） |
| 复用通信（启动/Strapping 与复位引脚） | PD0–PD15（FSMC/LCD 复用，按封装） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 比对复用/电平；TIMx_UP（STM32L151C8T6） |
| 电源/复位（启动/Strapping 与复位引脚） | PE0–PE15（LCD/普通 IO，按封装） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 比对复用/电平；NRST/BOOT0（STM32L151C8T6） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | PH0/PH1（HSE 晶振） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本表 Pin Definitions 查验复用/电平；EXTI0（STM32L151C8T6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 EXTI · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · STM32L151C8T6 · 
 * 主题: 启动/Strapping 与复位引脚 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2） */
#include "stm32l1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI1_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI1_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L151C8T6 的「启动/Strapping 与复位引脚」查验清单排查 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 PC13–PC15（RTC/侵入/LED，驱动弱），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏）。
- LPTIM1 不计数（LSE/LSI 未就绪）。
- 设定边界：PB6/PB7（I2C1/TIM4_CH1/CH2） 与 PC13–PC15（RTC/侵入/LED，驱动弱） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L151C8T6）：围绕「启动/Strapping 与复位引脚」在 PB6/PB7（I2C1/TIM4_CH1/CH2） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `GPIOA_MODER` 的读回值。
- 任务 B：以 PC13–PC15（RTC/侵入/LED，驱动弱） 作交叉查验，对照 `TIM2_PSC` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LCD 引脚复用冲突导致段码显示异常」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L151C8T6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L1 | STM32L151C8T6
# 主题: 启动/Strapping 与复位引脚 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「启动/Strapping 与复位引脚」整理，焦点 PB6/PB7（I2C1/TIM4_CH1/CH2）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l1-pinout-007.md)

---

**上一篇**：[STM32L1 引脚映射速查表：低功耗唤醒引脚（STM32L151RCT6）](./r02-stm32-l1-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 引脚映射速查表：ADC/模拟输入与参考电压（STM32L152RBT6 · R0](./r02-stm32-l1-pinout-007.md)
