---
title: "STM32L1 移植/验证速查表：从 STM32F4 迁到 STM32L1——共享中断与中断风暴（STM32F4 → STM32L1 · R06-001）"
description: "STM32L1 移植/验证速查表：从 STM32F4 迁到 STM32L1——共享中断与中断风暴；适用 STM32L152RBT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l1"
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
series: "stm32-l1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → STM32L1 / STM32L152RBT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32L1 移植/验证速查表：从 STM32F4 迁到 STM32L1——共享中断与中断风暴（STM32F4 → STM32L1 · R06-001）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-l1-porting-interrupt

## 适用范围与版本

- 适用型号：STM32L152RBT6（本页 R06-001-stm32-l1-porting-interrupt）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R06-001-stm32-l1-porting-interrupt）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R06-001-stm32-l1-porting-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R06-001-stm32-l1-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：共享中断与中断风暴（本页 R06-001-stm32-l1-porting-interrupt）
- 源平台口径：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-stm32-l1-porting-interrupt）
- 目标平台口径：STM32L1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 1–24 MHz / MSI + PLL 最高 32 MHz（本页 R06-001-stm32-l1-porting-interrupt）
- 表型/平台组：移植/验证（stm32 / stm32-l1）（本页 R06-001-stm32-l1-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-001-stm32-l1-porting-interrupt）
- 本页编号：R06-001-stm32-l1-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 STM32L1 平台**：本页比较 STM32F4 与 STM32L1 在「共享中断与中断风暴」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-stm32-l1-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 STM32CubeL1 v1.10.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ST RM0038 STM32L151xx/152xx Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-stm32-l1-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 HAL_NVIC_EnableIRQ() 分别来自源/目标，逐项核实后再动手改写（本篇 R06-001-stm32-l1-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；STM32L1：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；PA8（普通 IO/MCO，按 AF 表）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-stm32-l1-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；STM32L1：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0038 STM32L151xx/152xx Reference Manual 和 SDK 头文件为准（本篇 R06-001-stm32-l1-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F4：HAL_NVIC_ClearPendingIRQ()；HAL_NVIC_SetPriority()；命令 `echo verify`；STM32L1：HAL_NVIC_ClearPendingIRQ()；HAL_NVIC_SetPriority()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-001-stm32-l1-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F4：按 RM 设置分组后统一初始化各外设优先级；STM32L1：按 RM 设置分组后统一初始化各外设优先级；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-001-stm32-l1-porting-interrupt 定位码；先按 调试时优先校验 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 HAL_NVIC_EnableIRQ() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-stm32-l1-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32L1 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；STM32L1 时钟树：HSI 16 MHz / HSE 1–24 MHz / MSI + PLL 最高 32 MHz，系统时钟 SYS…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32L1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32L1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-stm32-l1-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STM32L1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-stm32-l1-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F4：共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；STM32L1：共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（栈溢出/非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-001-stm32-l1-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STM32L1：STM32L1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0038 STM32L151xx/152xx Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-001-stm32-l1-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32L1 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F4 与 STM32L1 两侧版本、实测值与遗留差异（本篇 R06-001-stm32-l1-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-l1-porting-interrupt；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 STM32L1 根据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-stm32-l1-porting-interrupt）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32L1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | STM32L1：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F4 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32F4：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | STM32L1：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F4 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32F4：HAL_NVIC_ClearPendingIRQ() | STM32L1：HAL_NVIC_ClearPendingIRQ() | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F4 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32F4：共享中断/未使能 NVIC 导致回调不进 | STM32L1：共享中断/未使能 NVIC 导致回调不进 | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F4 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32F4：arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text' | STM32L1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F4 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 共享中断与中断风暴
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

### STM32L1 侧片段

```c
// STM32L1 · STM32L152RBT6 · R06-001 | SDK: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
// 主题: 共享中断与中断风暴
#include "stm32l1xx_hal.h"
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

阅读本表后可按 STM32L152RBT6 的「共享中断与中断风暴」排查清单复核 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 HAL_NVIC_EnableIRQ()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-001-stm32-l1-porting-interrupt）。 本页给出从 STM32F4 平台迁到 STM32L1 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stm32-l1-porting-interrupt）。

## 易错点与边界条件

- 共享中断/未使能 NVIC 导致回调不进（本表 R06-001-stm32-l1-porting-interrupt 观察项）。
- HardFault_Handler（栈溢出/非法访问）（本表 R06-001-stm32-l1-porting-interrupt 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）（本表 R06-001-stm32-l1-porting-interrupt 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-001-stm32-l1-porting-interrupt）。
- 版本边界：R06-001-stm32-l1-porting-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-l1-porting-interrupt）。

## 从 STM32F4 平台迁到 STM32L1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L1 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 HAL_NVIC_EnableIRQ() 的目标接口差异（R06-001-stm32-l1-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 改写为目标侧 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-stm32-l1-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_NVIC_ClearPendingIRQ() 改写为目标侧 HAL_NVIC_ClearPendingIRQ()，重写任务/队列/信号量/定时器/中断/看门狗与 共享中断/未使能 NVIC 导致回调不进 的错误恢复（R06-001-stm32-l1-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-stm32-l1-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32L1 版本、实测数据与遗留差异（R06-001-stm32-l1-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32L152RBT6）：围绕「共享中断与中断风暴」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）` 的读回值（R06-001-stm32-l1-porting-interrupt）。
- 任务 B：以 HAL_NVIC_EnableIRQ() 作交叉查验，对照 `SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置）` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-l1-porting-interrupt）。
- 任务 C：构造「ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-l1-porting-interrupt）。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-001｜本表 R06-001-stm32-l1-porting-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32L1 | STM32L152RBT6
# 主题: 共享中断与中断风暴 | 域: 中断优先级与响应 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） / PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的复用、电平、调试口与时钟约束 | R06-001-P029 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 17 ms；超时示例 674 ms | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） / TIM2_PSC；示例位域 0x6C，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R891 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2989 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T521 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（栈溢出/非法访问）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E083 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F4 → STM32L1；保留日志/波形/寄存器读回与版本 | R06-001-C749 |

