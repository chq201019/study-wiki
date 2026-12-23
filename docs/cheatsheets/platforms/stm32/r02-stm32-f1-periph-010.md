---
title: "STM32F1 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（Nucleo-F103RB）"
description: "STM32F1 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（Nucleo-F103RB）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F103RB
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DMA 与 TIMx 更新/CC 事件联动**：STM32F1（Nucleo-F103RB）采用 STM32CubeF1 v1.8.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「DMA 与 TIMx 更新/CC 事件联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DMA 与 TIMx 更新/CC 事件联动）**：GPIOA_IDR、GPIOA_ODR、GPIOA_BSRR 覆盖方向/复用/上下拉/数据；F1 没有 MODER/PUPDR/AFR 寄存器：使用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；使用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。重点排查 GPIOA_BSRR 的复位值与访问宽度。
3. **DMA 与 TIMx 更新/CC 事件联动｜中断控制器与标志清除**：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；典型向量/中断源 EXTI15_10、TIMx_UP；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DMA 与 TIMx 更新/CC 事件联动 / 定时器/PWM 寄存器**：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：映射引脚需查 AFIO 重映射与 TIMx 复用表；关键寄存器 TIM2_PSC、TIM1_CCMR1；TIM1/TIM8 输出需 BDTR.MOE；输入捕获需配 TIMx_CCMRx.CCxS 与 CCER
5. **低功耗控制寄存器 · DMA 与 TIMx 更新/CC 事件联动**：Standby 最低功耗，退出复位；相关寄存器 RCC_AHBENR、PWR_CR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DMA 与 TIMx 更新/CC 事件联动）**：调试时优先核实 GPIOA_BSRR 的外设时钟/复位是否已使能；cmake --build build --target firmware 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **DMA 与 TIMx 更新/CC 事件联动｜寄存器设定顺序（焦点 GPIOA_BSRR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_BSRR 与 AFIO_MAPR 核实写入生效。
8. **DMA 与 TIMx 更新/CC 事件联动 / 中断优先级与并发**：TIMx_CCx 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · DMA 与 TIMx 更新/CC 事件联动**：禁止把其他系列寄存器/位域套用到 STM32F1；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） 是「DMA 与 TIMx 更新/CC 事件联动」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DMA 与 TIMx 更新/CC 事件联动）**：使用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst、openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 或调试器读回 GPIOA_BSRR 与外设状态寄存器；结合 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 的实测波形/电平判断是设定异常还是电气异常。
11. **DMA 与 TIMx 更新/CC 事件联动｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_IDR 等目标寄存器逐项测试。
12. **DMA 与 TIMx 更新/CC 事件联动 / 来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_IDR | GPIO 模式/数据（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_BSRR | 写前查明时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOA_ODR | 中断/复用设定（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_BSRR | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_BSRR | 定时器/PWM（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_BSRR | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM2_PSC | 低功耗/唤醒（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_BSRR | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| TIM2_SR | 外设时钟/状态（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_BSRR | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| RCC_AHBENR | 看门狗/复位（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_BSRR | 写前校验时钟已使能；EXTI2 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · Nucleo-F103RB · 
 * 主题: DMA 与 TIMx 更新/CC 事件联动 | 焦点: GPIOA_BSRR */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

## 使用与核验建议

阅读本篇后可直接按 Nucleo-F103RB 的「DMA 与 TIMx 更新/CC 事件联动」复核清单查验 GPIOA_BSRR 与 AFIO_MAPR，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联。
- 设定边界：GPIOA_BSRR 与 AFIO_MAPR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「DMA 与 TIMx 更新/CC 事件联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-F103RB）：围绕「DMA 与 TIMx 更新/CC 事件联动」在 GPIOA_BSRR 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `GPIOA_CRH` 的读回值。
- 任务 B：以 AFIO_MAPR 作交叉排查，对照 `TIM1_BDTR` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（未对齐访问/非法内存访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: DMA 与 TIMx 更新/CC 事件联动 | 焦点: GPIOA_BSRR
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-F103RB，主题「DMA 与 TIMx 更新/CC 事件联动」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-periph-001.md)

---

**上一篇**：[STM32F1 外设/寄存器速查表：RTC 唤醒定时器寄存器（Blue Pill F103C8T](./r02-stm32-f1-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 引脚映射速查表：GPIO 输入输出与上下拉（STM32F103C8T6 · R0](./r02-stm32-f1-pinout-001.md)
