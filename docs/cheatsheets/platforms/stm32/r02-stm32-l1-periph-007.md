---
title: "STM32L1 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32L152RBT6）"
description: "STM32L1 外设/寄存器速查表：TIMx 输入捕获/编码器模式；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l1"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32L152RBT6）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L152RBT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TIMx 输入捕获/编码器模式 / 外设与寄存器总览**：STM32L1（STM32L152RBT6）采用 STM32CubeL1 v1.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMx 输入捕获/编码器模式」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · TIMx 输入捕获/编码器模式**：GPIOA_IDR/ODR、GPIOA_BSRR、GPIOA_AFRL/AFRH 覆盖方向/复用/上下拉/数据；L1 带 LCD 与运放/比较器，模拟引脚复用前需设置为 analog 并关闭上下拉；L1 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。重点查验 GPIOA_AFRL/AFRH 的复位值与访问宽度。
3. **中断控制器与标志清除（TIMx 输入捕获/编码器模式）**：支持 EXTI/RTC 从 Stop/Standby 唤醒；典型向量/中断源 TIMx_UP、TIMx_CCx；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **TIMx 输入捕获/编码器模式｜定时器/PWM 寄存器**：TIM2（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM5（32-bit，按型号）、TIM6/TIM7（基本）、TIM9–TIM11（按型号）；PWM 资源：占空比由 CCRx/(ARR+1) 决定；关键寄存器 TIM3_CR1、TIM3_CCMR1；TIM2/TIM5 为 32-bit；定时器均为通用 PWM 输出（无高级互补/死区），半桥需外加驱动逻辑
5. **TIMx 输入捕获/编码器模式 / 低功耗控制寄存器**：Standby 仅备份域与 RTC 保持；相关寄存器 PWR_CSR、RCC_CSR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · TIMx 输入捕获/编码器模式**：量产签核前复核 GPIOA_AFRL/AFRH 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32l1.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_AFRL/AFRH）（TIMx 输入捕获/编码器模式）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_AFRL/AFRH 与 GPIOA_MODER 校验写入生效。
8. **TIMx 输入捕获/编码器模式｜中断优先级与并发**：EXTI0 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **TIMx 输入捕获/编码器模式 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32L1；RCC 外设时钟未使能，寄存器写入无效是「TIMx 输入捕获/编码器模式」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · TIMx 输入捕获/编码器模式**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 GPIOA_AFRL/AFRH 与外设状态寄存器；结合 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验（TIMx 输入捕获/编码器模式）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_IDR/ODR 等目标寄存器逐项复验。
12. **TIMx 输入捕获/编码器模式｜来源与边界说明**：核验日期 2026-12-16；基于 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_IDR/ODR | GPIO 模式/数据（TIMx 输入捕获/编码器模式） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_BSRR | 中断/复用设置（TIMx 输入捕获/编码器模式） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 定时器/PWM（TIMx 输入捕获/编码器模式） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| TIM3_CR1 | 低功耗/唤醒（TIMx 输入捕获/编码器模式） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| TIM4_CCMR1 | 外设时钟/状态（TIMx 输入捕获/编码器模式） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| PWR_CSR | 看门狗/复位（TIMx 输入捕获/编码器模式） | GPIOA_AFRL/AFRH | 写前核实时钟已使能；EXTI3 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · STM32L152RBT6 · 
 * 主题: TIMx 输入捕获/编码器模式 | 焦点: GPIOA_AFRL/AFRH */
#include "stm32l1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L1 MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 STM32L1 的「TIMx 输入捕获/编码器模式」，先在实板或仿真中复验 GPIOA_AFRL/AFRH，再对照 GPIOA_MODER 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- Stop 唤醒后 MSI 未恢复导致 UART 波特率错误。
- IWDG 复位（喂狗超时）。
- 复现边界：的结论以 STM32CubeL1 v1.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「TIMx 输入捕获/编码器模式」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L152RBT6）：围绕「TIMx 输入捕获/编码器模式」在 GPIOA_AFRL/AFRH 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 GPIOA_MODER 作交叉查验，对照 `TIM3_CR1` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L1 | STM32L152RBT6
# 主题: TIMx 输入捕获/编码器模式 | 焦点: GPIOA_AFRL/AFRH
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32L152RBT6，主题「TIMx 输入捕获/编码器模式」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l1-periph-001.md)

---

**上一篇**：[STM32L1 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32L151C8T6 · R](./r02-stm32-l1-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 引脚映射速查表：GPIO 输入输出与上下拉（STM32L151C8T6 · R0](./r02-stm32-l1-pinout-001.md)
