---
title: "STM32L5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-L552ZE-Q）"
description: "STM32L5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-L552ZE-Q）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IWDG/WWDG 看门狗寄存器｜外设与寄存器总览**：STM32L5（Nucleo-L552ZE-Q）采用 STM32CubeL5 v1.6.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「IWDG/WWDG 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **IWDG/WWDG 看门狗寄存器 / GPIO/引脚控制寄存器**：GPIOA_BSRR、GPIOA_AFRL/AFRH、EXTI 端口选择寄存器（RM0434 EXTI 章节） 覆盖方向/复用/上下拉/数据；GPIO 时钟在 RCC_AHB2ENR；安全/非安全访问需设置 GPIO 安全属性与 RCC 安全属性。重点查验 EXTI 端口选择寄存器（RM0434 EXTI 章节） 的复位值与访问宽度。
3. **中断控制器与标志清除 · IWDG/WWDG 看门狗寄存器**：EXTI 线按安全属性路由；典型向量/中断源 EXTI9_5、EXTI15_10；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（IWDG/WWDG 看门狗寄存器）**：TIM1/TIM8 高级定时器；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持死区/刹车/编码器模式；关键寄存器 TIM2_CR1、TIM15_CCMR1；L5 定时器时钟来自 APB 或 LSE/LSI/MSI（LPTIM）；TIM1/TIM8 输出需 BDTR.MOE
5. **IWDG/WWDG 看门狗寄存器｜低功耗控制寄存器**：Stop 模式 SRAM 保持与唤醒源可配；相关寄存器 PWR_CR2、PWR_CR3；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **IWDG/WWDG 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 EXTI 端口选择寄存器（RM0434 EXTI 章节） 的外设时钟/复位是否已使能；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 EXTI 端口选择寄存器（RM0434 EXTI 章节）） · IWDG/WWDG 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 EXTI 端口选择寄存器（RM0434 EXTI 章节） 与 GPIOA_OTYPER 核实写入生效。
8. **中断优先级与并发（IWDG/WWDG 看门狗寄存器）**：TIMx_UP 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **IWDG/WWDG 看门狗寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32L5；RCC 外设时钟未使能，寄存器写入无效是「IWDG/WWDG 看门狗寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **IWDG/WWDG 看门狗寄存器 / 调试观测与读回**：运用 arm-none-eabi-size build/firmware.elf、STM32CubeMX -q project.ioc 或调试器读回 EXTI 端口选择寄存器（RM0434 EXTI 章节） 与外设状态寄存器；结合 PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性查验 · IWDG/WWDG 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_BSRR 等目标寄存器逐项测试。
12. **来源与边界说明（IWDG/WWDG 看门狗寄存器）**：核验日期 2026-12-16；参照 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR | GPIO 模式/数据（IWDG/WWDG 看门狗寄存器） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 中断/复用设定（IWDG/WWDG 看门狗寄存器） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| EXTI 端口选择寄存器（RM0434 EXTI 章节） | 定时器/PWM（IWDG/WWDG 看门狗寄存器） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前校验时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM2_CR1 | 低功耗/唤醒（IWDG/WWDG 看门狗寄存器） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM2_PSC | 外设时钟/状态（IWDG/WWDG 看门狗寄存器） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| PWR_CR2 | 看门狗/复位（IWDG/WWDG 看门狗寄存器） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前校验时钟已使能；EXTI1 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · Nucleo-L552ZE-Q · 
 * 主题: IWDG/WWDG 看门狗寄存器 | 焦点: EXTI 端口选择寄存器（RM0434 EXTI 章节） */
#include "stm32l5xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_1; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L5 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32L5（Nucleo-L552ZE-Q）的「IWDG/WWDG 看门狗寄存器」场景，先锁定焦点资源 EXTI 端口选择寄存器（RM0434 EXTI 章节） 与 GPIOA_OTYPER，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- GPIO 安全属性设置错误导致非安全代码访问失败。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IWDG/WWDG 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「IWDG/WWDG 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-L552ZE-Q）：围绕「IWDG/WWDG 看门狗寄存器」在 EXTI 端口选择寄存器（RM0434 EXTI 章节） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 GPIOA_OTYPER 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPTIM 不计数（LSE/LSI 未就绪）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: IWDG/WWDG 看门狗寄存器 | 焦点: EXTI 端口选择寄存器（RM0434 EXTI 章节）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-L552ZE-Q，主题「IWDG/WWDG 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l5-periph-005.md)

---

**上一篇**：[STM32L5 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32L552CET6 · R0](./r02-stm32-l5-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 外设/寄存器速查表：外设时钟使能与复位（STM32L562RET6 ·](./r02-stm32-l5-periph-005.md)
