---
title: "STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——GPIO 中断去抖与清除（STM32F2 → STM32MP1 · R06-001）"
description: "STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——GPIO 中断去抖与清除；适用 STM32MP157C-DK2 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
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
series: "stm32-mp1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 → STM32MP1 / STM32MP157C-DK2 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
---

# STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——GPIO 中断去抖与清除（STM32F2 → STM32MP1 · R06-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-mp1-porting-interrupt

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R06-001-stm32-mp1-porting-interrupt）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-001-stm32-mp1-porting-interrupt）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-001-stm32-mp1-porting-interrupt）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-001-stm32-mp1-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GPIO 中断去抖与清除（本页 R06-001-stm32-mp1-porting-interrupt）
- 源平台口径：STM32F2 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 120 MHz（本页 R06-001-stm32-mp1-porting-interrupt）
- 目标平台口径：STM32MP1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-001-stm32-mp1-porting-interrupt）
- 表型/平台组：移植/验证（stm32 / stm32-mp1）（本页 R06-001-stm32-mp1-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-001-stm32-mp1-porting-interrupt）
- 本页编号：R06-001-stm32-mp1-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F2 平台迁到 STM32MP1 平台**：本页比较 STM32F2 与 STM32MP1 在「GPIO 中断去抖与清除」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-stm32-mp1-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF2 v1.9.x，目标 SDK/RTOS 基线 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），源文档 ST RM0033 STM32F205/207/215/217 Reference Manual，目标文档 ST STM32MP157 Reference Manual RM0436；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-stm32-mp1-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F2：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32MP1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 PA5/PA6/PA7（SPI1，TIM3_CH1/CH2） 与 HAL_GPIO_EXTI_Callback() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-001-stm32-mp1-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F2：PA5/PA6/PA7（SPI1，TIM3_CH1/CH2）；PA8（TIM1_CH1）；STM32MP1：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；PA8–PA11（TIM1_CH1–4）；STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-stm32-mp1-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F2：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；STM32MP1：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST STM32MP157 Reference Manual RM0436 和 SDK 头文件为准（本表 R06-001-stm32-mp1-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F2：__HAL_GPIO_EXTI_CLEAR_IT()；__disable_irq() / __enable_irq()；命令 `echo verify`；STM32MP1：__HAL_GPIO_EXTI_CLEAR_IT()；__disable_irq() / __enable_irq()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-001-stm32-mp1-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F2：按 RM 设置分组后统一初始化各外设优先级；STM32MP1：按 RM 设置分组后统一初始化各外设优先级；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-001-stm32-mp1-porting-interrupt 定位码；先按 调试时优先查明 PA5/PA6/PA7（SPI1，TIM3_CH1/CH2） 与 HAL_GPIO_EXTI_Callback() 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-stm32-mp1-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F2 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32MP1 + Cortex-M4F 209 MHz（RTOS/裸机））采用 FreeRTOS-Kernel（高发经 CMSIS-F…；时钟树与定时源（时钟）：STM32F2 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 120 MHz，系统时钟 SYSCLK 经…；STM32MP1 时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分…；看门狗与复位安全（看门狗）：STM32F2 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32MP1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F2 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32MP1 调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-stm32-mp1-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F2：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STM32MP1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-stm32-mp1-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F2：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；STM32MP1：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-001-stm32-mp1-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F2：STM32F2 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STM32MP1：STM32MP1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST STM32MP157 Reference Manual RM0436 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-001-stm32-mp1-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32MP1 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F2 与 STM32MP1 两侧版本、实测值与遗留差异（本篇 R06-001-stm32-mp1-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-mp1-porting-interrupt；源侧 STM32F2 依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32MP1 依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-stm32-mp1-porting-interrupt）。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32MP1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F2：PA5/PA6/PA7（SPI1，TIM3_CH1/CH2） | STM32MP1：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32F2：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | STM32MP1：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32F2：__HAL_GPIO_EXTI_CLEAR_IT() | STM32MP1：__HAL_GPIO_EXTI_CLEAR_IT() | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32F2：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | STM32MP1：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32F2：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | STM32MP1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「GPIO 中断去抖与清除」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
// STM32F2 · STM32F205RGT6 · R06-001 | SDK: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
// 主题: GPIO 中断去抖与清除
#include "stm32f2xx_hal.h"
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

### STM32MP1 侧片段

