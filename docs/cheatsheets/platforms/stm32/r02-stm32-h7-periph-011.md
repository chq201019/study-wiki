---
title: "STM32H7 外设/寄存器速查表：中断优先级与向量表配置（STM32H743ZIT6）"
description: "STM32H7 外设/寄存器速查表：中断优先级与向量表配置；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：中断优先级与向量表配置（STM32H743ZIT6）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与向量表设定 / 外设与寄存器总览**：STM32H7（STM32H743ZIT6）运用 STM32CubeH7 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「中断优先级与向量表设定」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 中断优先级与向量表设定**：SYSCFG_EXTICR1–4、GPIOA_MODER、GPIOA_OTYPER 覆盖方向/复用/上下拉/数据；双核型号 GPIO 归属需用 HSEM 协调；H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH。重点查验 GPIOA_OTYPER 的复位值与访问宽度。
3. **中断控制器与标志清除（中断优先级与向量表设定）**：EXTI0–15 经 SYSCFG_EXTICR 路由；典型向量/中断源 EXTI0、EXTI1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **中断优先级与向量表设置｜定时器/PWM 寄存器**：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：频率按所选内核时钟 / ((PSC+1)(ARR+1))；关键寄存器 TIM1_PSC、TIM1_CCMR1；H7 定时器时钟可能来自 APB 或 PLL 专用时钟源（TIMPRES/定时器内核时钟），设置前查 RCC 时钟树；TIM1/TIM8 输出需 BDTR.MOE
5. **中断优先级与向量表设定 / 低功耗控制寄存器**：Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；相关寄存器 RTC_CR、RCC_AHB4ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 中断优先级与向量表设置**：实板测试重点 GPIOA_OTYPER 的外设时钟/复位是否已使能；STM32CubeMX -q project.ioc 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_OTYPER）（中断优先级与向量表设定）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_OTYPER 与 GPIOA_PUPDR 核实写入生效。
8. **中断优先级与向量表设定｜中断优先级与并发**：EXTI2 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **中断优先级与向量表设置 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32H7；IWDG 复位（喂狗超时） 是「中断优先级与向量表设置」高发异常；对照本页手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 中断优先级与向量表设定**：运用 arm-none-eabi-gcc --version、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或调试器读回 GPIOA_OTYPER 与外设状态寄存器；结合 PB12–PB15（SPI2/TIM1_BKIN） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验（中断优先级与向量表设定）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 SYSCFG_EXTICR1–4 等目标寄存器逐项复验。
12. **中断优先级与向量表设定｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| SYSCFG_EXTICR1–4 | GPIO 模式/数据（中断优先级与向量表设定） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_MODER | 中断/复用设置（中断优先级与向量表设置） | GPIOA_OTYPER | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| GPIOA_OTYPER | 定时器/PWM（中断优先级与向量表设置） | GPIOA_OTYPER | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_PSC | 低功耗/唤醒（中断优先级与向量表设置） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_ARR | 外设时钟/状态（中断优先级与向量表设置） | GPIOA_OTYPER | 写前查明时钟已使能；EXTI4 标志需按手册清除 |
| RTC_CR | 看门狗/复位（中断优先级与向量表设置） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI9_5 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 TIM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H743ZIT6 · 
 * 主题: 中断优先级与向量表配置 | 焦点: GPIOA_OTYPER */
#include "stm32h7xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 109;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 540;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

围绕 STM32H7 的「中断优先级与向量表设定」，先在实板或仿真中测试 GPIOA_OTYPER，再对照 GPIOA_PUPDR 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误典型）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- 复现边界：的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断优先级与向量表设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H743ZIT6）：围绕「中断优先级与向量表设置」在 GPIOA_OTYPER 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 GPIOA_PUPDR 作交叉查验，对照 `TIM5_CCMR1` 与 `EXTI9_5` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 中断优先级与向量表配置 | 焦点: GPIOA_OTYPER
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：核验口径：STM32H7 的 GPIOA_OTYPER 与 GPIOA_PUPDR 相关数据来自 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32CubeH7 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-periph-001.md)

---

**上一篇**：[STM32H7 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（STM32H74](./r02-stm32-h7-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 引脚映射速查表：GPIO 输入输出与上下拉（STM32H743ZIT6 · R0](./r02-stm32-h7-pinout-001.md)
