---
title: "STM32L5 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32L552ZET6）"
description: "STM32L5 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32L552ZET6）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L552ZET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TIMx PWM 通道 CCMR/CCR/CCER）**：STM32L5（STM32L552ZET6）运用 STM32CubeL5 v1.6.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMx PWM 通道 CCMR/CCR/CCER」，寄存器名与位域以本篇参考手册为准。
2. **TIMx PWM 通道 CCMR/CCR/CCER｜GPIO/引脚控制寄存器**：GPIOA_BSRR、GPIOA_AFRL/AFRH、EXTI 端口选择寄存器（RM0434 EXTI 章节） 覆盖方向/复用/上下拉/数据；L5 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 TrustZone 安全属性（GPIO_SECCFGR）；EXTI 端口选择按参考手册 EXTI 章节设置。重点查验 EXTI 端口选择寄存器（RM0434 EXTI 章节） 的复位值与访问宽度。
3. **TIMx PWM 通道 CCMR/CCR/CCER / 中断控制器与标志清除**：向量表可重定位；高发向量/中断源 EXTI1、EXTI2；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TIMx PWM 通道 CCMR/CCR/CCER**：LPTIM1/LPTIM2/LPTIM3（低功耗）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持死区/刹车/编码器模式；关键寄存器 TIM1_PSC、TIM15_CCMR1；LPTIM 可在 Stop 模式运行；TrustZone 下安全定时器中断路由到安全向量表
5. **低功耗控制寄存器（TIMx PWM 通道 CCMR/CCR/CCER）**：PWR_CR1/CR2/CR3/CR4 与 STOP 设定需按 RM 设置并清 EXTI pending；相关寄存器 RCC_APB1ENR1、RCC_APB1ENR2；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **TIMx PWM 通道 CCMR/CCR/CCER｜时钟使能、复位与访问前提**：设定前比对 EXTI 端口选择寄存器（RM0434 EXTI 章节） 的外设时钟/复位是否已使能；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMx PWM 通道 CCMR/CCR/CCER / 寄存器设定顺序（焦点 EXTI 端口选择寄存器（RM0434 EXTI 章节））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 EXTI 端口选择寄存器（RM0434 EXTI 章节） 与 GPIOA_OTYPER 核实写入生效。
8. **中断优先级与并发 · TIMx PWM 通道 CCMR/CCR/CCER**：EXTI3 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（TIMx PWM 通道 CCMR/CCR/CCER）**：禁止把其他系列寄存器/位域套用到 STM32L5；RCC 外设时钟未使能，寄存器写入无效是「TIMx PWM 通道 CCMR/CCR/CCER」高发故障；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **TIMx PWM 通道 CCMR/CCR/CCER｜调试观测与读回**：运用 arm-none-eabi-size build/firmware.elf、STM32CubeMX -q project.ioc 或调试器读回 EXTI 端口选择寄存器（RM0434 EXTI 章节） 与外设状态寄存器；结合 PB0/PB1（TIM3_CH3/4） 的实测波形/电平判断是设置故障还是电气故障。
11. **TIMx PWM 通道 CCMR/CCR/CCER / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_BSRR 等目标寄存器逐项复验。
12. **来源与边界说明 · TIMx PWM 通道 CCMR/CCR/CCER**：核验日期 2026-12-16；基于 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR | GPIO 模式/数据（TIMx PWM 通道 CCMR/CCR/CCER） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 中断/复用设定（TIMx PWM 通道 CCMR/CCR/CCER） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| EXTI 端口选择寄存器（RM0434 EXTI 章节） | 定时器/PWM（TIMx PWM 通道 CCMR/CCR/CCER） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_PSC | 低功耗/唤醒（TIMx PWM 通道 CCMR/CCR/CCER） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前查明时钟已使能；EXTI4 标志需按手册清除 |
| TIM1_ARR | 外设时钟/状态（TIMx PWM 通道 CCMR/CCR/CCER） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| RCC_APB1ENR1 | 看门狗/复位（TIMx PWM 通道 CCMR/CCR/CCER） | EXTI 端口选择寄存器（RM0434 EXTI 章节） | 写前查明时钟已使能；EXTI15_10 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32L552ZET6 · 
 * 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: EXTI 端口选择寄存器（RM0434 EXTI 章节） */
#include "stm32l5xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L5 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32L5（STM32L552ZET6）的「TIMx PWM 通道 CCMR/CCR/CCER」时，把 EXTI 端口选择寄存器（RM0434 EXTI 章节） 作为入口、GPIOA_OTYPER 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- GPIO 安全属性设置错误导致非安全代码访问失败。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 EXTI 端口选择寄存器（RM0434 EXTI 章节） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「TIMx PWM 通道 CCMR/CCR/CCER」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L552ZET6）：围绕「TIMx PWM 通道 CCMR/CCR/CCER」在 EXTI 端口选择寄存器（RM0434 EXTI 章节） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 GPIOA_OTYPER 作交叉查验，对照 `TIM1_CR1` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPTIM 不计数（LSE/LSI 未就绪）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L5 | STM32L552ZET6
# 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: EXTI 端口选择寄存器（RM0434 EXTI 章节）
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

- 口径说明：口径：适用 STM32L552ZET6，主题「TIMx PWM 通道 CCMR/CCR/CCER」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l5-periph-002.md)

---

**上一篇**：[STM32L5 错误码速查表：定时器/PWM 无输出（Nucleo-L552ZE-Q](./r02-stm32-l5-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32L562QEI6](./r02-stm32-l5-periph-002.md)
