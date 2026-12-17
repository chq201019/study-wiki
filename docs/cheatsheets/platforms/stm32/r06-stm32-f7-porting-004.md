---
title: "STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——PLIC 与 CLIC 中断控制器（STM32L4/L4+ → STM32F7 · R06-004）"
description: "STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——PLIC 与 CLIC 中断控制器；适用 Nucleo-F767ZI 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → STM32F7 / Nucleo-F767ZI / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——PLIC 与 CLIC 中断控制器（STM32L4/L4+ → STM32F7 · R06-004）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-f7-porting-interrupt

## 适用范围与版本

- 适用型号：Nucleo-F767ZI（本页 R06-004-stm32-f7-porting-interrupt）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R06-004-stm32-f7-porting-interrupt）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R06-004-stm32-f7-porting-interrupt）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R06-004-stm32-f7-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：PLIC 与 CLIC 中断控制器（本页 R06-004-stm32-f7-porting-interrupt）
- 源平台口径：STM32L4/L4+ 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-004-stm32-f7-porting-interrupt）
- 目标平台口径：STM32F7 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 216 MHz（本页 R06-004-stm32-f7-porting-interrupt）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R06-004-stm32-f7-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-004-stm32-f7-porting-interrupt）
- 本页编号：R06-004-stm32-f7-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L4/L4+ 平台迁到 STM32F7 平台**：本页比较 STM32L4/L4+ 与 STM32F7 在「PLIC 与 CLIC 中断控制器」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-stm32-f7-porting-interrupt；源 SDK/RTOS 基线 STM32CubeL4 v1.18.x，目标 SDK/RTOS 基线 STM32CubeF7 v1.17.x，源文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册，目标文档 ST RM0410 STM32F76xxx/77xxx Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-stm32-f7-porting-interrupt）。
2. **源/目标能力口径总览**：STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 PA8–PA11（TIM1_CH1–4） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 分别来自源/目标，逐项核实后再动手改写（本篇 R06-004-stm32-f7-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；PA8–PA11（TIM1_CH1–4）；STM32F7：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）；PA8–PA11（TIM1_CH1–4）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-stm32-f7-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32L4/L4+：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）；STM32F7：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0410 STM32F76xxx/77xxx Reference Manual 和 SDK 头文件为准（本篇 R06-004-stm32-f7-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32L4/L4+：HAL_NVIC_EnableIRQ()；HAL_NVIC_DisableIRQ()；命令 `echo verify`；STM32F7：HAL_NVIC_EnableIRQ()；HAL_NVIC_DisableIRQ()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-004-stm32-f7-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32L4/L4+：STM32L4/L4+ 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STM32F7：STM32F7 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-004-stm32-f7-porting-interrupt 定位码；先按 写代码前先锁定 PA8–PA11（TIM1_CH1–4） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-004-stm32-f7-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32L4/L4+ ）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32F7 ）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；时钟树与定时源（时钟）：STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；STM32F7 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 216 MHz，系统时钟 SYSCLK 经…；看门狗与复位安全（看门狗）：STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32F7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32F7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-004-stm32-f7-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32L4/L4+：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STM32F7：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-004-stm32-f7-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32L4/L4+：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（FPU 上下文/栈溢出/非法访问）；STM32F7：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（Cache 未清/非法访问/栈溢出）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-004-stm32-f7-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32L4/L4+：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；STM32F7：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-004-stm32-f7-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32F7 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32L4/L4+ 与 STM32F7 两侧版本、实测值与遗留差异（本篇 R06-004-stm32-f7-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-004-stm32-f7-porting-interrupt；源侧 STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），目标侧 STM32F7 依据 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-004-stm32-f7-porting-interrupt）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | STM32F7：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 按「PLIC 与 CLIC 中断控制器」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | STM32L4/L4+：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | STM32F7：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | 按「PLIC 与 CLIC 中断控制器」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | STM32L4/L4+：HAL_NVIC_EnableIRQ() | STM32F7：HAL_NVIC_EnableIRQ() | 按「PLIC 与 CLIC 中断控制器」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | STM32L4/L4+：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | STM32F7：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | 按「PLIC 与 CLIC 中断控制器」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | STM32L4/L4+：openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | STM32F7：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按「PLIC 与 CLIC 中断控制器」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-004 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: PLIC 与 CLIC 中断控制器
#include "stm32l4xx_hal.h"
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

