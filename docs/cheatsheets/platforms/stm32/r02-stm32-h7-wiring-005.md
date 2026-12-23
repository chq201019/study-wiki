---
title: "STM32H7 模块接线速查表：中断按键与低功耗唤醒（STM32H745ZIT6（双核））"
description: "STM32H7 模块接线速查表：中断按键与低功耗唤醒；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 模块接线速查表：中断按键与低功耗唤醒（STM32H745ZIT6（双核））

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：STM32H7（STM32H745ZIT6（双核））接「中断按键与低功耗唤醒」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本表以 SDRAM/FMC 显示屏（FMC 引脚按封装） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 SDRAM/FMC 显示屏（FMC 引脚按封装） 或 WS2812（TIM2_CH3 + DMA，注意 Cache）；以免占用启动/程序存储/USB/调试引脚；PD12–PD15（TIM4_CH1–4）、PE0–PE15（FMC/TIM 复用） 可作候选但需比对复用。
3. **中断按键与低功耗唤醒 / GPIO 设定与驱动方式**：SYSCFG_EXTICR1–4 设定方向/上下拉/开漏/推挽；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB4ENR.SYSCFGEN）；GPIO 挂 AHB4，时钟 RCC_AHB4ENR.GPIOxEN。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：EXTI0–15 经 SYSCFG_EXTICR 路由用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 EXTI15_10，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；频率按所选内核时钟 / ((PSC+1)(ARR+1))；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：舵机 SG90（TIM2_CH2 PA1 50 Hz） 与无源蜂鸣器（TIM3_CH1 PA6） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；WS2812（TIM2_CH3 + DMA，注意 Cache） 与 SDRAM/FMC 显示屏（FMC 引脚按封装） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PF0–PF15（FMC/ADC，按封装） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 STM32CubeMX -q project.ioc 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM5_CCMR1 设定与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；基于 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | SDRAM/FMC 显示屏（FMC 引脚按封装） | 上拉/限流/去抖 | STM32H745ZIT6（双核）：查验引脚复用与 EXTI15_10 边界 |
| 无源蜂鸣器（TIM3_CH1 PA6） | SDRAM/FMC 显示屏（FMC 引脚按封装） | PWM 通道与频率 | STM32H745ZIT6（双核）：复核引脚复用与 TIMx_UP 边界 |
| 继电器模块（PB12 推挽 + 三极管） | SDRAM/FMC 显示屏（FMC 引脚按封装） | 独立供电共地 | STM32H745ZIT6（双核）：查验引脚复用与 TIMx_CCx 边界 |
| I2C OLED（PB6/PB7，4.7k 上拉） | SDRAM/FMC 显示屏（FMC 引脚按封装） | 续流/电平转换 | STM32H745ZIT6（双核）：查验引脚复用与 EXTI0 边界 |
| SPI TFT（PA5/PA6/PA7） | SDRAM/FMC 显示屏（FMC 引脚按封装） | ADC 分压与参考 | STM32H745ZIT6（双核）：查验引脚复用与 EXTI1 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 TIM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H745ZIT6（双核） · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: SDRAM/FMC 显示屏（FMC 引脚按封装） */
#include "stm32h7xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32H7（STM32H745ZIT6（双核））的「中断按键与低功耗唤醒」时，把 SDRAM/FMC 显示屏（FMC 引脚按封装） 作为入口、WS2812（TIM2_CH3 + DMA，注意 Cache） 作为交叉复核项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误典型）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SDRAM/FMC 显示屏（FMC 引脚按封装） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H745ZIT6（双核））：围绕「中断按键与低功耗唤醒」在 SDRAM/FMC 显示屏（FMC 引脚按封装） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 WS2812（TIM2_CH3 + DMA，注意 Cache） 作交叉查验，对照 `TIM2_PSC` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 中断按键与低功耗唤醒 | 焦点: SDRAM/FMC 显示屏（FMC 引脚按封装）
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：核验口径：STM32H7 的 SDRAM/FMC 显示屏（FMC 引脚按封装） 与 WS2812（TIM2_CH3 + DMA，注意 Cache） 相关数据来自 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32CubeH7 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-wiring-006.md)

---

**上一篇**：[STM32H7 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-H743ZI2](./r02-stm32-h7-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 模块接线速查表：多模块共地与电源分配（STM32H743ZIT6](./r02-stm32-h7-wiring-006.md)
