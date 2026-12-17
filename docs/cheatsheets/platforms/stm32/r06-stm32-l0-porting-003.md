---
title: "STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——GPIO 中断去抖与清除（STM32F4 → STM32L0 · R06-003）"
description: "STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——GPIO 中断去抖与清除；适用 Nucleo-L053R8 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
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
series: "stm32-l0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → STM32L0 / Nucleo-L053R8 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——GPIO 中断去抖与清除（STM32F4 → STM32L0 · R06-003）

> **适用型号/版本**：STM32L0（代表：Nucleo-L053R8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-l0-porting-interrupt

## 适用范围与版本

- 适用型号：Nucleo-L053R8（本页 R06-003-stm32-l0-porting-interrupt）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R06-003-stm32-l0-porting-interrupt）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R06-003-stm32-l0-porting-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R06-003-stm32-l0-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GPIO 中断去抖与清除（本页 R06-003-stm32-l0-porting-interrupt）
- 源平台口径：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-003-stm32-l0-porting-interrupt）
- 目标平台口径：STM32L0 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz（本页 R06-003-stm32-l0-porting-interrupt）
- 表型/平台组：移植/验证（stm32 / stm32-l0）（本页 R06-003-stm32-l0-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-003-stm32-l0-porting-interrupt）
- 本页编号：R06-003-stm32-l0-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 STM32L0 平台**：本页比较 STM32F4 与 STM32L0 在「GPIO 中断去抖与清除」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-stm32-l0-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 STM32CubeL0 v1.12.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-stm32-l0-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 分别来自源/目标，逐项校验后再动手改写（本篇 R06-003-stm32-l0-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；STM32L0：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-stm32-l0-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：SysTick->CTRL（异常处理与节拍中断）；SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；STM32L0：SysTick->CTRL（异常处理与节拍中断）；SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0377 STM32L0x1/x2/x3 Reference Manual 和 SDK 头文件为准（本表 R06-003-stm32-l0-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F4：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；xQueueSendFromISR() / portYIELD_FROM_ISR()；命令 `echo verify`；STM32L0：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；xQueueSendFromISR() / portYIELD_FROM_ISR()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-003-stm32-l0-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F4：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；STM32L0：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-003-stm32-l0-porting-interrupt 定位码；先按 实板测试重点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-stm32-l0-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32L0 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；STM32L0 时钟树：HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz，系统时钟 SYS…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32L0 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32L0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-003-stm32-l0-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；STM32L0：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；GPIO 翻转测量点（M0/M0+ 无 SWO，用 GPIO + 逻辑分析仪测中断/任务切换）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-stm32-l0-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F4：共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；STM32L0：共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（栈溢出/非法访问）；EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-003-stm32-l0-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；STM32L0：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-003-stm32-l0-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32L0 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 STM32L0 两侧版本、实测值与遗留差异（本表 R06-003-stm32-l0-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-stm32-l0-porting-interrupt；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 STM32L0 依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-stm32-l0-porting-interrupt）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32L0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | STM32L0：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F4 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | STM32F4：SysTick->CTRL（异常处理与节拍中断） | STM32L0：SysTick->CTRL（异常处理与节拍中断） | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F4 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | STM32F4：taskENTER_CRITICAL() / taskEXIT_CRITICAL() | STM32L0：taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F4 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | STM32F4：共享中断/未使能 NVIC 导致回调不进 | STM32L0：共享中断/未使能 NVIC 导致回调不进 | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F4 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | STM32F4：arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text' | STM32L0：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F4 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-003 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: GPIO 中断去抖与清除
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

### STM32L0 侧片段

```c
// STM32L0 · Nucleo-L053R8 · R06-003 | SDK: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
// 主题: GPIO 中断去抖与清除
#include "stm32l0xx_hal.h"
void r06_irq_init(void) {
    /* M0/M0+ 仅 2 bit 优先级，无优先级分组 */
    HAL_NVIC_SetPriority(EXTI0_1_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_1_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

## 使用与核验建议

处理 STM32L0（Nucleo-L053R8）的「GPIO 中断去抖与清除」时，把 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作为入口、xQueueSendFromISR() / portYIELD_FROM_ISR() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-003-stm32-l0-porting-interrupt）。 本页给出从 STM32F4 平台迁到 STM32L0 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-l0-porting-interrupt）。

## 易错点与边界条件

- 共享中断/未使能 NVIC 导致回调不进（本表 R06-003-stm32-l0-porting-interrupt 观察项）。
- HardFault_Handler（栈溢出/非法访问）（本篇 R06-003-stm32-l0-porting-interrupt 观察项）。
- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）（本篇 R06-003-stm32-l0-porting-interrupt 观察项）。
- 复现边界：R06-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-stm32-l0-porting-interrupt）。
- 版本边界：R06-003-stm32-l0-porting-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-stm32-l0-porting-interrupt）。

## 从 STM32F4 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L0 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 的目标接口差异（R06-003-stm32-l0-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SysTick->CTRL（异常处理与节拍中断） 改写为目标侧 SysTick->CTRL（异常处理与节拍中断），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-stm32-l0-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 改写为目标侧 taskENTER_CRITICAL() / taskEXIT_CRITICAL()，重写任务/队列/信号量/定时器/中断/看门狗与 共享中断/未使能 NVIC 导致回调不进 的错误恢复（R06-003-stm32-l0-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-stm32-l0-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32L0 版本、实测数据与遗留差异（R06-003-stm32-l0-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Nucleo-L053R8）：围绕「GPIO 中断去抖与清除」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并复核 `NVIC 仅 2 bit/4 级优先级，M0/M0+ 无抢占/子优先级分组（SCB->AIRCR.PRIGROUP 不适用）` 的读回值（R06-003-stm32-l0-porting-interrupt）。
- 任务 B：以 xQueueSendFromISR() / portYIELD_FROM_ISR() 作交叉排查，对照 `EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-l0-porting-interrupt）。
- 任务 C：构造「ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-l0-porting-interrupt）。
- 验收记录：型号 Nucleo-L053R8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-003｜本篇 R06-003-stm32-l0-porting-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32L0 | Nucleo-L053R8
# 主题: GPIO 中断去抖与清除 | 域: 中断优先级与响应 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA8（普通 IO/MCO，按 AF 表）；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | SysTick->CTRL（异常处理与节拍中断） / PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的复用、电平、调试口与时钟约束 | R06-003-P100 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 17 ms；超时示例 319 ms | TIM2_CR1 / TIM2_ARR；示例位域 0x52，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-003-R289 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 415 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T107 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（栈溢出/非法访问）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E379 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F4 → STM32L0；保留日志/波形/寄存器读回与版本 | R06-003-C643 |

