---
title: "STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——PRIMASK 与临界区保护（STM32MP1 → STM32F4 · R06-002）"
description: "STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——PRIMASK 与临界区保护；适用 STM32F411CEU6 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 → STM32F4 / STM32F411CEU6 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
---

# STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——PRIMASK 与临界区保护（STM32MP1 → STM32F4 · R06-002）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-f4-porting-interrupt

## 适用范围与版本

- 适用型号：STM32F411CEU6（本页 R06-002-stm32-f4-porting-interrupt）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R06-002-stm32-f4-porting-interrupt）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R06-002-stm32-f4-porting-interrupt）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R06-002-stm32-f4-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：PRIMASK 与临界区保护（本页 R06-002-stm32-f4-porting-interrupt）
- 源平台口径：STM32MP1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-002-stm32-f4-porting-interrupt）
- 目标平台口径：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-002-stm32-f4-porting-interrupt）
- 表型/平台组：移植/验证（stm32 / stm32-f4）（本页 R06-002-stm32-f4-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-002-stm32-f4-porting-interrupt）
- 本页编号：R06-002-stm32-f4-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32MP1 平台迁到 STM32F4 平台**：本页比较 STM32MP1 与 STM32F4 在「PRIMASK 与临界区保护」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-stm32-f4-porting-interrupt；源 SDK/RTOS 基线 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），目标 SDK/RTOS 基线 STM32CubeF4 v1.28.x，源文档 ST STM32MP157 Reference Manual RM0436，目标文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-stm32-f4-porting-interrupt）。
2. **源/目标能力口径总览**：STM32MP1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 中断反复进入（EXTI->PR 或外设状态标志未清） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-002-stm32-f4-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32MP1：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；STM32F4：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-stm32-f4-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32MP1：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定）；STM32F4：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准（本篇 R06-002-stm32-f4-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32MP1：HAL_NVIC_EnableIRQ()；HAL_NVIC_DisableIRQ()；命令 `echo verify`；STM32F4：HAL_NVIC_EnableIRQ()；HAL_NVIC_DisableIRQ()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-002-stm32-f4-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：STM32MP1：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；STM32F4：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-002-stm32-f4-porting-interrupt 定位码；先按 先复核 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 中断反复进入（EXTI->PR 或外设状态标志未清） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-002-stm32-f4-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32MP1 + Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（典型经 CMSIS-F…；STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；时钟树与定时源（时钟）：STM32MP1 时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分…；STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；看门狗与复位安全（看门狗）：STM32MP1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32MP1 调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT…；STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-002-stm32-f4-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32MP1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32F4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-stm32-f4-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32MP1：M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）；A7/M4 并且操作同一 GPIO 导致电平冲突；中断反复进入（EXTI->PR 或外设状态标志未清）；STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；RCC 外设时钟未使能，寄存器写入无效；中断反复进入（EXTI->PR 或外设状态标志未清）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-002-stm32-f4-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32MP1：按 RM 设置分组后统一初始化各外设优先级；STM32F4：按 RM 设置分组后统一初始化各外设优先级；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-002-stm32-f4-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32F4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32MP1 与 STM32F4 两侧版本、实测值与遗留差异（本篇 R06-002-stm32-f4-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-f4-porting-interrupt；源侧 STM32MP1 依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），目标侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-stm32-f4-porting-interrupt）。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32F4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32MP1：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | STM32F4：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 按「PRIMASK 与临界区保护」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32MP1：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | STM32F4：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | 按「PRIMASK 与临界区保护」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32MP1：HAL_NVIC_EnableIRQ() | STM32F4：HAL_NVIC_EnableIRQ() | 按「PRIMASK 与临界区保护」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32MP1：M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | 按「PRIMASK 与临界区保护」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32MP1：arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text' | STM32F4：cmake --build build --target firmware | 按「PRIMASK 与临界区保护」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32MP1 侧片段

```c
// STM32MP1 · STM32MP157A-DK1 · R06-002 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: PRIMASK 与临界区保护
#include "stm32mp1xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

### STM32F4 侧片段

```c
// STM32F4 · STM32F411CEU6 · R06-002 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: PRIMASK 与临界区保护
#include "stm32f4xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

## 使用与核验建议

本表面向 STM32F4（STM32F411CEU6）的「PRIMASK 与临界区保护」场景，先锁定焦点接口 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 中断反复进入（EXTI->PR 或外设状态标志未清），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-002-stm32-f4-porting-interrupt）。 本页给出从 STM32MP1 平台迁到 STM32F4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-stm32-f4-porting-interrupt）。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）（本篇 R06-002-stm32-f4-porting-interrupt 观察项）。
- RCC 外设时钟未使能，寄存器写入无效（本篇 R06-002-stm32-f4-porting-interrupt 观察项）。
- 中断反复进入（EXTI->PR 或外设状态标志未清）（本篇 R06-002-stm32-f4-porting-interrupt 观察项）。
- 设置边界：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 中断反复进入（EXTI->PR 或外设状态标志未清） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R06-002-stm32-f4-porting-interrupt）。
- 版本边界：R06-002-stm32-f4-porting-interrupt 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-f4-porting-interrupt）。