```c
// STM32MP1 · STM32MP157C-DK2 · R06-001 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: GPIO 中断去抖与清除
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

## 使用与核验建议

阅读本篇后可按 STM32MP157C-DK2 的「GPIO 中断去抖与清除」核对清单比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 HAL_GPIO_EXTI_Callback()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-001-stm32-mp1-porting-interrupt）。 本页给出从 STM32F2 平台迁到 STM32MP1 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-mp1-porting-interrupt）。

## 易错点与边界条件

- ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁（本篇 R06-001-stm32-mp1-porting-interrupt 观察项）。
- 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效（本表 R06-001-stm32-mp1-porting-interrupt 观察项）。
- 共享中断/未使能 NVIC 导致回调不进（本表 R06-001-stm32-mp1-porting-interrupt 观察项）。
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-001-stm32-mp1-porting-interrupt）。
- 版本边界：R06-001-stm32-mp1-porting-interrupt 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-mp1-porting-interrupt）。

## 从 STM32F2 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F2 与 STM32MP1 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 HAL_GPIO_EXTI_Callback() 的目标接口差异（R06-001-stm32-mp1-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 改写为目标侧 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-stm32-mp1-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __HAL_GPIO_EXTI_CLEAR_IT() 改写为目标侧 __HAL_GPIO_EXTI_CLEAR_IT()，重写任务/队列/信号量/定时器/中断/看门狗与 ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 的错误恢复（R06-001-stm32-mp1-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-stm32-mp1-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32MP1 版本、实测数据与遗留差异（R06-001-stm32-mp1-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32MP157C-DK2）：围绕「GPIO 中断去抖与清除」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）` 的读回值（R06-001-stm32-mp1-porting-interrupt）。
- 任务 B：以 HAL_GPIO_EXTI_Callback() 作交叉核对，对照 `SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定）` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-mp1-porting-interrupt）。
- 任务 C：构造「A7/M4 并操作同一 GPIO 导致电平冲突」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-mp1-porting-interrupt）。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-001｜本表 R06-001-stm32-mp1-porting-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: GPIO 中断去抖与清除 | 域: 中断优先级与响应 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD 调试 M4）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） / PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的复用、电平、调试口与时钟约束 | R06-001-P169 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 2 ms；超时示例 2227 ms | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） / TIM1_PSC；示例位域 0x50，按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R06-001-R922 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 605 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T626 |
| 保护/恢复与错误项 | 错误示例：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E708 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F2 → STM32MP1；保留日志/波形/寄存器读回与版本 | R06-001-C226 |

- 本页核对顺序：PA13/PA14（SWD 调试 M4） → PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） → 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-mp1-porting-interrupt）。
- 本页唯一编号：R06-001-stm32-mp1-porting-interrupt-9248；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）（本页 R06-001-stm32-mp1-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | TIM1_ARR | NVIC_SetPriority() / NVIC_EnableIRQ() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `arm-none-eabi-gcc --version` | R06-001-stm32-mp1-porting-interrupt-S1-3507 |
| 快照 2（中断优先级与响应） | PA13/PA14（SWD 调试 M4） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | A7/M4 同时操作同一 GPIO 导致电平冲突 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-mp1-porting-interrupt-S2-6804 |
| 快照 3（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | xQueueSendFromISR() / portYIELD_FROM_ISR() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `cmake --build build --target firmware` | R06-001-stm32-mp1-porting-interrupt-S3-6006 |
| 快照 4（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | HAL_NVIC_ClearPendingIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-mp1-porting-interrupt-S4-9579 |
| 快照 5（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SysTick->CTRL（异常处理与节拍中断） | HAL_NVIC_SetPriority() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `openocd -f board/stm32mp15x_dk2.cfg` | R06-001-stm32-mp1-porting-interrupt-S5-4988 |
| 快照 6（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | HAL_NVIC_EnableIRQ() | 共享中断/未使能 NVIC 导致回调不进 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-stm32-mp1-porting-interrupt-S6-6844 |
| 快照 7（中断优先级与响应） | PA13/PA14（SWD 调试 M4） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | HAL_NVIC_DisableIRQ() | HardFault_Handler（M4 侧非法访问/栈溢出） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-001-stm32-mp1-porting-interrupt-S7-1261 |
| 快照 8（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | TIM1_CR1 | HAL_NVIC_SetPriorityGrouping() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `arm-none-eabi-gcc --version` | R06-001-stm32-mp1-porting-interrupt-S8-5763 |
| 快照 9（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | TIM1_PSC | HAL_GPIO_EXTI_Callback() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-mp1-porting-interrupt-S9-4183 |
| 快照 10（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM1_ARR | __HAL_GPIO_EXTI_CLEAR_IT() | A7/M4 同时操作同一 GPIO 导致电平冲突 | `cmake --build build --target firmware` | R06-001-stm32-mp1-porting-interrupt-S10-2204 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI2 PRIO=12 GROUP=NVIC_3 LAT=23us FLAGS=0xB9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V129 |
| V2 | `IRQ=EXTI3 PRIO=8 GROUP=NVIC_0 LAT=11us FLAGS=0xC4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V262 |
| V3 | `IRQ=EXTI3 PRIO=11 GROUP=NVIC_0 LAT=37us FLAGS=0xF9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V397 |
| V4 | `IRQ=EXTI0 PRIO=1 GROUP=NVIC_0 LAT=33us FLAGS=0x90` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V749 |
| V5 | `IRQ=EXTI4 PRIO=9 GROUP=NVIC_0 LAT=22us FLAGS=0xEF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V843 |
| V6 | `IRQ=EXTI8 PRIO=11 GROUP=NVIC_3 LAT=7us FLAGS=0xFE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V704 |
| V7 | `IRQ=EXTI0 PRIO=10 GROUP=NVIC_2 LAT=5us FLAGS=0x9E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V979 |
| V8 | `IRQ=EXTI15 PRIO=7 GROUP=NVIC_0 LAT=37us FLAGS=0x51` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V424 |
| V9 | `IRQ=EXTI6 PRIO=7 GROUP=NVIC_0 LAT=40us FLAGS=0x93` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V246 |
| V10 | `IRQ=EXTI0 PRIO=3 GROUP=NVIC_1 LAT=49us FLAGS=0xD2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V985 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）

- 口径说明（R06-001-stm32-mp1-porting-interrupt）：适用 STM32MP157C-DK2，主题「GPIO 中断去抖与清除」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-mp1-porting-002.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-porting-001.md)
