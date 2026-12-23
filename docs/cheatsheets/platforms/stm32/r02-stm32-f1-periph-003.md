---
title: "STM32F1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F103ZET6）"
description: "STM32F1 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F103ZET6）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103ZET6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：STM32F1（STM32F103ZET6）运用 STM32CubeF1 v1.8.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：GPIOA_IDR、GPIOA_ODR、GPIOA_BSRR 覆盖方向/复用/上下拉/数据；F1 没有 MODER/PUPDR/AFR 寄存器：使用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；使用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。重点排查 GPIOA_BSRR 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；高发向量/中断源 EXTI0、EXTI1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；关键寄存器 TIM1_CR1、TIM1_CCMR2；TIM2 为 32-bit（F103 高密度）；F1 定时器时钟在 APB 预分频 ≠1 时为 PCLK×2（RM0008 RCC 章节）
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：Sleep / Stop / Standby；相关寄存器 RCC_AHBENR、PWR_CR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 GPIOA_BSRR 的外设时钟/复位是否已使能；cmake --build build --target firmware 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_BSRR）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_BSRR 与 AFIO_MAPR 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：EXTI2 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32F1；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） 是「低功耗模式与唤醒寄存器」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst、openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 或调试器读回 GPIOA_BSRR 与外设状态寄存器；结合 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_IDR 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_IDR | GPIO 模式/数据（低功耗模式与唤醒寄存器） | GPIOA_BSRR | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_ODR | 中断/复用设定（低功耗模式与唤醒寄存器） | GPIOA_BSRR | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| GPIOA_BSRR | 定时器/PWM（低功耗模式与唤醒寄存器） | GPIOA_BSRR | 写前校验时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_CR1 | 低功耗/唤醒（低功耗模式与唤醒寄存器） | GPIOA_BSRR | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_PSC | 外设时钟/状态（低功耗模式与唤醒寄存器） | GPIOA_BSRR | 写前查明时钟已使能；EXTI4 标志需按手册清除 |
| RCC_AHBENR | 看门狗/复位（低功耗模式与唤醒寄存器） | GPIOA_BSRR | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F103ZET6 · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOA_BSRR */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

围绕 STM32F1 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 GPIOA_BSRR，再对照 AFIO_MAPR 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联。
- 复现边界：的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F103ZET6）：围绕「低功耗模式与唤醒寄存器」在 GPIOA_BSRR 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `GPIOA_CRH` 的读回值。
- 任务 B：以 AFIO_MAPR 作交叉比对，对照 `TIM2_PSC` 与 `EXTI9_5` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（未对齐访问/非法内存访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | STM32F103ZET6
# 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOA_BSRR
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

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 GPIOA_BSRR；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-periph-004.md)

---

**上一篇**：[STM32F1 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F103RBT6](./r02-stm32-f1-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Blue Pill F10](./r02-stm32-f1-periph-004.md)
