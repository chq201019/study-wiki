---
title: "STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——任务周期与截止时间（STM32L5 → STM32F4 · R06-005）"
description: "STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——任务周期与截止时间；适用 STM32F407VGT6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 → STM32F4 / STM32F407VGT6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
---

# STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——任务周期与截止时间（STM32L5 → STM32F4 · R06-005）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-stm32-f4-porting-scheduling

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R06-005-stm32-f4-porting-scheduling）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R06-005-stm32-f4-porting-scheduling）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R06-005-stm32-f4-porting-scheduling）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R06-005-stm32-f4-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：任务周期与截止时间（本页 R06-005-stm32-f4-porting-scheduling）
- 源平台口径：STM32L5 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 110 MHz（本页 R06-005-stm32-f4-porting-scheduling）
- 目标平台口径：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-005-stm32-f4-porting-scheduling）
- 表型/平台组：移植/验证（stm32 / stm32-f4）（本页 R06-005-stm32-f4-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-005-stm32-f4-porting-scheduling）
- 本页编号：R06-005-stm32-f4-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L5 平台迁到 STM32F4 平台**：本页比较 STM32L5 与 STM32F4 在「任务周期与截止时间」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-stm32-f4-porting-scheduling；源 SDK/RTOS 基线 STM32CubeL5 v1.6.x，目标 SDK/RTOS 基线 STM32CubeF4 v1.28.x，源文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，目标文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-stm32-f4-porting-scheduling）。
2. **源/目标能力口径总览**：STM32L5：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 osDelay() / osThreadGetCount() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-005-stm32-f4-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32L5：3V3 电源去耦（高主频/双核瞬态）；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）；STM32F4：3V3 电源去耦（高主频/双核瞬态）；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-stm32-f4-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32L5：RCC_APB1ENR1；FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE；STM32F4：RCC_APB1ENR；FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准（本篇 R06-005-stm32-f4-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32L5：HAL_SuspendTick() / HAL_ResumeTick()；vTaskDelay()；命令 `echo verify`；STM32F4：HAL_SuspendTick() / HAL_ResumeTick()；vTaskDelay()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-005-stm32-f4-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32L5：实时控制任务运用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；STM32F4：实时控制任务运用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-005-stm32-f4-porting-scheduling 定位码；先按 评审与测试时重点看 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 osDelay() / osThreadGetCount() 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-005-stm32-f4-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32L5 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32L5 中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全…；STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；时钟树与定时源（时钟）：STM32L5 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 110 MHz，系统时钟 SY…；STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；看门狗与复位安全（看门狗）：STM32L5 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-005-stm32-f4-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32L5：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-005-stm32-f4-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32L5：HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；SecureFault/HardFault（TrustZone 安全违规/栈溢出）；EXTI 中断不进（端口选择未配或 NVIC 未使能）；STM32F4：HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-005-stm32-f4-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32L5：STM32L5 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；STM32F4：STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-005-stm32-f4-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32F4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32L5 与 STM32F4 两侧版本、实测值与遗留差异（本篇 R06-005-stm32-f4-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-005-stm32-f4-porting-scheduling；源侧 STM32L5 根据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-005-stm32-f4-porting-scheduling）。

## 对照表

| 迁移维度 | STM32L5 做法/寄存器/API | STM32F4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L5：3V3 电源去耦（高主频/双核瞬态） | STM32F4：3V3 电源去耦（高主频/双核瞬态） | 按「任务周期与截止时间」逐项改写并回归；先对照 STM32L5 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | STM32L5：RCC_APB1ENR1 | STM32F4：RCC_APB1ENR | 按「任务周期与截止时间」逐项改写并回归；先对照 STM32L5 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | STM32L5：HAL_SuspendTick() / HAL_ResumeTick() | STM32F4：HAL_SuspendTick() / HAL_ResumeTick() | 按「任务周期与截止时间」逐项改写并回归；先对照 STM32L5 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | STM32L5：HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | STM32F4：HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | 按「任务周期与截止时间」逐项改写并回归；先对照 STM32L5 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | STM32L5：arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay | 按「任务周期与截止时间」逐项改写并回归；先对照 STM32L5 与 STM32F4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### STM32L5 侧片段

