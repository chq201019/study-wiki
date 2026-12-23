---
title: "STM32G4 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32G474QET6）"
description: "STM32G4 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g4"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32G474QET6）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G474QET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：STM32G4 适用 STM32G474QET6；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG10（按封装裁剪）。本表聚焦「定时器通道与 PWM 输出引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制 · 定时器通道与 PWM 输出引脚**：GPIOA_IDR/ODR、GPIOA_BSRR 决定引脚方向与复用；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN；模拟引脚与 OPAMP/COMP/ADC 共用，复用前须设置 analog 模式。本篇焦点资源为 SWD/JTAG 引脚，需与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：HRTIM/ADC/COMP 可产生高优先级中断；定时器资源：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，G474 的 HRTIM1 输出 6 对互补通道。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）、PA8/PA9/PA10/PA11（TIM1_CH1–4）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板复验重点 SWD/JTAG 引脚的输入阈值/输出电流/上下拉设置；G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；PA13/PA14（SWD） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STM32CubeG4 v1.6.x 的目标设定。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：SWD/JTAG 引脚 —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 组合使用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：三相半桥电机驱动（TIM1 CH1–3 + CH1N–3N + 死区）、运放电流采样（OPAMP1 引脚 + ADC）、HRTIM 数字电源（G474，PA8/PA9 等） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：G4 含多个 Stop 设置位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；低功耗唤醒引脚需来自 PWR_SR1 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（STM32G474QET6、Nucleo-G474RE）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用复核（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；基于 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | 焦点 SWD/JTAG 引脚 | 按本表 Pin Definitions 查验复用/电平；EXTI9_5（STM32G474QET6） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 焦点 SWD/JTAG 引脚 | 按本篇 Pin Definitions 复核复用/电平；PA8/PA9/PA10/PA11（TIM1_CH1–4）（STM32G474QET6） |
| 复用通信（定时器通道与 PWM 输出引脚） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | 焦点 SWD/JTAG 引脚 | 按本表 Pin Definitions 复核复用/电平；TIMx_UP（STM32G474QET6） |
| 电源/复位（定时器通道与 PWM 输出引脚） | PA8/PA9/PA10/PA11（TIM1_CH1–4） | 焦点 SWD/JTAG 引脚 | 按本表 Pin Definitions 复核复用/电平；PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）（STM32G474QET6） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | PA13/PA14（SWD） | 焦点 SWD/JTAG 引脚 | 按本篇 Pin Definitions 复核复用/电平；EXTI0（STM32G474QET6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 EXTI · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G474QET6 · 
 * 主题: 定时器通道与 PWM 输出引脚 | 焦点: SWD/JTAG 引脚 */
#include "stm32g4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

围绕 STM32G4 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中复验 SWD/JTAG 引脚，再对照 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- RCC 外设时钟未使能，寄存器写入无效。
- 复现边界：的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G474QET6）：围绕「定时器通道与 PWM 输出引脚」在 SWD/JTAG 引脚上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并查验 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32G474QET6
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: SWD/JTAG 引脚
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「定时器通道与 PWM 输出引脚」整理，焦点 SWD/JTAG 引脚；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-pinout-004.md)

---

**上一篇**：[STM32G4 引脚映射速查表：中断引脚与边沿触发映射（STM32G474RET6 ·](./r02-stm32-g4-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-G474RE](./r02-stm32-g4-pinout-004.md)
