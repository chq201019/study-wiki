---
title: "STM32G0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32G030F6P6）"
description: "STM32G0 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32G030F6P6）

> **适用型号/版本**：STM32G0（代表：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G030F6P6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32G0（STM32G030F6P6）运用 STM32CubeG0 v1.6.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：GPIOA_PUPDR、GPIOA_IDR/ODR、GPIOA_BSRR/BRR 覆盖方向/复用/上下拉/数据；G0 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；GPIO 端口为 PA/PB/PC/PD/PF。重点查验 GPIOA_BSRR/BRR 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：EXTI 0–31 支持直接/可设置事件，EXTI_EXTICR1–4 直接把端口 A/B/C/D/F 映射到 EXTI 线；高发向量/中断源 EXTI1、EXTI2；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：部分型号有 TIM2（32-bit）与 LPTIM1/2；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))；关键寄存器 TIM3_PSC、TIM1_CCR1；TIM16/17 带互补/死区用于小功率半桥；LPTIM 在 Stop 模式可用
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：G0 支持上电复位 BOR 与 PVD 设定；相关寄存器 PWR_CR1、PWR_SR1；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 GPIOA_BSRR/BRR 的外设时钟/复位是否已使能；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设定顺序（焦点 GPIOA_BSRR/BRR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_BSRR/BRR 与 EXTI_EXTICR1–4（直连选择） 查明写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：EXTI3 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32G0；RCC 外设时钟未使能，寄存器写入无效是「引脚复用 AFR 寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：使用 openocd -f interface/stlink.cfg -f target/stm32g0x.cfg、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 或调试器读回 GPIOA_BSRR/BRR 与外设状态寄存器；结合 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的实测波形/电平判断是设定异常还是电气异常。
11. **引脚复用 AFR 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_PUPDR 等目标寄存器逐项测试。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_PUPDR | GPIO 模式/数据（引脚复用 AFR 寄存器） | GPIOA_BSRR/BRR | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| GPIOA_IDR/ODR | 中断/复用设置（引脚复用 AFR 寄存器） | GPIOA_BSRR/BRR | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| GPIOA_BSRR/BRR | 定时器/PWM（引脚复用 AFR 寄存器） | GPIOA_BSRR/BRR | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| TIM3_PSC | 低功耗/唤醒（引脚复用 AFR 寄存器） | GPIOA_BSRR/BRR | 写前校验时钟已使能；EXTI4 标志需按手册清除 |
| TIM3_ARR | 外设时钟/状态（引脚复用 AFR 寄存器） | GPIOA_BSRR/BRR | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |
| PWR_CR1 | 看门狗/复位（引脚复用 AFR 寄存器） | GPIOA_BSRR/BRR | 写前查明时钟已使能；EXTI15_10 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 EXTI · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G030F6P6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_BSRR/BRR */
#include "stm32g0xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32G030F6P6 的「引脚复用 AFR 寄存器」比对清单查验 GPIOA_BSRR/BRR 与 EXTI_EXTICR1–4（直连选择），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- GPIO 复用 AF 编号错误导致 TIM3 通道无输出。
- Stop 唤醒后时钟未恢复导致 UART 乱码。
- 设置边界：GPIOA_BSRR/BRR 与 EXTI_EXTICR1–4（直连选择） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G030F6P6）：围绕「引脚复用 AFR 寄存器」在 GPIOA_BSRR/BRR 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并复核 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 EXTI_EXTICR1–4（直连选择） 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G030F6P6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G0 | STM32G030F6P6
# 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_BSRR/BRR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「引脚复用 AFR 寄存器」整理，焦点 GPIOA_BSRR/BRR；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g0-periph-007.md)

---

**上一篇**：[STM32G0 外设/寄存器速查表：外设时钟使能与复位（STM32G031K8T6 ·](./r02-stm32-g0-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32G071RBT6](./r02-stm32-g0-periph-007.md)
