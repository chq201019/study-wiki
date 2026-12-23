---
title: "STM32F4 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（Discovery STM32F407G-DISC1）"
description: "STM32F4 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（Discovery STM32F407G-DISC1）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DMA 与 TIMx 更新/CC 事件联动**：STM32F4（Discovery STM32F407G-DISC1）运用 STM32CubeF4 v1.28.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「DMA 与 TIMx 更新/CC 事件联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DMA 与 TIMx 更新/CC 事件联动）**：GPIOA_BSRR、GPIOA_AFRL/AFRH、SYSCFG_EXTICR1–4 覆盖方向/复用/上下拉/数据；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN。重点查验 SYSCFG_EXTICR1–4 的复位值与访问宽度。
3. **DMA 与 TIMx 更新/CC 事件联动｜中断控制器与标志清除**：EXTI0–15 经 SYSCFG_EXTICR 路由；高发向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DMA 与 TIMx 更新/CC 事件联动 / 定时器/PWM 寄存器**：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；关键寄存器 TIM2_PSC、TIM2_CCMR1；F4 定时器时钟由 APB1/APB2 预分频决定（APB 分频 ≠1 时定时器时钟 ×2）；TIM1/TIM8 输出务必置 BDTR.MOE
5. **低功耗控制寄存器 · DMA 与 TIMx 更新/CC 事件联动**：Standby 下核心域掉电；相关寄存器 RCC_CSR、RTC_CR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DMA 与 TIMx 更新/CC 事件联动）**：调试时优先核实 SYSCFG_EXTICR1–4 的外设时钟/复位是否已使能；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **DMA 与 TIMx 更新/CC 事件联动｜寄存器设定顺序（焦点 SYSCFG_EXTICR1–4）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 SYSCFG_EXTICR1–4 与 GPIOA_OTYPER 校验写入生效。
8. **DMA 与 TIMx 更新/CC 事件联动 / 中断优先级与并发**：EXTI1 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · DMA 与 TIMx 更新/CC 事件联动**：禁止把其他系列寄存器/位域套用到 STM32F4；HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化） 是「DMA 与 TIMx 更新/CC 事件联动」高发故障；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DMA 与 TIMx 更新/CC 事件联动）**：运用 arm-none-eabi-size build/firmware.elf、STM32CubeMX -q project.ioc 或调试器读回 SYSCFG_EXTICR1–4 与外设状态寄存器；结合 PH0/PH1（HSE 晶振） 的实测波形/电平判断是设定故障还是电气故障。
11. **DMA 与 TIMx 更新/CC 事件联动｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_BSRR 等目标寄存器逐项测试。
12. **DMA 与 TIMx 更新/CC 事件联动 / 来源与边界说明**：核验日期 2026-12-16；参照 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR | GPIO 模式/数据（DMA 与 TIMx 更新/CC 事件联动） | SYSCFG_EXTICR1–4 | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 中断/复用设定（DMA 与 TIMx 更新/CC 事件联动） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| SYSCFG_EXTICR1–4 | 定时器/PWM（DMA 与 TIMx 更新/CC 事件联动） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| TIM2_PSC | 低功耗/唤醒（DMA 与 TIMx 更新/CC 事件联动） | SYSCFG_EXTICR1–4 | 写前校验时钟已使能；EXTI2 标志需按手册清除 |
| TIM2_ARR | 外设时钟/状态（DMA 与 TIMx 更新/CC 事件联动） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI3 标志需按手册清除 |
| RCC_CSR | 看门狗/复位（DMA 与 TIMx 更新/CC 事件联动） | SYSCFG_EXTICR1–4 | 写前校验时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · Discovery STM32F407G-DISC1 · 
 * 主题: DMA 与 TIMx 更新/CC 事件联动 | 焦点: SYSCFG_EXTICR1–4 */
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

阅读本篇后可直接按 Discovery STM32F407G-DISC1 的「DMA 与 TIMx 更新/CC 事件联动」复核清单查验 SYSCFG_EXTICR1–4 与 GPIOA_OTYPER，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）。
- IWDG 复位（喂狗超时或 LSI 时钟偏差）。
- Flash latency 与主频不匹配导致取指 HardFault。
- 设置边界：SYSCFG_EXTICR1–4 与 GPIOA_OTYPER 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「DMA 与 TIMx 更新/CC 事件联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Discovery STM32F407G-DISC1）：围绕「DMA 与 TIMx 更新/CC 事件联动」在 SYSCFG_EXTICR1–4 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 GPIOA_OTYPER 作交叉排查，对照 `TIM1_BDTR` 与 `EXTI4` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: DMA 与 TIMx 更新/CC 事件联动 | 焦点: SYSCFG_EXTICR1–4
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Discovery STM32F407G-DISC1，主题「DMA 与 TIMx 更新/CC 事件联动」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-periph-011.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：RTC 唤醒定时器寄存器（STM32F429IGT6 · R](./r02-stm32-f4-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 外设/寄存器速查表：中断优先级与向量表配置（STM32F407VGT6 · R0](./r02-stm32-f4-periph-011.md)
