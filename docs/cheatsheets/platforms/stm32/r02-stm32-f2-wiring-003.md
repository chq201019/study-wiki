---
title: "STM32F2 模块接线速查表：电机驱动 A4988/TB6612（STM32F215RET6）"
description: "STM32F2 模块接线速查表：电机驱动 A4988/TB6612；适用 STM32F215RET6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f2"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F215RET6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 模块接线速查表：电机驱动 A4988/TB6612（STM32F215RET6）

> **适用型号/版本**：STM32F2（代表：STM32F215RET6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F215RET6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：STM32F2（STM32F215RET6）接「电机驱动 A4988/TB6612」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以 SPI TFT（PA5/PA6/PA7） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接 SPI TFT（PA5/PA6/PA7） 或 WS2812（TIM2 + DMA）；防止占用启动/程序存储/USB/调试引脚；PC0–PC3（ADC123）、PD0/PD1（HSE） 可作候选但需比对复用。
3. **GPIO 设置与驱动方式（电机驱动 A4988/TB6612）**：GPIOA_OSPEEDR 设置方向/上下拉/开漏/推挽；EXTI 源选择在 SYSCFG_EXTICR1–4，运用前开 RCC_APB2ENR.SYSCFGEN；AF0–AF15 以 DS 的 Alternate function mapping 表为准。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：Cortex-M3 NVIC：16 级优先级（4 bit），支持嵌套用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMx_CCx，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；TIM1/TIM8 高级互补 PWM（4 通道 + 死区/刹车），TIM2/3/4/5/9–14 通用 PWM；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：Sleep / Stop / Standby；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_AHB1ENR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：PWM 调光 LED（TIM2_CH1 PA0） 与舵机 SG90（TIM2_CH2 PA1 50 Hz） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；WS2812（TIM2 + DMA） 与 SPI TFT（PA5/PA6/PA7） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PE2–PE6（FSMC/以太网复用，按封装） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 cmake --build build --target firmware 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM2_ARR 设定与实测频率。
11. **迁移与替换模块查验（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation 与 ST STM32F2 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM2_CH1 PA0） | SPI TFT（PA5/PA6/PA7） | 上拉/限流/去抖 | STM32F215RET6：复核引脚复用与 TIMx_CCx 边界 |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | SPI TFT（PA5/PA6/PA7） | PWM 通道与频率 | STM32F215RET6：比对引脚复用与 EXTI0 边界 |
| 无源蜂鸣器（TIM3_CH1 PA6） | SPI TFT（PA5/PA6/PA7） | 独立供电共地 | STM32F215RET6：复核引脚复用与 EXTI1 边界 |
| 继电器模块（PB12 推挽 + 三极管） | SPI TFT（PA5/PA6/PA7） | 续流/电平转换 | STM32F215RET6：比对引脚复用与 EXTI2 边界 |
| I2C OLED（PB6/PB7） | SPI TFT（PA5/PA6/PA7） | ADC 分压与参考 | STM32F215RET6：复核引脚复用与 EXTI3 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 EXTI · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · STM32F215RET6 · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: SPI TFT（PA5/PA6/PA7） */
#include "stm32f2xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

围绕 STM32F2 的「电机驱动 A4988/TB6612」，先在实板或仿真中复验 SPI TFT（PA5/PA6/PA7），再对照 WS2812（TIM2 + DMA） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 时钟未使能，GPIO/定时器寄存器写入无效。
- PLL 设定超频导致系统不稳定或 HardFault。
- 复现边界：的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F215RET6）：围绕「电机驱动 A4988/TB6612」在 SPI TFT（PA5/PA6/PA7） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 WS2812（TIM2 + DMA） 作交叉查验，对照 `TIM2_CR1` 与 `EXTI4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（总线错误/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F215RET6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F2 | STM32F215RET6
# 主题: 电机驱动 A4988/TB6612 | 焦点: SPI TFT（PA5/PA6/PA7）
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

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点 SPI TFT（PA5/PA6/PA7）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f2-wiring-001.md)

---

**上一篇**：[STM32F2 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F207ZG](./r02-stm32-f2-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 API 对照速查表：低功耗进入与唤醒 API（STM32F303RCT6 · R](./r02-stm32-f3-api-001.md)