### STM32F7 侧片段

```c
// STM32F7 · Nucleo-F767ZI · R06-004 | SDK: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
// 主题: PLIC 与 CLIC 中断控制器
#include "stm32f7xx_hal.h"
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

阅读本篇后可按 Nucleo-F767ZI 的「PLIC 与 CLIC 中断控制器」查验清单比对 PA8–PA11（TIM1_CH1–4） 与 xQueueSendFromISR() / portYIELD_FROM_ISR()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-004-stm32-f7-porting-interrupt）。 本页给出从 STM32L4/L4+ 平台迁到 STM32F7 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stm32-f7-porting-interrupt）。

## 易错点与边界条件

- 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效（本表 R06-004-stm32-f7-porting-interrupt 观察项）。
- 共享中断/未使能 NVIC 导致回调不进（本篇 R06-004-stm32-f7-porting-interrupt 观察项）。
- HardFault_Handler（Cache 未清/非法访问/栈溢出）（本表 R06-004-stm32-f7-porting-interrupt 观察项）。
- 设定边界：PA8–PA11（TIM1_CH1–4） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本表 R06-004-stm32-f7-porting-interrupt）。
- 版本边界：R06-004-stm32-f7-porting-interrupt 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-stm32-f7-porting-interrupt）。

## 从 STM32L4/L4+ 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 STM32F7 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PA8–PA11（TIM1_CH1–4） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 的目标接口差异（R06-004-stm32-f7-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） 改写为目标侧 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-stm32-f7-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_NVIC_EnableIRQ() 改写为目标侧 HAL_NVIC_EnableIRQ()，重写任务/队列/信号量/定时器/中断/看门狗与 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 的错误恢复（R06-004-stm32-f7-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-stm32-f7-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32F7 版本、实测数据与遗留差异（R06-004-stm32-f7-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Nucleo-F767ZI）：围绕「PLIC 与 CLIC 中断控制器」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记录 `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` 的输出，并查验 `EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）` 的读回值（R06-004-stm32-f7-porting-interrupt）。
- 任务 B：以 xQueueSendFromISR() / portYIELD_FROM_ISR() 作交叉核对，对照 `SysTick->CTRL（异常处理与节拍中断）` 与 `PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-f7-porting-interrupt）。
- 任务 C：构造「中断反复进入（EXTI->PR 或外设状态标志未清）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-f7-porting-interrupt）。
- 验收记录：型号 Nucleo-F767ZI｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：中断优先级与响应（交叉五类）｜R06-004｜本篇 R06-004-stm32-f7-porting-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: PLIC 与 CLIC 中断控制器 | 域: 中断优先级与响应 | 焦点: PA8–PA11（TIM1_CH1–4）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD）；PA1/PA2/PA3（TIM2/TIM5/USART2） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） / PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 的复用、电平、调试口与时钟约束 | R06-004-P659 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 4 ms；超时示例 1000 ms | TIM1_PSC / NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；示例位域 0x6C，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R06-004-R379 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 795 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T459 |
| 保护/恢复与错误项 | 错误示例：共享中断/未使能 NVIC 导致回调不进；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E080 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L4/L4+ → STM32F7；保留日志/波形/寄存器读回与版本 | R06-004-C000 |

