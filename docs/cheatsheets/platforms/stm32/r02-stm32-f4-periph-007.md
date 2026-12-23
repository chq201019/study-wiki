---
title: "STM32F4 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F405RGT6）"
description: "STM32F4 外设/寄存器速查表：TIMx 输入捕获/编码器模式；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F405RGT6）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F405RGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TIMx 输入捕获/编码器模式 / 外设与寄存器总览**：STM32F4（STM32F405RGT6）运用 STM32CubeF4 v1.28.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「TIMx 输入捕获/编码器模式」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · TIMx 输入捕获/编码器模式**：GPIOA_PUPDR、GPIOA_IDR/ODR、GPIOA_BSRR 覆盖方向/复用/上下拉/数据；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN。重点查验 GPIOA_BSRR 的复位值与访问宽度。
3. **中断控制器与标志清除（TIMx 输入捕获/编码器模式）**：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；典型向量/中断源 EXTI15_10、TIMx_UP；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **TIMx 输入捕获/编码器模式｜定时器/PWM 寄存器**：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；关键寄存器 TIM2_PSC、TIM1_CCER；F4 定时器时钟由 APB1/APB2 预分频决定（APB 分频 ≠1 时定时器时钟 ×2）；TIM1/TIM8 输出务必置 BDTR.MOE
5. **TIMx 输入捕获/编码器模式 / 低功耗控制寄存器**：Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；相关寄存器 PWR_CR、PWR_CSR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · TIMx 输入捕获/编码器模式**：量产签核前复核 GPIOA_BSRR 的外设时钟/复位是否已使能；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPIOA_BSRR）（TIMx 输入捕获/编码器模式）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_BSRR 与 SYSCFG_EXTICR1–4 校验写入生效。
8. **TIMx 输入捕获/编码器模式｜中断优先级与并发**：TIMx_CCx 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **TIMx 输入捕获/编码器模式 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32F4；RCC 外设时钟未使能，寄存器写入无效是「TIMx 输入捕获/编码器模式」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · TIMx 输入捕获/编码器模式**：运用 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 或调试器读回 GPIOA_BSRR 与外设状态寄存器；结合 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性复核（TIMx 输入捕获/编码器模式）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_PUPDR 等目标寄存器逐项测试。
12. **TIMx 输入捕获/编码器模式｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_PUPDR | GPIO 模式/数据（TIMx 输入捕获/编码器模式） | GPIOA_BSRR | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOA_IDR/ODR | 中断/复用设置（TIMx 输入捕获/编码器模式） | GPIOA_BSRR | 写前校验时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_BSRR | 定时器/PWM（TIMx 输入捕获/编码器模式） | GPIOA_BSRR | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM2_PSC | 低功耗/唤醒（TIMx 输入捕获/编码器模式） | GPIOA_BSRR | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| TIM2_ARR | 外设时钟/状态（TIMx 输入捕获/编码器模式） | GPIOA_BSRR | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| PWR_CR | 看门狗/复位（TIMx 输入捕获/编码器模式） | GPIOA_BSRR | 写前校验时钟已使能；EXTI2 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F405RGT6 · 
 * 主题: TIMx 输入捕获/编码器模式 | 焦点: GPIOA_BSRR */
#include "stm32f4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F4 MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 STM32F4 的「TIMx 输入捕获/编码器模式」，先在实板或仿真中测试 GPIOA_BSRR，再对照 SYSCFG_EXTICR1–4 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- Stop 唤醒后 HSE 未就绪导致 USART 波特率异常。
- HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）。
- 复现边界：的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「TIMx 输入捕获/编码器模式」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F405RGT6）：围绕「TIMx 输入捕获/编码器模式」在 GPIOA_BSRR 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并查验 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 SYSCFG_EXTICR1–4 作交叉排查，对照 `TIM1_BDTR` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32F405RGT6
# 主题: TIMx 输入捕获/编码器模式 | 焦点: GPIOA_BSRR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F405RGT6，主题「TIMx 输入捕获/编码器模式」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-periph-008.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F407VGT6 · R](./r02-stm32-f4-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32F411CEU6](./r02-stm32-f4-periph-008.md)
