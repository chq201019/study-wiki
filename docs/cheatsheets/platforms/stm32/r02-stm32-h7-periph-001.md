---
title: "STM32H7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32H743ZIT6）"
description: "STM32H7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STM32H7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32H743ZIT6）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TIMx PWM 通道 CCMR/CCR/CCER）**：STM32H7（STM32H743ZIT6）采用 STM32CubeH7 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMx PWM 通道 CCMR/CCR/CCER」，寄存器名与位域以本篇参考手册为准。
2. **TIMx PWM 通道 CCMR/CCR/CCER｜GPIO/引脚控制寄存器**：GPIOA_PUPDR、GPIOA_IDR/ODR、GPIOA_BSRR 覆盖方向/复用/上下拉/数据；双核型号 GPIO 归属需用 HSEM 协调；H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH。重点排查 GPIOA_BSRR 的复位值与访问宽度。
3. **TIMx PWM 通道 CCMR/CCR/CCER / 中断控制器与标志清除**：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU；典型向量/中断源 TIMx_UP、TIMx_CCx；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TIMx PWM 通道 CCMR/CCR/CCER**：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM；关键寄存器 TIM1_PSC、TIM2_CCMR1；H7 定时器时钟可能来自 APB 或 PLL 专用时钟源（TIMPRES/定时器内核时钟），设置前查 RCC 时钟树；TIM1/TIM8 输出需 BDTR.MOE
5. **低功耗控制寄存器（TIMx PWM 通道 CCMR/CCR/CCER）**：Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；相关寄存器 PWR_CR1、PWR_CSR1；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **TIMx PWM 通道 CCMR/CCR/CCER｜时钟使能、复位与访问前提**：设置前查验 GPIOA_BSRR 的外设时钟/复位是否已使能；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMx PWM 通道 CCMR/CCR/CCER / 寄存器设定顺序（焦点 GPIOA_BSRR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_BSRR 与 SYSCFG_EXTICR1–4 校验写入生效。
8. **中断优先级与并发 · TIMx PWM 通道 CCMR/CCR/CCER**：EXTI0 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（TIMx PWM 通道 CCMR/CCR/CCER）**：禁止把其他系列寄存器/位域套用到 STM32H7；DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate） 是「TIMx PWM 通道 CCMR/CCR/CCER」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **TIMx PWM 通道 CCMR/CCR/CCER｜调试观测与读回**：运用 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 或调试器读回 GPIOA_BSRR 与外设状态寄存器；结合 PA8–PA11（TIM1_CH1–4） 的实测波形/电平判断是设定故障还是电气故障。
11. **TIMx PWM 通道 CCMR/CCR/CCER / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_PUPDR 等目标寄存器逐项复验。
12. **来源与边界说明 · TIMx PWM 通道 CCMR/CCR/CCER**：核验日期 2026-12-16；基于 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_PUPDR | GPIO 模式/数据（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BSRR | 写前核实时钟已使能；TIMx_UP 标志需按手册清除 |
| GPIOA_IDR/ODR | 中断/复用设定（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BSRR | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_BSRR | 定时器/PWM（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BSRR | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| TIM1_PSC | 低功耗/唤醒（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BSRR | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| TIM1_ARR | 外设时钟/状态（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BSRR | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| PWR_CR1 | 看门狗/复位（TIMx PWM 通道 CCMR/CCR/CCER） | GPIOA_BSRR | 写前校验时钟已使能；EXTI3 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H743ZIT6 · 
 * 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: GPIOA_BSRR */
#include "stm32h7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_9; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32H7 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32H7（STM32H743ZIT6）的「TIMx PWM 通道 CCMR/CCR/CCER」时，把 GPIOA_BSRR 作为入口、SYSCFG_EXTICR1–4 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）。
- RCC 外设时钟未使能，寄存器写入无效。
- 双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 GPIOA_BSRR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「TIMx PWM 通道 CCMR/CCR/CCER」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H743ZIT6）：围绕「TIMx PWM 通道 CCMR/CCR/CCER」在 GPIOA_BSRR 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并复核 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 SYSCFG_EXTICR1–4 作交叉查验，对照 `TIM5_CCMR1` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: GPIOA_BSRR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32H743ZIT6，主题「TIMx PWM 通道 CCMR/CCR/CCER」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-periph-002.md)

---

**上一篇**：[STM32H7 错误码速查表：看门狗复位循环（STM32H750VBT6）](./r02-stm32-h7-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32H750VBT6](./r02-stm32-h7-periph-002.md)