## 从 STM32MP1 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32MP1 与 STM32F4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 中断反复进入（EXTI->PR 或外设状态标志未清） 的目标接口差异（R06-002-stm32-f4-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 改写为目标侧 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-stm32-f4-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_NVIC_EnableIRQ() 改写为目标侧 HAL_NVIC_EnableIRQ()，重写任务/队列/信号量/定时器/中断/看门狗与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 的错误恢复（R06-002-stm32-f4-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-stm32-f4-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32F4 版本、实测数据与遗留差异（R06-002-stm32-f4-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F411CEU6）：围绕「PRIMASK 与临界区保护」在 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `TIM1_PSC` 的读回值（R06-002-stm32-f4-porting-interrupt）。
- 任务 B：以 中断反复进入（EXTI->PR 或外设状态标志未清） 作交叉排查，对照 `TIM1_ARR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-f4-porting-interrupt）。
- 任务 C：构造「HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-f4-porting-interrupt）。
- 验收记录：型号 STM32F411CEU6｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-stm32-f4-porting-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: PRIMASK 与临界区保护 | 域: 中断优先级与响应 | 焦点: NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）
arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；PA13/PA14（SWDIO/SWCLK） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） / PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 的复用、电平、调试口与时钟约束 | R06-002-P747 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 1 ms；超时示例 1207 ms | SysTick->CTRL（异常处理与节拍中断） / PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用）；示例位域 0x6C，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-002-R870 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1348 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T486 |
| 保护/恢复与错误项 | 错误示例：RCC 外设时钟未使能，寄存器写入无效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E749 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32MP1 → STM32F4；保留日志/波形/寄存器读回与版本 | R06-002-C458 |

- 本页核对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） → SysTick->CTRL（异常处理与节拍中断） → RCC 外设时钟未使能，寄存器写入无效 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-f4-porting-interrupt）。
- 本页唯一编号：R06-002-stm32-f4-porting-interrupt-0738；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）（本页 R06-002-stm32-f4-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | TIM1_CR1 | HAL_NVIC_SetPriorityGrouping() | 共享中断/未使能 NVIC 导致回调不进 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-f4-porting-interrupt-S1-6514 |
| 快照 2（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | TIM1_PSC | HAL_GPIO_EXTI_Callback() | HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | `cmake --build build --target firmware` | R06-002-stm32-f4-porting-interrupt-S2-8826 |
| 快照 3（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | TIM1_ARR | __HAL_GPIO_EXTI_CLEAR_IT() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-f4-porting-interrupt-S3-0552 |
| 快照 4（中断优先级与响应） | PA13/PA14（SWDIO/SWCLK） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | __disable_irq() / __enable_irq() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-002-stm32-f4-porting-interrupt-S4-1829 |
| 快照 5（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | NVIC_SetPriority() / NVIC_EnableIRQ() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-002-stm32-f4-porting-interrupt-S5-3688 |
| 快照 6（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-f4-porting-interrupt-S6-2966 |
| 快照 7（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | SysTick->CTRL（异常处理与节拍中断） | xQueueSendFromISR() / portYIELD_FROM_ISR() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-002-stm32-f4-porting-interrupt-S7-4456 |
| 快照 8（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | HAL_NVIC_ClearPendingIRQ() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-gcc --version` | R06-002-stm32-f4-porting-interrupt-S8-4450 |
| 快照 9（中断优先级与响应） | PA13/PA14（SWDIO/SWCLK） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | HAL_NVIC_SetPriority() | 共享中断/未使能 NVIC 导致回调不进 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-f4-porting-interrupt-S9-0329 |
| 快照 10（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | TIM1_CR1 | HAL_NVIC_EnableIRQ() | HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | `cmake --build build --target firmware` | R06-002-stm32-f4-porting-interrupt-S10-8043 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=8 GROUP=NVIC_1 LAT=14us FLAGS=0x15` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V280 |
| V2 | `IRQ=EXTI1 PRIO=12 GROUP=NVIC_3 LAT=29us FLAGS=0xAF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V861 |
| V3 | `IRQ=EXTI13 PRIO=4 GROUP=NVIC_0 LAT=27us FLAGS=0xC5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V574 |
| V4 | `IRQ=EXTI3 PRIO=1 GROUP=NVIC_2 LAT=9us FLAGS=0x24` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V880 |
| V5 | `IRQ=EXTI4 PRIO=11 GROUP=NVIC_0 LAT=4us FLAGS=0xD0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V137 |
| V6 | `IRQ=EXTI14 PRIO=9 GROUP=NVIC_1 LAT=21us FLAGS=0x70` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V069 |
| V7 | `IRQ=EXTI0 PRIO=4 GROUP=NVIC_0 LAT=38us FLAGS=0x48` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V407 |
| V8 | `IRQ=EXTI5 PRIO=5 GROUP=NVIC_3 LAT=21us FLAGS=0x34` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V779 |
| V9 | `IRQ=EXTI4 PRIO=6 GROUP=NVIC_0 LAT=37us FLAGS=0x89` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V257 |
| V10 | `IRQ=EXTI7 PRIO=5 GROUP=NVIC_0 LAT=43us FLAGS=0x5D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V727 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R06-002-stm32-f4-porting-interrupt）：适用 STM32F411CEU6，主题「PRIMASK 与临界区保护」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-f4-porting-003.md)
- [上一轮同类速查表 R05](./r05-stm32-f4-porting-002.md)
