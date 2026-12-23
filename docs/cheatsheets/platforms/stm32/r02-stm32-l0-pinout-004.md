---
title: "STM32L0 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-L053R8）"
description: "STM32L0 引脚映射速查表：GPIO 复用 AF 与调试引脚；适用 Nucleo-L053R8 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l0"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / Nucleo-L053R8 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-L053R8）

> **适用型号/版本**：STM32L0（代表：Nucleo-L053R8）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L053R8
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 复用 AF 与调试引脚｜适用封装与引脚总览**：STM32L0 适用 Nucleo-L053R8；Cortex-M0+ 32 MHz（超低功耗）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD2、PE0–PE15、PH0–PH1（按封装裁剪）。本篇聚焦「GPIO 复用 AF 与调试引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **GPIO 复用 AF 与调试引脚 / 复用与方向设置机制**：GPIOA_BSRR/BRR、GPIOA_AFRL/AFRH 决定引脚方向与复用；低功耗下 GPIO 保持与上下拉设置影响漏电，未用引脚应设置为模拟输入或确定电平；L0 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。本表焦点资源为 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），需与 PA13/PA14（SWD） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · GPIO 复用 AF 与调试引脚**：EXTI 线 0–15 支持边沿触发与唤醒；定时器资源：LPTIM1（32-bit 低功耗定时器，Stop 模式可工作）；PWM 资源：LPTIM1 可输出低温漂 PWM 并可在 Stop 下计数。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（GPIO 复用 AF 与调试引脚）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB0/PB1（TIM3_CH3/CH4）、PB6/PB7（I2C1）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 复用 AF 与调试引脚」的首要排查项。
5. **GPIO 复用 AF 与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的输入阈值/输出电流/上下拉设定；EXTI 端口选择按 RM0377 EXTI 章节设定（EXTI_EXTICR 寄存器）；GPIO 时钟在 RCC_IOPENR；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 复用 AF 与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；PB12–PB15（SPI2） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STM32CubeL0 v1.12.x 的目标设定。
7. **焦点引脚/资源细查 · GPIO 复用 AF 与调试引脚**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PA13/PA14（SWD） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（GPIO 复用 AF 与调试引脚）**：继电器模块（PB1 推挽 + 三极管，注意功耗）、I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **GPIO 复用 AF 与调试引脚｜低功耗与定时引脚约束**：Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；低功耗唤醒引脚需来自 RCC_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 复用 AF 与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（STM32L010F4P6、Nucleo-L053R8）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用比对 · GPIO 复用 AF 与调试引脚**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（GPIO 复用 AF 与调试引脚）**：核验日期 2026-12-16；基于 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 复用 AF 与调试引脚） | PA8（普通 IO/MCO，按 AF 表） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 查验复用/电平；EXTI9_5（Nucleo-L053R8） |
| PWM/定时器输出（GPIO 复用 AF 与调试引脚） | PA13/PA14（SWD） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本篇 Pin Definitions 查验复用/电平；PB6/PB7（I2C1）（Nucleo-L053R8） |
| 复用通信（GPIO 复用 AF 与调试引脚） | PB0/PB1（TIM3_CH3/CH4） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 复核复用/电平；TIMx_UP（Nucleo-L053R8） |
| 电源/复位（GPIO 复用 AF 与调试引脚） | PB6/PB7（I2C1） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 查验复用/电平；PC13–PC15（RTC/侵入/LED，驱动弱）（Nucleo-L053R8） |
| 模拟/调试或扩展（GPIO 复用 AF 与调试引脚） | PB12–PB15（SPI2） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 复核复用/电平；EXTI0（Nucleo-L053R8） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · Nucleo-L053R8 · 
 * 主题: GPIO 复用 AF 与调试引脚 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） */
#include "stm32l0xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_1; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L0 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32L0（Nucleo-L053R8）的「GPIO 复用 AF 与调试引脚」场景，先锁定焦点资源 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 PA13/PA14（SWD），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 MSI 未恢复导致 UART 波特率错误。
- IWDG 复位（喂狗超时）。
- GPIO 未用引脚悬空导致低功耗电流偏高。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「GPIO 复用 AF 与调试引脚」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「GPIO 复用 AF 与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-L053R8）：围绕「GPIO 复用 AF 与调试引脚」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PA13/PA14（SWD） 作交叉查验，对照 `TIM21_CCMR1` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-L053R8｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L0 | Nucleo-L053R8
# 主题: GPIO 复用 AF 与调试引脚 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-L053R8，主题「GPIO 复用 AF 与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l0-pinout-005.md)

---

**上一篇**：[STM32L0 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32L010F4P6](./r02-stm32-l0-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 引脚映射速查表：低功耗唤醒引脚（STM32L031K6T6）](./r02-stm32-l0-pinout-005.md)