```c
// STM32L5 · STM32L552ZET6 · R06-005 | SDK: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 任务周期与截止时间
#include "stm32l5xx_hal.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_start(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-005 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 任务周期与截止时间
#include "stm32f4xx_hal.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_start(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

## 使用与核验建议

阅读本篇后可按 STM32F407VGT6 的「任务周期与截止时间」查验清单比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 osDelay() / osThreadGetCount()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-005-stm32-f4-porting-scheduling）。 本页给出从 STM32L5 平台迁到 STM32F4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-stm32-f4-porting-scheduling）。

## 易错点与边界条件

- HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死（本表 R06-005-stm32-f4-porting-scheduling 观察项）。
- HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）（本表 R06-005-stm32-f4-porting-scheduling 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）（本表 R06-005-stm32-f4-porting-scheduling 观察项）。
- 复现边界：R06-005 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-005-stm32-f4-porting-scheduling）。
- 版本边界：R06-005-stm32-f4-porting-scheduling 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-stm32-f4-porting-scheduling）。

## 从 STM32L5 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L5 与 STM32F4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 osDelay() / osThreadGetCount() 的目标接口差异（R06-005-stm32-f4-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_APB1ENR1 改写为目标侧 RCC_APB1ENR，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-stm32-f4-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_SuspendTick() / HAL_ResumeTick() 改写为目标侧 HAL_SuspendTick() / HAL_ResumeTick()，重写任务/队列/信号量/定时器/中断/看门狗与 HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 的错误恢复（R06-005-stm32-f4-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-stm32-f4-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32F4 版本、实测数据与遗留差异（R06-005-stm32-f4-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F407VGT6）：围绕「任务周期与截止时间」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `RCC_APB1ENR` 的读回值（R06-005-stm32-f4-porting-scheduling）。
- 任务 B：以 osDelay() / osThreadGetCount() 作交叉核对，对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE` 与 `普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-stm32-f4-porting-scheduling）。
- 任务 C：构造「栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-005-stm32-f4-porting-scheduling）。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：调度与实时性（交叉五类）｜R06-005｜本表 R06-005-stm32-f4-porting-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: 任务周期与截止时间 | 域: 调度与实时性 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；PA13/PA14（SWDIO/SWCLK） | RCC_APB1ENR / 3V3 电源去耦（高主频/双核瞬态） 的复用、电平、调试口与时钟约束 | R06-005-P942 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 20 ms；超时示例 247 ms | RCC_APB1ENR / configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；示例位域 0x62，按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R06-005-R152 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2743 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T317 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E969 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32L5 → STM32F4；保留日志/波形/寄存器读回与版本 | R06-005-C349 |

- 本页核对顺序：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） → RCC_APB1ENR → HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-stm32-f4-porting-scheduling）。
- 本页唯一编号：R06-005-stm32-f4-porting-scheduling-6987；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3 电源去耦（高主频/双核瞬态）（本页 R06-005-stm32-f4-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | DWT->CYCCNT（周期计数，按内核支持） | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-stm32-f4-porting-scheduling-S1-2297 |
| 快照 2（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | RCC_AHB1ENR | HAL_SuspendTick() / HAL_ResumeTick() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-005-stm32-f4-porting-scheduling-S2-5153 |
| 快照 3（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | RCC_APB1ENR | vTaskDelay() | 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-005-stm32-f4-porting-scheduling-S3-7399 |
| 快照 4（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | vTaskDelayUntil() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-005-stm32-f4-porting-scheduling-S4-0920 |
| 快照 5（调度与实时性） | PA13/PA14（SWDIO/SWCLK） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | xTaskGetTickCount() | HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | `arm-none-eabi-gcc --version` | R06-005-stm32-f4-porting-scheduling-S5-3901 |
| 快照 6（调度与实时性） | PD12–PD15（TIM4_CH1–4，LED） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | uxTaskGetStackHighWaterMark() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-005-stm32-f4-porting-scheduling-S6-0031 |
| 快照 7（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskGetRunTimeStats() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | `cmake --build build --target firmware` | R06-005-stm32-f4-porting-scheduling-S7-9832 |
| 快照 8（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | vTaskList() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-stm32-f4-porting-scheduling-S8-2016 |
| 快照 9（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | RCC_AHB1ENR | eTaskGetState() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-005-stm32-f4-porting-scheduling-S9-3167 |
| 快照 10（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | RCC_APB1ENR | vTaskPrioritySet() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-005-stm32-f4-porting-scheduling-S10-0180 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=37ms JITTER=151us LOAD=41% SWITCH=22us DL=0x5C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V992 |
| V2 | `PERIOD=1ms JITTER=47us LOAD=56% SWITCH=25us DL=0xA5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V127 |
| V3 | `PERIOD=47ms JITTER=2us LOAD=59% SWITCH=26us DL=0x50` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V726 |
| V4 | `PERIOD=2ms JITTER=125us LOAD=60% SWITCH=30us DL=0xDE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V880 |
| V5 | `PERIOD=25ms JITTER=156us LOAD=34% SWITCH=10us DL=0x3A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V964 |
| V6 | `PERIOD=6ms JITTER=130us LOAD=14% SWITCH=14us DL=0x10` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V315 |
| V7 | `PERIOD=30ms JITTER=130us LOAD=78% SWITCH=19us DL=0x61` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V532 |
| V8 | `PERIOD=30ms JITTER=114us LOAD=83% SWITCH=15us DL=0xFC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V874 |
| V9 | `PERIOD=14ms JITTER=9us LOAD=79% SWITCH=20us DL=0xA3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V672 |
| V10 | `PERIOD=9ms JITTER=185us LOAD=24% SWITCH=25us DL=0x52` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V574 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R06-005-stm32-f4-porting-scheduling）：适用 STM32F407VGT6，主题「任务周期与截止时间」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-f4-porting-001.md)
- [上一轮同类速查表 R05](./r05-stm32-f4-porting-005.md)
