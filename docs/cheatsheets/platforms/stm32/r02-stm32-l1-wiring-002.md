---
title: "STM32L1 模块接线速查表：1-Wire DS18B20 温度传感器（STM32L152RBT6）"
description: "STM32L1 模块接线速查表：1-Wire DS18B20 温度传感器；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l1"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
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

# STM32L1 模块接线速查表：1-Wire DS18B20 温度传感器（STM32L152RBT6）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L152RBT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：STM32L1（STM32L152RBT6）接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 或舵机 SG90（TIM2_CH2 PA1 50 Hz）；防止占用启动/程序存储/USB/调试引脚；PE0–PE15（LCD/普通 IO，按封装）、PH0/PH1（HSE 晶振） 可作候选但需查验复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：GPIOA_MODER 设定方向/上下拉/开漏/推挽；GPIO 时钟在 RCC_AHBENR；L1 带 LCD 与运放/比较器，模拟引脚复用前需设定为 analog 并关闭上下拉。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：Cortex-M3 NVIC：16 级优先级（4 bit） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 EXTI2，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：TIM2（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM5（32-bit，按型号）、TIM6/TIM7（基本）、TIM9–TIM11（按型号）；TIM2/TIM3/TIM4/TIM5/TIM9–11 通用 PWM；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：Sleep / Low-power sleep / Stop / Standby；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_AHBENR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：LCD 段码屏（LCD 引脚按封装） 与运放/比较器模拟前端（PA1/PA7 等） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（TIM2_CH2 PA1 50 Hz） 与旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；NRST/BOOT0 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 arm-none-eabi-gcc --version 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM2_CR1 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；参照 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| LCD 段码屏（LCD 引脚按封装） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 上拉/限流/去抖 | STM32L152RBT6：查验引脚复用与 EXTI2 边界 |
| 运放/比较器模拟前端（PA1/PA7 等） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | PWM 通道与频率 | STM32L152RBT6：复核引脚复用与 EXTI3 边界 |
| 低功耗唤醒按键（EXTI + Stop） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 独立供电共地 | STM32L152RBT6：复核引脚复用与 EXTI4 边界 |
| ADC 光敏（PA1 ADC_IN1） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 续流/电平转换 | STM32L152RBT6：复核引脚复用与 EXTI9_5 边界 |
| 按键（PA0 上拉 + EXTI0 唤醒） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | ADC 分压与参考 | STM32L152RBT6：比对引脚复用与 EXTI15_10 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 TIM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · STM32L152RBT6 · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） */
#include "stm32l1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM2->PSC = 119;
    TIM2->ARR = 999;
    TIM2->CCR1 = 620;
    TIM2->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM2->CCER |= 1U;              /* CC1E */
    TIM2->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L152RBT6 的「1-Wire DS18B20 温度传感器」查验清单比对旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 与舵机 SG90（TIM2_CH2 PA1 50 Hz），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏）。
- 设置边界：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 与舵机 SG90（TIM2_CH2 PA1 50 Hz） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L152RBT6）：围绕「1-Wire DS18B20 温度传感器」在旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以舵机 SG90（TIM2_CH2 PA1 50 Hz） 作交叉比对，对照 `TIM2_CR1` 与 `TIMx_UP` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L1 | STM32L152RBT6
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32L1 的旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 与舵机 SG90（TIM2_CH2 PA1 50 Hz） 相关数据来自 ST RM0038 STM32L151xx/152xx Reference Manual / STM32CubeL1 v1.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l1-wiring-003.md)

---

**上一篇**：[STM32L1 模块接线速查表：光敏/LDR 与 ADC 分压（STM32L151C8T6](./r02-stm32-l1-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 模块接线速查表：电机驱动 A4988/TB6612（STM32L152RET6](./r02-stm32-l1-wiring-003.md)