- 本页核对顺序：PA13/PA14（SWD） → PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） → HardFault_Handler（栈溢出/非法访问） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-l1-porting-interrupt）。
- 本页唯一编号：R06-001-stm32-l1-porting-interrupt-5693；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）（本页 R06-001-stm32-l1-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA8（普通 IO/MCO，按 AF 表） | TIM2_ARR | HAL_NVIC_EnableIRQ() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-gcc --version` | R06-001-stm32-l1-porting-interrupt-S1-6059 |
| 快照 2（中断优先级与响应） | PA13/PA14（SWD） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_NVIC_DisableIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-l1-porting-interrupt-S2-5090 |
| 快照 3（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | HAL_NVIC_SetPriorityGrouping() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `cmake --build build --target firmware` | R06-001-stm32-l1-porting-interrupt-S3-1492 |
| 快照 4（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | HAL_GPIO_EXTI_Callback() | 共享中断/未使能 NVIC 导致回调不进 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-l1-porting-interrupt-S4-5802 |
| 快照 5（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SysTick->CTRL（异常处理与节拍中断） | __HAL_GPIO_EXTI_CLEAR_IT() | HardFault_Handler（栈溢出/非法访问） | `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` | R06-001-stm32-l1-porting-interrupt-S5-6644 |
| 快照 6（中断优先级与响应） | PA8（普通 IO/MCO，按 AF 表） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | __disable_irq() / __enable_irq() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-stm32-l1-porting-interrupt-S6-5616 |
| 快照 7（中断优先级与响应） | PA13/PA14（SWD） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | NVIC_SetPriority() / NVIC_EnableIRQ() | TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-001-stm32-l1-porting-interrupt-S7-4964 |
| 快照 8（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM2_CR1 | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | LPTIM1 不计数（LSE/LSI 未就绪） | `arm-none-eabi-gcc --version` | R06-001-stm32-l1-porting-interrupt-S8-1258 |
| 快照 9（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | TIM2_PSC | xQueueSendFromISR() / portYIELD_FROM_ISR() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-l1-porting-interrupt-S9-9806 |
| 快照 10（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM2_ARR | HAL_NVIC_ClearPendingIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `cmake --build build --target firmware` | R06-001-stm32-l1-porting-interrupt-S10-4647 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_0 LAT=29us FLAGS=0x69` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V536 |
| V2 | `IRQ=EXTI1 PRIO=7 GROUP=NVIC_2 LAT=8us FLAGS=0xFE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V911 |
| V3 | `IRQ=EXTI4 PRIO=3 GROUP=NVIC_1 LAT=29us FLAGS=0x86` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V027 |
| V4 | `IRQ=EXTI2 PRIO=2 GROUP=NVIC_2 LAT=31us FLAGS=0xC3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V277 |
| V5 | `IRQ=EXTI1 PRIO=7 GROUP=NVIC_2 LAT=19us FLAGS=0x53` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V504 |
| V6 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_0 LAT=40us FLAGS=0x90` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V360 |
| V7 | `IRQ=EXTI6 PRIO=13 GROUP=NVIC_3 LAT=3us FLAGS=0xB3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V821 |
| V8 | `IRQ=EXTI0 PRIO=8 GROUP=NVIC_2 LAT=10us FLAGS=0x9A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V974 |
| V9 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_3 LAT=24us FLAGS=0x2F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V746 |
| V10 | `IRQ=EXTI14 PRIO=2 GROUP=NVIC_1 LAT=11us FLAGS=0x75` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V484 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-001-stm32-l1-porting-interrupt）：适用 STM32L152RBT6，主题「共享中断与中断风暴」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-l1-porting-002.md)
- [上一轮同类速查表 R05](./r05-stm32-l1-porting-001.md)