- 本页核对顺序：PA13/PA14（SWD） → TIM1_PSC → 共享中断/未使能 NVIC 导致回调不进 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-f7-porting-interrupt）。
- 本页唯一编号：R06-004-stm32-f7-porting-interrupt-1431；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）（本页 R06-004-stm32-f7-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | HAL_NVIC_SetPriorityGrouping() | DMA 缓冲数据陈旧（D-Cache 未 invalidate） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-004-stm32-f7-porting-interrupt-S1-6151 |
| 快照 2（中断优先级与响应） | PA13/PA14（SWD） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | HAL_GPIO_EXTI_Callback() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-004-stm32-f7-porting-interrupt-S2-7819 |
| 快照 3（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | SysTick->CTRL（异常处理与节拍中断） | __HAL_GPIO_EXTI_CLEAR_IT() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-004-stm32-f7-porting-interrupt-S3-7837 |
| 快照 4（中断优先级与响应） | PA1/PA2/PA3（TIM2/TIM5/USART2） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | __disable_irq() / __enable_irq() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-gcc --version` | R06-004-stm32-f7-porting-interrupt-S4-5517 |
| 快照 5（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | NVIC_SetPriority() / NVIC_EnableIRQ() | 共享中断/未使能 NVIC 导致回调不进 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-f7-porting-interrupt-S5-2949 |
| 快照 6（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | HardFault_Handler（Cache 未清/非法访问/栈溢出） | `cmake --build build --target firmware` | R06-004-stm32-f7-porting-interrupt-S6-2644 |
| 快照 7（中断优先级与响应） | PA13/PA14（SWD） | TIM1_PSC | xQueueSendFromISR() / portYIELD_FROM_ISR() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-f7-porting-interrupt-S7-1298 |
| 快照 8（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | TIM1_ARR | HAL_NVIC_ClearPendingIRQ() | TIM1 PWM 无输出（BDTR.MOE=0） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R06-004-stm32-f7-porting-interrupt-S8-8210 |
| 快照 9（中断优先级与响应） | PA1/PA2/PA3（TIM2/TIM5/USART2） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_NVIC_SetPriority() | DMA 缓冲数据陈旧（D-Cache 未 invalidate） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-004-stm32-f7-porting-interrupt-S9-2301 |
| 快照 10（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | HAL_NVIC_EnableIRQ() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-004-stm32-f7-porting-interrupt-S10-8290 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI3 PRIO=3 GROUP=NVIC_3 LAT=46us FLAGS=0xB8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V476 |
| V2 | `IRQ=EXTI2 PRIO=4 GROUP=NVIC_3 LAT=32us FLAGS=0xC8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V449 |
| V3 | `IRQ=EXTI3 PRIO=12 GROUP=NVIC_1 LAT=45us FLAGS=0x83` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V343 |
| V4 | `IRQ=EXTI3 PRIO=12 GROUP=NVIC_0 LAT=23us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V616 |
| V5 | `IRQ=EXTI1 PRIO=11 GROUP=NVIC_0 LAT=20us FLAGS=0xCE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V859 |
| V6 | `IRQ=EXTI12 PRIO=11 GROUP=NVIC_3 LAT=29us FLAGS=0xEE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V861 |
| V7 | `IRQ=EXTI12 PRIO=14 GROUP=NVIC_0 LAT=1us FLAGS=0x02` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V990 |
| V8 | `IRQ=EXTI7 PRIO=13 GROUP=NVIC_0 LAT=22us FLAGS=0x73` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V586 |
| V9 | `IRQ=EXTI0 PRIO=13 GROUP=NVIC_1 LAT=26us FLAGS=0x23` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V669 |
| V10 | `IRQ=EXTI0 PRIO=8 GROUP=NVIC_3 LAT=24us FLAGS=0x51` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V069 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-004-stm32-f7-porting-interrupt）：适用 Nucleo-F767ZI，主题「PLIC 与 CLIC 中断控制器」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-f7-porting-001.md)
- [上一轮同类速查表 R05](./r05-stm32-f7-porting-004.md)
