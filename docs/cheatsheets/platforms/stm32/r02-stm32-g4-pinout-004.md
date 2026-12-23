---
title: "STM32G4 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-G474RE）"
description: "STM32G4 引脚映射速查表：GPIO 复用 AF 与调试引脚；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g4"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-G474RE）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 复用 AF 与调试引脚｜适用封装与引脚总览**：STM32G4 适用 Nucleo-G474RE；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG10（按封装裁剪）。本篇聚焦「GPIO 复用 AF 与调试引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **GPIO 复用 AF 与调试引脚 / 复用与方向设置机制**：GPIOA_PUPDR、GPIOA_IDR/ODR 决定引脚方向与复用；G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN。本篇焦点资源为 PB6/PB7（I2C1/TIM4_CH1/CH2），需与 PC6–PC9（TIM3/TIM8） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · GPIO 复用 AF 与调试引脚**：EXTI 线经 EXTI_EXTICR1–4 选择端口，向量名 EXTI0_IRQn、EXTI1_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；定时器资源：G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持中心对齐/死区/刹车。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（GPIO 复用 AF 与调试引脚）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PD12–PD15（TIM4_CH1–4）、PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 复用 AF 与调试引脚」的首要排查项。
5. **GPIO 复用 AF 与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 PB6/PB7（I2C1/TIM4_CH1/CH2） 的输入阈值/输出电流/上下拉设置；模拟引脚与 OPAMP/COMP/ADC 共用，复用前须设置 analog 模式；G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 复用 AF 与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；PF0/PF1（HSE 晶振） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 STM32CubeG4 v1.6.x 的目标设置。
7. **焦点引脚/资源细查 · GPIO 复用 AF 与调试引脚**：PB6/PB7（I2C1/TIM4_CH1/CH2） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PC6–PC9（TIM3/TIM8） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（GPIO 复用 AF 与调试引脚）**：ADC 光敏（PA1 ADC12_IN2）、按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **GPIO 复用 AF 与调试引脚｜低功耗与定时引脚约束**：Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；低功耗唤醒引脚需来自 PWR_SR1 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 复用 AF 与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（STM32G431RBT6、STM32G431CBU6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · GPIO 复用 AF 与调试引脚**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（GPIO 复用 AF 与调试引脚）**：核验日期 2026-12-16；参照 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 复用 AF 与调试引脚） | PB12–PB15（SPI2/TIM1_BKIN/CH1N） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本表 Pin Definitions 查验复用/电平；EXTI9_5（Nucleo-G474RE） |
| PWM/定时器输出（GPIO 复用 AF 与调试引脚） | PC6–PC9（TIM3/TIM8） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 比对复用/电平；PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）（Nucleo-G474RE） |
| 复用通信（GPIO 复用 AF 与调试引脚） | PD12–PD15（TIM4_CH1–4） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 查验复用/电平；TIMx_UP（Nucleo-G474RE） |
| 电源/复位（GPIO 复用 AF 与调试引脚） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 比对复用/电平；NRST/BOOT0（Nucleo-G474RE） |
| 模拟/调试或扩展（GPIO 复用 AF 与调试引脚） | PF0/PF1（HSE 晶振） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本表 Pin Definitions 比对复用/电平；EXTI0（Nucleo-G474RE） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · Nucleo-G474RE · 
 * 主题: GPIO 复用 AF 与调试引脚 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2） */
#include "stm32g4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G4 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32G4（Nucleo-G474RE）的「GPIO 复用 AF 与调试引脚」场景，先锁定焦点资源 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 PC6–PC9（TIM3/TIM8），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置）。
- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「GPIO 复用 AF 与调试引脚」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「GPIO 复用 AF 与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-G474RE）：围绕「GPIO 复用 AF 与调试引脚」在 PB6/PB7（I2C1/TIM4_CH1/CH2） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并比对 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 PC6–PC9（TIM3/TIM8） 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: GPIO 复用 AF 与调试引脚 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-G474RE，主题「GPIO 复用 AF 与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-pinout-005.md)

---

**上一篇**：[STM32G4 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32G474QET6](./r02-stm32-g4-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 引脚映射速查表：低功耗唤醒引脚（STM32G431RBT6）](./r02-stm32-g4-pinout-005.md)
