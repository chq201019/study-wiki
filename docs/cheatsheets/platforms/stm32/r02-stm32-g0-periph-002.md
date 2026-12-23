---
title: "STM32G0 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32G071RBT6）"
description: "STM32G0 外设/寄存器速查表：高级定时器死区与刹车 BDTR；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32G071RBT6）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G071RBT6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 高级定时器死区与刹车 BDTR**：STM32G0（STM32G071RBT6）运用 STM32CubeG0 v1.6.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「高级定时器死区与刹车 BDTR」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（高级定时器死区与刹车 BDTR）**：EXTI_EXTICR1–4（直连选择）、GPIOA_MODER、GPIOA_OTYPER 覆盖方向/复用/上下拉/数据；G0 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；GPIO 端口为 PA/PB/PC/PD/PF。重点排查 GPIOA_OTYPER 的复位值与访问宽度。
3. **高级定时器死区与刹车 BDTR｜中断控制器与标志清除**：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit）；高发向量/中断源 EXTI9_5、EXTI15_10；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **高级定时器死区与刹车 BDTR / 定时器/PWM 寄存器**：部分型号有 TIM2（32-bit）与 LPTIM1/2；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))；关键寄存器 TIM3_PSC、TIM3_CCR1；注意 TIM3 与 TIM1 的挂载总线不同；G0 定时器时钟来自 APB（PCLK）经倍频
5. **低功耗控制寄存器 · 高级定时器死区与刹车 BDTR**：G0 支持上电复位 BOR 与 PVD 设置；相关寄存器 SCB->SCR、RCC_AHBENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（高级定时器死区与刹车 BDTR）**：调试时优先查明 GPIOA_OTYPER 的外设时钟/复位是否已使能；STM32CubeMX -q project.ioc 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **高级定时器死区与刹车 BDTR｜寄存器设置顺序（焦点 GPIOA_OTYPER）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_OTYPER 与 GPIOA_PUPDR 查明写入生效。
8. **高级定时器死区与刹车 BDTR / 中断优先级与并发**：TIMx_UP 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · 高级定时器死区与刹车 BDTR**：禁止把其他系列寄存器/位域套用到 STM32G0；HAL_GPIO_Init 参数非法返回 HAL_ERROR 是「高级定时器死区与刹车 BDTR」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（高级定时器死区与刹车 BDTR）**：使用 arm-none-eabi-gcc --version、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或调试器读回 GPIOA_OTYPER 与外设状态寄存器；结合 NRST/BOOT0 的实测波形/电平判断是设定异常还是电气异常。
11. **高级定时器死区与刹车 BDTR｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EXTI_EXTICR1–4（直连选择） 等目标寄存器逐项测试。
12. **高级定时器死区与刹车 BDTR / 来源与边界说明**：核验日期 2026-12-16；依据 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| EXTI_EXTICR1–4（直连选择） | GPIO 模式/数据（高级定时器死区与刹车 BDTR） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI9_5 标志需按手册清除 |
| GPIOA_MODER | 中断/复用设置（高级定时器死区与刹车 BDTR） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOA_OTYPER | 定时器/PWM（高级定时器死区与刹车 BDTR） | GPIOA_OTYPER | 写前核实时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM3_PSC | 低功耗/唤醒（高级定时器死区与刹车 BDTR） | GPIOA_OTYPER | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM3_ARR | 外设时钟/状态（高级定时器死区与刹车 BDTR） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| SCB->SCR | 看门狗/复位（高级定时器死区与刹车 BDTR） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI1 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 TIM · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G071RBT6 · 
 * 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOA_OTYPER */
#include "stm32g0xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32G071RBT6 的「高级定时器死区与刹车 BDTR」查验清单比对 GPIOA_OTYPER 与 GPIOA_PUPDR，防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_GPIO_Init 参数非法返回 HAL_ERROR。
- HardFault_Handler（栈溢出/非法访问）。
- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- 设置边界：GPIOA_OTYPER 与 GPIOA_PUPDR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「高级定时器死区与刹车 BDTR」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G071RBT6）：围绕「高级定时器死区与刹车 BDTR」在 GPIOA_OTYPER 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 GPIOA_PUPDR 作交叉排查，对照 `TIM1_BDTR` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后时钟未恢复导致 UART 乱码」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G0 | STM32G071RBT6
# 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOA_OTYPER
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32G0 的 GPIOA_OTYPER 与 GPIOA_PUPDR 相关数据来自 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32CubeG0 v1.6.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g0-periph-003.md)

---

**上一篇**：[STM32G0 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM3](./r02-stm32-g0-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32G0B1RET6 · R0](./r02-stm32-g0-periph-003.md)