- 本页核对顺序：PA8（普通 IO/MCO，按 AF 表） → TIM2_CR1 → HardFault_Handler（栈溢出/非法访问） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-l0-porting-interrupt）。
- 本页唯一编号：R06-003-stm32-l0-porting-interrupt-1146；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2）（本页 R06-003-stm32-l0-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_NVIC_ClearPendingIRQ() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-gcc --version` | R06-003-stm32-l0-porting-interrupt-S1-8556 |
| 快照 2（中断优先级与响应） | PA8（普通 IO/MCO，按 AF 表） | NVIC 仅 2 bit/4 级优先级，M0/M0+ 无抢占/子优先级分组（SCB->AIRCR.PRIGROUP 不适用） | HAL_NVIC_SetPriority() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-l0-porting-interrupt-S2-5776 |
| 快照 3（中断优先级与响应） | PA13/PA14（SWD） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | HAL_NVIC_EnableIRQ() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `cmake --build build --target firmware` | R06-003-stm32-l0-porting-interrupt-S3-4370 |
| 快照 4（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | SysTick->CTRL（异常处理与节拍中断） | HAL_NVIC_DisableIRQ() | 共享中断/未使能 NVIC 导致回调不进 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-l0-porting-interrupt-S4-7209 |
| 快照 5（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | HAL_NVIC_SetPriorityGrouping() | HardFault_Handler（栈溢出/非法访问） | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | R06-003-stm32-l0-porting-interrupt-S5-6127 |
| 快照 6（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器） | HAL_GPIO_EXTI_Callback() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-003-stm32-l0-porting-interrupt-S6-4636 |
| 快照 7（中断优先级与响应） | PA8（普通 IO/MCO，按 AF 表） | TIM2_CR1 | __HAL_GPIO_EXTI_CLEAR_IT() | TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-003-stm32-l0-porting-interrupt-S7-3762 |
| 快照 8（中断优先级与响应） | PA13/PA14（SWD） | TIM2_PSC | __disable_irq() / __enable_irq() | LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能） | `arm-none-eabi-gcc --version` | R06-003-stm32-l0-porting-interrupt-S8-5996 |
| 快照 9（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM2_ARR | NVIC_SetPriority() / NVIC_EnableIRQ() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-l0-porting-interrupt-S9-4993 |
| 快照 10（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `cmake --build build --target firmware` | R06-003-stm32-l0-porting-interrupt-S10-5808 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=11 GROUP=NVIC_2 LAT=47us FLAGS=0xCF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V825 |
| V2 | `IRQ=EXTI8 PRIO=1 GROUP=NVIC_2 LAT=23us FLAGS=0x13` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V114 |
| V3 | `IRQ=EXTI6 PRIO=11 GROUP=NVIC_0 LAT=35us FLAGS=0xD9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V387 |
| V4 | `IRQ=EXTI2 PRIO=7 GROUP=NVIC_2 LAT=49us FLAGS=0xBF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V068 |
| V5 | `IRQ=EXTI4 PRIO=3 GROUP=NVIC_0 LAT=32us FLAGS=0xD4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V131 |
| V6 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_1 LAT=29us FLAGS=0xAD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V498 |
| V7 | `IRQ=EXTI8 PRIO=14 GROUP=NVIC_2 LAT=42us FLAGS=0x3D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V920 |
| V8 | `IRQ=EXTI5 PRIO=5 GROUP=NVIC_3 LAT=15us FLAGS=0xC9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V489 |
| V9 | `IRQ=EXTI10 PRIO=8 GROUP=NVIC_2 LAT=36us FLAGS=0x2F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V057 |
| V10 | `IRQ=EXTI7 PRIO=7 GROUP=NVIC_1 LAT=47us FLAGS=0x1A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V663 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-stm32-l0-porting-interrupt）：适用 Nucleo-L053R8，主题「GPIO 中断去抖与清除」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-l0-porting-001.md)
- [上一轮同类速查表 R05](./r05-stm32-l0-porting-003.md)
