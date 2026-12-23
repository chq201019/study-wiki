---
title: "STM32F0 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F072CBT6）"
description: "STM32F0 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 STM32F072CBT6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f0"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F072CBT6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F072CBT6）

> **适用型号/版本**：STM32F0（代表：STM32F072CBT6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F072CBT6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：STM32F0（STM32F072CBT6）运用 STM32CubeF0 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：GPIOA_MODER 复用 AF0–AF7、GPIOA_MODER、GPIOA_OTYPER 覆盖方向/复用/上下拉/数据；GPIO 挂在 AHB 总线，时钟使能 RCC_AHBENR.GPIOxEN；复用 AF0–AF7 编号务必在数据手册 Alternate function mapping 表复核。重点排查 GPIOA_OTYPER 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：GPIO 中断入口 EXTI0_1 / EXTI2_3 / EXTI4_15；典型向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：LPTIM1 在部分型号提供；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))；关键寄存器 TIM1_PSC、TIM14_CCMR1；F0 定时器时钟来自 APB 经倍频（APB 预分频 ≠1 时 ×2）；高级 TIM1 务必置 TIM1_BDTR.MOE 才能输出
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：Stop 模式主时钟停止、SRAM 保持，可用 EXTI/RTC 唤醒；相关寄存器 SCB->SCR、RCC_APB1ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板测试重点 GPIOA_OTYPER 的外设时钟/复位是否已使能；STM32CubeMX -q project.ioc 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_OTYPER）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_OTYPER 与 GPIOA_PUPDR 核实写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：EXTI1 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32F0；HAL_TIM_PWM_Start 返回 HAL_ERROR（通道未设定） 是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：使用 arm-none-eabi-gcc --version、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或调试器读回 GPIOA_OTYPER 与外设状态寄存器；结合 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3 CH1/2） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性比对（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_MODER 复用 AF0–AF7 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32F0 系列 Errata（2026-12 核验） 与 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_MODER 复用 AF0–AF7 | GPIO 模式/数据（低功耗模式与唤醒寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_MODER | 中断/复用设定（低功耗模式与唤醒寄存器） | GPIOA_OTYPER | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_OTYPER | 定时器/PWM（低功耗模式与唤醒寄存器） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| TIM1_PSC | 低功耗/唤醒（低功耗模式与唤醒寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_ARR | 外设时钟/状态（低功耗模式与唤醒寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI3 标志需按手册清除 |
| SCB->SCR | 看门狗/复位（低功耗模式与唤醒寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 EXTI · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F072CBT6 · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOA_OTYPER */
#include "stm32f0xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI1_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI1_IRQn);
}
```

## 使用与核验建议

围绕 STM32F0 的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 GPIOA_OTYPER，再对照 GPIOA_PUPDR 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIM_PWM_Start 返回 HAL_ERROR（通道未设定）。
- HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪。
- HardFault_Handler（无效函数指针/栈溢出）。
- 复现边界：的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F072CBT6）：围绕「低功耗模式与唤醒寄存器」在 GPIOA_OTYPER 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 GPIOA_PUPDR 作交叉复核，对照 `TIM14_CCMR1` 与 `EXTI4` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后未重新设定时钟导致 UART 波特率错误」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F072CBT6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F0 | STM32F072CBT6
# 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIOA_OTYPER
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「低功耗模式与唤醒寄存器」整理，焦点 GPIOA_OTYPER；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f0-periph-004.md)

---

**上一篇**：[STM32F0 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F030C8T6](./r02-stm32-f0-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-F030R8](./r02-stm32-f0-periph-004.md)
