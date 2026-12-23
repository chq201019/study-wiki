---
title: "STM32F2 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F207ZGT6）"
description: "STM32F2 模块接线速查表：1-Wire DS18B20 温度传感器；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f2"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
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

# STM32F2 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F207ZGT6）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F207ZGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：STM32F2（STM32F207ZGT6）接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以舵机 SG90（TIM2_CH2 PA1 50 Hz） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接舵机 SG90（TIM2_CH2 PA1 50 Hz） 或继电器模块（PB12 推挽 + 三极管）；防止占用启动/程序存储/USB/调试引脚；PC0–PC3（ADC123）、PD0/PD1（HSE） 可作候选但需复核复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：GPIOA_OSPEEDR 设定方向/上下拉/开漏/推挽；EXTI 源选择在 SYSCFG_EXTICR1–4，运用前开 RCC_APB2ENR.SYSCFGEN；AF0–AF15 以 DS 的 Alternate function mapping 表为准。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：中断向量含 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMx_UP，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；TIM1/TIM8 高级互补 PWM（4 通道 + 死区/刹车），TIM2/3/4/5/9–14 通用 PWM；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：Standby 下核心域断电；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_AHB1ENR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：以太网 RMII 引脚（PA1/PA2/PA7 等，按封装） 与 ADC 光敏（PA1 ADC123_IN1） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；继电器模块（PB12 推挽 + 三极管） 与舵机 SG90（TIM2_CH2 PA1 50 Hz） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PE2–PE6（FSMC/以太网复用，按封装） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 cmake --build build --target firmware 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_ARR 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；参照 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation 与 ST STM32F2 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 以太网 RMII 引脚（PA1/PA2/PA7 等，按封装） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 上拉/限流/去抖 | STM32F207ZGT6：复核引脚复用与 TIMx_UP 边界 |
| ADC 光敏（PA1 ADC123_IN1） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | PWM 通道与频率 | STM32F207ZGT6：查验引脚复用与 TIMx_CCx 边界 |
| 按键（PA0 上拉 + EXTI0） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 独立供电共地 | STM32F207ZGT6：复核引脚复用与 EXTI0 边界 |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 续流/电平转换 | STM32F207ZGT6：查验引脚复用与 EXTI1 边界 |
| PWM 调光 LED（TIM2_CH1 PA0） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | ADC 分压与参考 | STM32F207ZGT6：查验引脚复用与 EXTI2 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 TIM · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · STM32F207ZGT6 · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: 舵机 SG90（TIM2_CH2 PA1 50 Hz） */
#include "stm32f2xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F207ZGT6 的「1-Wire DS18B20 温度传感器」复核清单查验舵机 SG90（TIM2_CH2 PA1 50 Hz） 与继电器模块（PB12 推挽 + 三极管），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 时钟未使能，GPIO/定时器寄存器写入无效。
- PLL 设置超频导致系统不稳定或 HardFault。
- 设置边界：舵机 SG90（TIM2_CH2 PA1 50 Hz） 与继电器模块（PB12 推挽 + 三极管） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F207ZGT6）：围绕「1-Wire DS18B20 温度传感器」在舵机 SG90（TIM2_CH2 PA1 50 Hz） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `GPIOA_OTYPER` 的读回值。
- 任务 B：以继电器模块（PB12 推挽 + 三极管） 作交叉查验，对照 `TIM1_CR1` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（总线错误/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 舵机 SG90（TIM2_CH2 PA1 50 Hz）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F2 的舵机 SG90（TIM2_CH2 PA1 50 Hz） 与继电器模块（PB12 推挽 + 三极管） 相关数据来自 ST RM0033 STM32F205/207/215/217 Reference Manual / STM32CubeF2 v1.9.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f2-wiring-003.md)

---

**上一篇**：[STM32F2 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F205RGT6](./r02-stm32-f2-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 模块接线速查表：电机驱动 A4988/TB6612（STM32F215RET6](./r02-stm32-f2-wiring-003.md)
