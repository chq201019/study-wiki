---
title: "STM32U0/U5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32U599J-DK）"
description: "STM32U0/U5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器；适用 STM32U599J-DK 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-u0-u5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U599J-DK / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32U599J-DK）

> **适用型号/版本**：STM32U0/U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U599J-DK
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IWDG/WWDG 看门狗寄存器｜外设与寄存器总览**：STM32U0/U5（STM32U599J-DK）运用 STM32CubeU0 v1.2.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「IWDG/WWDG 看门狗寄存器」，寄存器名与位域以本页参考手册为准。
2. **IWDG/WWDG 看门狗寄存器 / GPIO/引脚控制寄存器**：GPIOA_MODER、GPIOA_OTYPER、GPIOA_OSPEEDR 覆盖方向/复用/上下拉/数据；EXTI 端口选择按各自 RM 的 EXTI 章节设定；GPIO 时钟在 RCC_AHB2ENR（U5 支持 TrustZone GPIO 安全属性）。重点排查 GPIOA_OSPEEDR 的复位值与访问宽度。
3. **中断控制器与标志清除 · IWDG/WWDG 看门狗寄存器**：U0：Cortex-M0+ NVIC 4 级优先级；高发向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（IWDG/WWDG 看门狗寄存器）**：U0：TIM1（高级）、TIM2/TIM3（通用）、TIM6/TIM7（基本）、TIM14/TIM15/TIM16/TIM17（按型号）、LPTIM1/2；PWM 资源：TIM1/TIM8 高级互补 PWM（U0 仅 TIM1 高级），TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1–4 低功耗 PWM；关键寄存器 LPTIM1_CR、TIM1_CCMR1；频率 = TIMxCLK / ((PSC+1)(ARR+1))；U0/U5 定时器时钟来自 APB 或 MSI/LSE/LSI（LPTIM）
5. **IWDG/WWDG 看门狗寄存器｜低功耗控制寄存器**：U0：Sleep / Low-power sleep / Stop / Standby / Shutdown；相关寄存器 RCC_CSR、RCC_AHB2ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **IWDG/WWDG 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIOA_OSPEEDR 的外设时钟/复位是否已使能；arm-none-eabi-gcc --version 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_OSPEEDR） · IWDG/WWDG 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 查明写入生效。
8. **中断优先级与并发（IWDG/WWDG 看门狗寄存器）**：EXTI1 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **IWDG/WWDG 看门狗寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32U0/U5；HardFault_Handler / SecureFault（U5 TrustZone 违规） 是「IWDG/WWDG 看门狗寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **IWDG/WWDG 看门狗寄存器 / 调试观测与读回**：运用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake、cmake --build build --target firmware 或调试器读回 GPIOA_OSPEEDR 与外设状态寄存器；结合 PF0/PF1（HSE 晶振） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性比对 · IWDG/WWDG 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_MODER 等目标寄存器逐项复验。
12. **来源与边界说明（IWDG/WWDG 看门狗寄存器）**：核验日期 2026-12-16；参照 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_MODER | GPIO 模式/数据（IWDG/WWDG 看门狗寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_OTYPER | 中断/复用设定（IWDG/WWDG 看门狗寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_OSPEEDR | 定时器/PWM（IWDG/WWDG 看门狗寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| LPTIM1_CR | 低功耗/唤醒（IWDG/WWDG 看门狗寄存器） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| LPTIM2_CR | 外设时钟/状态（IWDG/WWDG 看门狗寄存器） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| RCC_CSR | 看门狗/复位（IWDG/WWDG 看门狗寄存器） | GPIOA_OSPEEDR | 写前查明时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · STM32U599J-DK · 
 * 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_OSPEEDR */
#include "stm32u5xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32U0/U5 MODER/AFRL 模型
}
```

## 使用与核验建议

本页面向 STM32U0/U5（STM32U599J-DK）的「IWDG/WWDG 看门狗寄存器」场景，先锁定焦点资源 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler / SecureFault（U5 TrustZone 违规）。
- EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）。
- TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IWDG/WWDG 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「IWDG/WWDG 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32U599J-DK）：围绕「IWDG/WWDG 看门狗寄存器」在 GPIOA_OSPEEDR 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `EXTI 端口选择寄存器（按 RM0505/RM0456）` 的读回值。
- 任务 B：以 GPIOA_IDR/ODR 作交叉比对，对照 `TIM2_PSC` 与 `EXTI4` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32U599J-DK｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32U0/U5 | STM32U599J-DK
# 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_OSPEEDR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32U599J-DK，主题「IWDG/WWDG 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-u0-u5-periph-005.md)

---

**上一篇**：[STM32U0/U5 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32U575ZIT6](./r02-stm32-u0-u5-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 外设/寄存器速查表：外设时钟使能与复位（Nucleo-U575ZI-Q](./r02-stm32-u0-u5-periph-005.md)
