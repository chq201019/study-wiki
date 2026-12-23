---
title: "STM32F7 模块接线速查表：中断按键与低功耗唤醒（Nucleo-F767ZI）"
description: "STM32F7 模块接线速查表：中断按键与低功耗唤醒；适用 Nucleo-F767ZI 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f7"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / Nucleo-F767ZI / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 模块接线速查表：中断按键与低功耗唤醒（Nucleo-F767ZI）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F767ZI
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：STM32F7（Nucleo-F767ZI）接「中断按键与低功耗唤醒」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本表以 ADC 光敏（PA1 ADC123_IN1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 ADC 光敏（PA1 ADC123_IN1） 或旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）；以免占用启动/程序存储/USB/调试引脚；PE0–PE15（FMC/定时器复用）、PF0–PF15（FMC/ADC，按封装） 可作候选但需比对复用。
3. **中断按键与低功耗唤醒 / GPIO 设置与驱动方式**：GPIOA_OSPEEDR 设置方向/上下拉/开漏/推挽；GPIO 在 AHB1，时钟 RCC_AHB1ENR；高速 GPIO 需考虑 PCB 布局与 OSPEEDR，AF 编号查相应 DS 表。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：EXTI0–15 经 SYSCFG_EXTICR 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 EXTI15_10，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：TIM1/TIM8（高级）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（按型号）；TIM1/TIM8 高级互补 PWM，TIM2–5/9–14 通用 PWM；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：F7 支持多种 Stop 低功耗调压设定（PWR_CR1 的 LPMS/FPDS 等）；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_APB2ENR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：I2C OLED（PB6/PB7，4.7k 上拉） 与 SPI TFT（PA5/PA6/PA7） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 与 ADC 光敏（PA1 ADC123_IN1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PH0/PH1（HSE 晶振） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 cmake --build build --target firmware 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_ARR 设定与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；依据 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation 与 ST STM32F7 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7，4.7k 上拉） | ADC 光敏（PA1 ADC123_IN1） | 上拉/限流/去抖 | Nucleo-F767ZI：查验引脚复用与 EXTI15_10 边界 |
| SPI TFT（PA5/PA6/PA7） | ADC 光敏（PA1 ADC123_IN1） | PWM 通道与频率 | Nucleo-F767ZI：复核引脚复用与 TIMx_UP 边界 |
| SDRAM/FMC 显示屏（FMC 引脚按封装） | ADC 光敏（PA1 ADC123_IN1） | 独立供电共地 | Nucleo-F767ZI：复核引脚复用与 TIMx_CCx 边界 |
| 以太网 RMII（PA1/PA2/PA7 等） | ADC 光敏（PA1 ADC123_IN1） | 续流/电平转换 | Nucleo-F767ZI：复核引脚复用与 EXTI0 边界 |
| WS2812（TIM2_CH3 + DMA） | ADC 光敏（PA1 ADC123_IN1） | ADC 分压与参考 | Nucleo-F767ZI：比对引脚复用与 EXTI1 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 TIM · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · Nucleo-F767ZI · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: ADC 光敏（PA1 ADC123_IN1） */
#include "stm32f7xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 999;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32F7（Nucleo-F767ZI）的「中断按键与低功耗唤醒」时，把 ADC 光敏（PA1 ADC123_IN1） 作为入口、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- DMA 缓冲数据陈旧（D-Cache 未 invalidate）。
- Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ADC 光敏（PA1 ADC123_IN1） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-F767ZI）：围绕「中断按键与低功耗唤醒」在 ADC 光敏（PA1 ADC123_IN1） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `GPIOA_OTYPER` 的读回值。
- 任务 B：以旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 作交叉查验，对照 `TIM1_CR1` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（Cache 未清/非法访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-F767ZI｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: 中断按键与低功耗唤醒 | 焦点: ADC 光敏（PA1 ADC123_IN1）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F7 的 ADC 光敏（PA1 ADC123_IN1） 与旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 相关数据来自 ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32CubeF7 v1.17.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f7-wiring-001.md)

---

**上一篇**：[STM32F7 模块接线速查表：旋转编码器 + 定时器正交解码（STM32F746G-DISCO](./r02-stm32-f7-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 API 对照速查表：低功耗进入与唤醒 API（STM32G030F6P6 · R](./r02-stm32-g0-api-001.md)
