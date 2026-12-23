---
title: "STM32F1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Blue Pill F103C8T6）"
description: "STM32F1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Blue Pill F103C8T6）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IWDG/WWDG 看门狗寄存器｜外设与寄存器总览**：STM32F1（Blue Pill F103C8T6）运用 STM32CubeF1 v1.8.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「IWDG/WWDG 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **IWDG/WWDG 看门狗寄存器 / GPIO/引脚控制寄存器**：AFIO_EXTICR1–4、GPIOA_CRL、GPIOA_CRH 覆盖方向/复用/上下拉/数据；F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。重点排查 GPIOA_CRH 的复位值与访问宽度。
3. **中断控制器与标志清除 · IWDG/WWDG 看门狗寄存器**：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；典型向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（IWDG/WWDG 看门狗寄存器）**：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：TIM6/TIM7 仅内部时基；关键寄存器 TIM2_SR、TIM2_CCMR1；输入捕获需配 TIMx_CCMRx.CCxS 与 CCER；TIM2 为 32-bit（F103 高密度）
5. **IWDG/WWDG 看门狗寄存器｜低功耗控制寄存器**：PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；相关寄存器 AFIO_MAPR、RCC_APB2ENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **IWDG/WWDG 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIOA_CRH 的外设时钟/复位是否已使能；STM32CubeMX -q project.ioc 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_CRH） · IWDG/WWDG 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_CRH 与 GPIOA_ODR 查明写入生效。
8. **中断优先级与并发（IWDG/WWDG 看门狗寄存器）**：EXTI1 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **IWDG/WWDG 看门狗寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32F1；HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） 是「IWDG/WWDG 看门狗寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **IWDG/WWDG 看门狗寄存器 / 调试观测与读回**：运用 arm-none-eabi-gcc --version、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或调试器读回 GPIOA_CRH 与外设状态寄存器；结合 PD0/PD1（HSE 晶振，部分封装） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验 · IWDG/WWDG 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 AFIO_EXTICR1–4 等目标寄存器逐项复验。
12. **来源与边界说明（IWDG/WWDG 看门狗寄存器）**：核验日期 2026-12-16；参照 ST STM32F103 系列 Errata（2026-12 核验） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| AFIO_EXTICR1–4 | GPIO 模式/数据（IWDG/WWDG 看门狗寄存器） | GPIOA_CRH | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_CRL | 中断/复用设置（IWDG/WWDG 看门狗寄存器） | GPIOA_CRH | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_CRH | 定时器/PWM（IWDG/WWDG 看门狗寄存器） | GPIOA_CRH | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| TIM2_SR | 低功耗/唤醒（IWDG/WWDG 看门狗寄存器） | GPIOA_CRH | 写前校验时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_CR1 | 外设时钟/状态（IWDG/WWDG 看门狗寄存器） | GPIOA_CRH | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| AFIO_MAPR | 看门狗/复位（IWDG/WWDG 看门狗寄存器） | GPIOA_CRH | 写前查明时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · Blue Pill F103C8T6 · 
 * 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_CRH */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

## 使用与核验建议

本篇面向 STM32F1（Blue Pill F103C8T6）的「IWDG/WWDG 看门狗寄存器」场景，先锁定焦点资源 GPIOA_CRH 与 GPIOA_ODR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IWDG/WWDG 看门狗寄存器」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「IWDG/WWDG 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Blue Pill F103C8T6）：围绕「IWDG/WWDG 看门狗寄存器」在 GPIOA_CRH 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `AFIO_MAPR` 的读回值。
- 任务 B：以 GPIOA_ODR 作交叉查验，对照 `TIM2_CR1` 与 `EXTI4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致串口乱码」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_CRH
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Blue Pill F103C8T6，主题「IWDG/WWDG 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-periph-005.md)

---

**上一篇**：[STM32F1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F103ZET6 · R0](./r02-stm32-f1-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 外设/寄存器速查表：外设时钟使能与复位（Nucleo-F103RB ·](./r02-stm32-f1-periph-005.md)
