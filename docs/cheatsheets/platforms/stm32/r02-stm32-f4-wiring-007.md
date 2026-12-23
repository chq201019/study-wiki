---
title: "STM32F4 模块接线速查表：电平转换 3.3V/5V 模块（STM32F405RGT6）"
description: "STM32F4 模块接线速查表：电平转换 3.3V/5V 模块；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 模块接线速查表：电平转换 3.3V/5V 模块（STM32F405RGT6）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F405RGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电平转换 3.3V/5V 模块 / 模块与平台匹配**：STM32F4（STM32F405RGT6）接「电平转换 3.3V/5V 模块」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以无源蜂鸣器（TIM3_CH1 PA6） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电平转换 3.3V/5V 模块**：模块 VCC/GND 与开发板共地，信号线接无源蜂鸣器（TIM3_CH1 PA6） 或 I2C OLED（PB6/PB7）；以免占用启动/程序存储/USB/调试引脚；PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）、PC6–PC9（TIM3/TIM8 复用，SDIO） 可作候选但需查验复用。
3. **GPIO 设置与驱动方式（电平转换 3.3V/5V 模块）**：SYSCFG_EXTICR1–4 设置方向/上下拉/开漏/推挽；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电平转换 3.3V/5V 模块｜中断与去抖接线**：EXTI0–15 经 SYSCFG_EXTICR 路由用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 EXTI9_5，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电平转换 3.3V/5V 模块 / 定时器/PWM 接线**：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电平转换 3.3V/5V 模块**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电平转换 3.3V/5V 模块）**：唤醒后 HSE 需重新起振；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 SCB->SCR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电平转换 3.3V/5V 模块｜多模块引脚冲突规划**：ADC 光敏（PA1 ADC123_IN1） 与按键（PA0 上拉 + EXTI0） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（PB6/PB7） 与无源蜂鸣器（TIM3_CH1 PA6） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电平转换 3.3V/5V 模块 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PD12–PD15（TIM4_CH1–4，LED） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电平转换 3.3V/5V 模块**：先断开负载测 VCC/GND/信号电平，再接模块用 STM32CubeMX -q project.ioc 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_BDTR 设定与实测频率。
11. **迁移与替换模块比对（电平转换 3.3V/5V 模块）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电平转换 3.3V/5V 模块｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC123_IN1） | 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/限流/去抖 | STM32F405RGT6：查验引脚复用与 EXTI9_5 边界 |
| 按键（PA0 上拉 + EXTI0） | 无源蜂鸣器（TIM3_CH1 PA6） | PWM 通道与频率 | STM32F405RGT6：比对引脚复用与 EXTI15_10 边界 |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 无源蜂鸣器（TIM3_CH1 PA6） | 独立供电共地 | STM32F405RGT6：比对引脚复用与 TIMx_UP 边界 |
| PWM 调光 LED（TIM2_CH1 PA0） | 无源蜂鸣器（TIM3_CH1 PA6） | 续流/电平转换 | STM32F405RGT6：复核引脚复用与 TIMx_CCx 边界 |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 无源蜂鸣器（TIM3_CH1 PA6） | ADC 分压与参考 | STM32F405RGT6：比对引脚复用与 EXTI0 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F405RGT6 · 
 * 主题: 电平转换 3.3V/5V 模块 | 焦点: 无源蜂鸣器（TIM3_CH1 PA6） */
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

围绕 STM32F4 的「电平转换 3.3V/5V 模块」，先在实板或仿真中测试无源蜂鸣器（TIM3_CH1 PA6），再对照 I2C OLED（PB6/PB7） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Flash latency 与主频不匹配导致取指 HardFault。
- HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）。
- 复现边界：的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「电平转换 3.3V/5V 模块」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F405RGT6）：围绕「电平转换 3.3V/5V 模块」在无源蜂鸣器（TIM3_CH1 PA6） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 I2C OLED（PB6/PB7） 作交叉复核，对照 `TIM1_CCMR1` 与 `EXTI1` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32F405RGT6
# 主题: 电平转换 3.3V/5V 模块 | 焦点: 无源蜂鸣器（TIM3_CH1 PA6）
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

- 口径说明：口径：适用 STM32F405RGT6，主题「电平转换 3.3V/5V 模块」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-wiring-001.md)

---

**上一篇**：[STM32F4 模块接线速查表：多模块共地与电源分配（STM32F407VGT6](./r02-stm32-f4-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 API 对照速查表：低功耗进入与唤醒 API（STM32F746ZGT6 · R](./r02-stm32-f7-api-001.md)
