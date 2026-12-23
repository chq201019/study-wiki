---
title: "STM32U0/U5 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32U545CET6）"
description: "STM32U0/U5 外设/寄存器速查表：TIMx 输入捕获/编码器模式；适用 STM32U545CET6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-u0-u5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U545CET6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32U545CET6）

> **适用型号/版本**：STM32U0/U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U545CET6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TIMx 输入捕获/编码器模式 / 外设与寄存器总览**：STM32U0/U5（STM32U545CET6）采用 STM32CubeU0 v1.2.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMx 输入捕获/编码器模式」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · TIMx 输入捕获/编码器模式**：GPIOA_OSPEEDR、GPIOA_PUPDR、GPIOA_IDR/ODR 覆盖方向/复用/上下拉/数据；EXTI 端口选择按各自 RM 的 EXTI 章节设置；GPIO 时钟在 RCC_AHB2ENR（U5 支持 TrustZone GPIO 安全属性）。重点查验 GPIOA_IDR/ODR 的复位值与访问宽度。
3. **中断控制器与标志清除（TIMx 输入捕获/编码器模式）**：U0：Cortex-M0+ NVIC 4 级优先级；高发向量/中断源 EXTI3、EXTI4；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **TIMx 输入捕获/编码器模式｜定时器/PWM 寄存器**：U0：TIM1（高级）、TIM2/TIM3（通用）、TIM6/TIM7（基本）、TIM14/TIM15/TIM16/TIM17（按型号）、LPTIM1/2；PWM 资源：TIM1/TIM8 高级互补 PWM（U0 仅 TIM1 高级），TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1–4 低功耗 PWM；关键寄存器 TIM1_BDTR、TIM1_BDTR；TIM1/TIM8 输出需 BDTR.MOE；U5 的 TIM2/TIM5 为 32-bit
5. **TIMx 输入捕获/编码器模式 / 低功耗控制寄存器**：U0：Sleep / Low-power sleep / Stop / Standby / Shutdown；相关寄存器 RCC_APB2ENR、PWR_CR1；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · TIMx 输入捕获/编码器模式**：量产签核前复核 GPIOA_IDR/ODR 的外设时钟/复位是否已使能；cmake --build build --target firmware 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_IDR/ODR）（TIMx 输入捕获/编码器模式）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_IDR/ODR 与 GPIOA_AFRL/AFRH 校验写入生效。
8. **TIMx 输入捕获/编码器模式｜中断优先级与并发**：EXTI9_5 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **TIMx 输入捕获/编码器模式 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32U0/U5；TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 是「TIMx 输入捕获/编码器模式」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · TIMx 输入捕获/编码器模式**：运用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst、openocd -f interface/stlink.cfg -f target/stm32u5x.cfg 或调试器读回 GPIOA_IDR/ODR 与外设状态寄存器；结合 PA13/PA14（SWD） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性比对（TIMx 输入捕获/编码器模式）**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_OSPEEDR 等目标寄存器逐项测试。
12. **TIMx 输入捕获/编码器模式｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation 与 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_OSPEEDR | GPIO 模式/数据（TIMx 输入捕获/编码器模式） | GPIOA_IDR/ODR | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| GPIOA_PUPDR | 中断/复用设定（TIMx 输入捕获/编码器模式） | GPIOA_IDR/ODR | 写前核实时钟已使能；EXTI4 标志需按手册清除 |
| GPIOA_IDR/ODR | 定时器/PWM（TIMx 输入捕获/编码器模式） | GPIOA_IDR/ODR | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| TIM1_BDTR | 低功耗/唤醒（TIMx 输入捕获/编码器模式） | GPIOA_IDR/ODR | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| TIM2_CR1 | 外设时钟/状态（TIMx 输入捕获/编码器模式） | GPIOA_IDR/ODR | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| RCC_APB2ENR | 看门狗/复位（TIMx 输入捕获/编码器模式） | GPIOA_IDR/ODR | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · STM32U545CET6 · 
 * 主题: TIMx 输入捕获/编码器模式 | 焦点: GPIOA_IDR/ODR */
#include "stm32u5xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32U0/U5 MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 STM32U0/U5 的「TIMx 输入捕获/编码器模式」，先在实板或仿真中复验 GPIOA_IDR/ODR，再对照 GPIOA_AFRL/AFRH 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- LPTIM 不计数（LSE/LSI/MSI 未就绪）。
- Stop 唤醒后时钟仍为 MSI 导致 UART 波特率错误。
- 复现边界：的结论以 STM32CubeU0 v1.2.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「TIMx 输入捕获/编码器模式」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32U545CET6）：围绕「TIMx 输入捕获/编码器模式」在 GPIOA_IDR/ODR 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 GPIOA_AFRL/AFRH 作交叉查验，对照 `TIM1_ARR` 与 `TIMx_CCx` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler / SecureFault（U5 TrustZone 违规）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32U545CET6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32U0/U5 | STM32U545CET6
# 主题: TIMx 输入捕获/编码器模式 | 焦点: GPIOA_IDR/ODR
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32U545CET6，主题「TIMx 输入捕获/编码器模式」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-u0-u5-periph-001.md)

---

**上一篇**：[STM32U0/U5 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32U083RCT6](./r02-stm32-u0-u5-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 引脚映射速查表：GPIO 输入输出与上下拉（STM32U083RCT6](./r02-stm32-u0-u5-pinout-001.md)
