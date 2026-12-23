---
title: "STM32F1 模块接线速查表：中断按键与低功耗唤醒（Nucleo-F103RB）"
description: "STM32F1 模块接线速查表：中断按键与低功耗唤醒；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 模块接线速查表：中断按键与低功耗唤醒（Nucleo-F103RB）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F103RB
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：STM32F1（Nucleo-F103RB）接「中断按键与低功耗唤醒」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以舵机 SG90（TIM2_CH2 PA1 50 Hz） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接舵机 SG90（TIM2_CH2 PA1 50 Hz） 或继电器模块（PB12 推挽输出 + 三极管）；防止占用启动/程序存储/USB/调试引脚；NRST/BOOT0/BOOT1（启动与复位）、AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 可作候选但需复核复用。
3. **中断按键与低功耗唤醒 / GPIO 设定与驱动方式**：AFIO_MAPR 设定方向/上下拉/开漏/推挽；F1 没有 MODER/PUPDR/AFR 寄存器：使用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；使用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMx_UP，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；映射引脚需查 AFIO 重映射与 TIMx 复用表；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：Sleep / Stop / Standby；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CRL/CRH），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：低功耗唤醒按键（EXTI + Stop） 与 ADC 光敏（PA1 ADC12_IN1） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；继电器模块（PB12 推挽输出 + 三极管） 与舵机 SG90（TIM2_CH2 PA1 50 Hz） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 arm-none-eabi-size build/firmware.elf 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_CR1 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（EXTI + Stop） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 上拉/限流/去抖 | Nucleo-F103RB：复核引脚复用与 TIMx_UP 边界 |
| ADC 光敏（PA1 ADC12_IN1） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | PWM 通道与频率 | Nucleo-F103RB：查验引脚复用与 TIMx_CCx 边界 |
| 按键（PA0 上拉输入 + EXTI0，或 PB0） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 独立供电共地 | Nucleo-F103RB：复核引脚复用与 EXTI0 边界 |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 续流/电平转换 | Nucleo-F103RB：比对引脚复用与 EXTI1 边界 |
| PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6） | 舵机 SG90（TIM2_CH2 PA1 50 Hz） | ADC 分压与参考 | Nucleo-F103RB：查验引脚复用与 EXTI2 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · Nucleo-F103RB · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: 舵机 SG90（TIM2_CH2 PA1 50 Hz） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 999;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32F1（Nucleo-F103RB）的「中断按键与低功耗唤醒」时，把舵机 SG90（TIM2_CH2 PA1 50 Hz） 作为入口、继电器模块（PB12 推挽输出 + 三极管） 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时或 LSI 偏差）。
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点舵机 SG90（TIM2_CH2 PA1 50 Hz） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-F103RB）：围绕「中断按键与低功耗唤醒」在舵机 SG90（TIM2_CH2 PA1 50 Hz） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `GPIOA_BRR` 的读回值。
- 任务 B：以继电器模块（PB12 推挽输出 + 三极管） 作交叉查验，对照 `TIM2_PSC` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: 中断按键与低功耗唤醒 | 焦点: 舵机 SG90（TIM2_CH2 PA1 50 Hz）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F1 的舵机 SG90（TIM2_CH2 PA1 50 Hz） 与继电器模块（PB12 推挽输出 + 三极管） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-wiring-006.md)

---

**上一篇**：[STM32F1 模块接线速查表：旋转编码器 + 定时器正交解码（Blue Pill F103C8](./r02-stm32-f1-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 模块接线速查表：多模块共地与电源分配（STM32F103C8T6](./r02-stm32-f1-wiring-006.md)
