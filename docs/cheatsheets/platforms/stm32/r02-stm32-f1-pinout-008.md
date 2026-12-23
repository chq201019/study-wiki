---
title: "STM32F1 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32F103ZET6）"
description: "STM32F1 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32F103ZET6）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103ZET6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：STM32F1 适用 STM32F103ZET6；Cortex-M3 72 MHz；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15（按 48/64/100/144 引脚封装裁剪）。本篇聚焦「I2C/SPI/UART 复用引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设定机制**：AFIO_MAPR、AFIO_EXTICR1–4 决定引脚方向与复用；F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。本篇焦点资源为 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表），需与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；定时器资源：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：映射引脚需查 AFIO 重映射与 TIMx 复用表。常用向量/通道参考 EXTI4、EXTI9_5，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）、PA8（TIM1_CH1，高级 PWM）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先复核 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 的输入阈值/输出电流/上下拉设置；F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设置模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-size build/firmware.elf；PA9/PA10（USART1 TX/RX） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 STM32CubeF1 v1.8.x 的目标设置。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 组合使用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC12_IN1）、按键（PA0 上拉输入 + EXTI0，或 PB0） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：Standby 最低功耗，退出复位；低功耗唤醒引脚需来自 RTC_CRL/CRH 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（STM32F103RBT6、STM32F103ZET6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；参照 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | 焦点 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 按本表 Pin Definitions 比对复用/电平；EXTI4（STM32F103ZET6） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 焦点 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 按本表 Pin Definitions 复核复用/电平；PA8（TIM1_CH1，高级 PWM）（STM32F103ZET6） |
| 复用通信（I2C/SPI/UART 复用引脚） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | 焦点 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 按本表 Pin Definitions 复核复用/电平；EXTI15_10（STM32F103ZET6） |
| 电源/复位（I2C/SPI/UART 复用引脚） | PA8（TIM1_CH1，高级 PWM） | 焦点 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 按本表 Pin Definitions 比对复用/电平；PA13/PA14（SWDIO/SWCLK 调试，默认复用）（STM32F103ZET6） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | PA9/PA10（USART1 TX/RX） | 焦点 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 按本表 Pin Definitions 查验复用/电平；TIMx_CCx（STM32F103ZET6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F103ZET6 · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） */
#include "stm32f1xx_hal.h"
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

本页面向 STM32F1（STM32F103ZET6）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时或 LSI 偏差）。
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F103ZET6）：围绕「I2C/SPI/UART 复用引脚」在 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_BRR` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作交叉排查，对照 `TIM2_PSC` 与 `EXTI0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | STM32F103ZET6
# 主题: I2C/SPI/UART 复用引脚 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）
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

- 口径说明：核验口径：STM32F1 的 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-pinout-009.md)

---

**上一篇**：[STM32F1 引脚映射速查表：ADC/模拟输入与参考电压（STM32F103RBT6 · R0](./r02-stm32-f1-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 引脚映射速查表：板载 LED 与按键引脚（Blue Pill F103C8T6](./r02-stm32-f1-pinout-009.md)
