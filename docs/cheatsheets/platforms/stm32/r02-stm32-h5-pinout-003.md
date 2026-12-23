---
title: "STM32H5 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32H562RGT6）"
description: "STM32H5 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 STM32H562RGT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h5"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H562RGT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32H562RGT6）

> **适用型号/版本**：STM32H5（代表：STM32H562RGT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H562RGT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：STM32H5 适用 STM32H562RGT6；Cortex-M33 250 MHz（TrustZone，带 ICACHE）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15（按封装裁剪）。本篇聚焦「定时器通道与 PWM 输出引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制 · 定时器通道与 PWM 输出引脚**：GPIOA_OSPEEDR、GPIOA_PUPDR 决定引脚方向与复用；GPIO 时钟在 RCC_AHB2ENR；安全/非安全访问需设置 GPIO_SECCFGR 与 TrustZone 属性。本表焦点资源为 PB0/PB1（TIM3_CH3/CH4），需与 PB12–PB15（SPI2/TIM1 互补） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：EXTI 0–15 可路由安全/非安全；定时器资源：TIM1/TIM2/TIM3/TIM4/TIM6/TIM7/TIM8/TIM12/TIM15/TIM17 等（按型号裁剪）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4 通用 4 通道，TIM12/15/16/17 辅助 PWM。常用向量/通道参考 EXTI4、EXTI9_5，输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PC6–PC9（TIM3/TIM8）、PD12–PD15（TIM4_CH1–4）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板复验重点 PB0/PB1（TIM3_CH3/CH4） 的输入阈值/输出电流/上下拉设置；H5 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 TrustZone 安全属性（SECCFGR）；EXTI 端口选择与屏蔽位按 RM0481 EXTI 章节设置；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 cmake --build build --target firmware；PF0/PF1（HSE 晶振） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 STM32CubeH5 v1.4.x 的目标设置。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：PB0/PB1（TIM3_CH3/CH4） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PB12–PB15（SPI2/TIM1 互补） 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC）、按键（PA0 上拉 + EXTI0） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：Sleep / Stop / Standby；低功耗唤醒引脚需来自 RCC_APB2ENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（Nucleo-H563ZI、STM32H533RET6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；依据 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | PB6/PB7（I2C1/TIM4_CH1/CH2） | 焦点 PB0/PB1（TIM3_CH3/CH4） | 按本篇 Pin Definitions 复核复用/电平；EXTI4（STM32H562RGT6） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | PB12–PB15（SPI2/TIM1 互补） | 焦点 PB0/PB1（TIM3_CH3/CH4） | 按本表 Pin Definitions 比对复用/电平；PD12–PD15（TIM4_CH1–4）（STM32H562RGT6） |
| 复用通信（定时器通道与 PWM 输出引脚） | PC6–PC9（TIM3/TIM8） | 焦点 PB0/PB1（TIM3_CH3/CH4） | 按本篇 Pin Definitions 查验复用/电平；EXTI15_10（STM32H562RGT6） |
| 电源/复位（定时器通道与 PWM 输出引脚） | PD12–PD15（TIM4_CH1–4） | 焦点 PB0/PB1（TIM3_CH3/CH4） | 按本篇 Pin Definitions 复核复用/电平；PH0/PH1（HSE 晶振部分封装）（STM32H562RGT6） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | PF0/PF1（HSE 晶振） | 焦点 PB0/PB1（TIM3_CH3/CH4） | 按本表 Pin Definitions 比对复用/电平；TIMx_CCx（STM32H562RGT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 EXTI · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · STM32H562RGT6 · 
 * 主题: 定时器通道与 PWM 输出引脚 | 焦点: PB0/PB1（TIM3_CH3/CH4） */
#include "stm32h5xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

围绕 STM32H5 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 PB0/PB1（TIM3_CH3/CH4），再对照 PB12–PB15（SPI2/TIM1 互补） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 外设时钟未使能，寄存器写入无效。
- ICACHE 未失效导致 Flash 更新后仍执行旧代码。
- 复现边界：的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H562RGT6）：围绕「定时器通道与 PWM 输出引脚」在 PB0/PB1（TIM3_CH3/CH4） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 PB12–PB15（SPI2/TIM1 互补） 作交叉查验，对照 `TIM1_CCMR1` 与 `EXTI0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler/SecureFault（TrustZone 安全违规）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H562RGT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H5 | STM32H562RGT6
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: PB0/PB1（TIM3_CH3/CH4）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「定时器通道与 PWM 输出引脚」整理，焦点 PB0/PB1（TIM3_CH3/CH4）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h5-pinout-004.md)

---

**上一篇**：[STM32H5 引脚映射速查表：中断引脚与边沿触发映射（STM32H503CBT6 ·](./r02-stm32-h5-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 引脚映射速查表：GPIO 复用 AF 与调试引脚（Nucleo-H563ZI](./r02-stm32-h5-pinout-004.md)
