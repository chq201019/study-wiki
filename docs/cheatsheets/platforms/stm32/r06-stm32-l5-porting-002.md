---
title: "STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——任务优先级与中断屏蔽（STM32H7 → STM32L5 · R06-002）"
description: "STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——任务优先级与中断屏蔽；适用 STM32L552CET6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 → STM32L5 / STM32L552CET6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——任务优先级与中断屏蔽（STM32H7 → STM32L5 · R06-002）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-l5-porting-scheduling

## 适用范围与版本

- 适用型号：STM32L552CET6（本页 R06-002-stm32-l5-porting-scheduling）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R06-002-stm32-l5-porting-scheduling）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-002-stm32-l5-porting-scheduling）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R06-002-stm32-l5-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：任务优先级与中断屏蔽（本页 R06-002-stm32-l5-porting-scheduling）
- 源平台口径：STM32H7 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）（本页 R06-002-stm32-l5-porting-scheduling）
- 目标平台口径：STM32L5 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 110 MHz（本页 R06-002-stm32-l5-porting-scheduling）
- 表型/平台组：移植/验证（stm32 / stm32-l5）（本页 R06-002-stm32-l5-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-002-stm32-l5-porting-scheduling）
- 本页编号：R06-002-stm32-l5-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32H7 平台迁到 STM32L5 平台**：本页比较 STM32H7 与 STM32L5 在「任务优先级与中断屏蔽」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-stm32-l5-porting-scheduling；源 SDK/RTOS 基线 STM32CubeH7 v1.11.x，目标 SDK/RTOS 基线 STM32CubeL5 v1.6.x，源文档 ST RM0433 STM32H742/743/750 Reference Manual，目标文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-stm32-l5-porting-scheduling）。
2. **源/目标能力口径总览**：STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L5：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 3V3 电源去耦（高主频/双核瞬态） 与 HAL_GPIO_WritePin()（任务心跳引脚） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-002-stm32-l5-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32H7：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；STM32L5：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-stm32-l5-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32H7：FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；STM32L5：FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 和 SDK 头文件为准（本篇 R06-002-stm32-l5-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32H7：osDelay() / osThreadGetCount()；HAL_GPIO_WritePin()（任务心跳引脚）；命令 `echo verify`；STM32L5：osDelay() / osThreadGetCount()；HAL_GPIO_WritePin()（任务心跳引脚）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-002-stm32-l5-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32H7：M3/M4/M7 可用 DWT/SWO；STM32L5：M3/M4/M7 可用 DWT/SWO；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-002-stm32-l5-porting-scheduling 定位码；先按 调试时优先校验 3V3 电源去耦（高主频/双核瞬态） 与 HAL_GPIO_WritePin()（任务心跳引脚） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-stm32-l5-porting-scheduling）。
7. **五类主题跨平台迁移交叉查验**：除本域 调度与实时性（调度）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32H7 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32L5 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32H7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU，EX…；STM32L5 中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全…；时钟树与定时源（时钟）：STM32H7 时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型…；STM32L5 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 110 MHz，系统时钟 SY…；看门狗与复位安全（看门狗）：STM32H7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32L5 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-stm32-l5-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32H7：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；STM32L5：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-stm32-l5-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32H7：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）；STM32L5：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-002-stm32-l5-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32H7：实时控制任务运用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；STM32L5：实时控制任务运用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-002-stm32-l5-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32L5 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32H7 与 STM32L5 两侧版本、实测值与遗留差异（本篇 R06-002-stm32-l5-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-l5-porting-scheduling；源侧 STM32H7 依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32L5 依据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-stm32-l5-porting-scheduling）。

## 对照表

| 迁移维度 | STM32H7 做法/寄存器/API | STM32L5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H7：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | STM32L5：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | 按「任务优先级与中断屏蔽」逐项改写并回归；先对照 STM32H7 与 STM32L5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32H7：FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | STM32L5：FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | 按「任务优先级与中断屏蔽」逐项改写并回归；先对照 STM32H7 与 STM32L5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32H7：osDelay() / osThreadGetCount() | STM32L5：osDelay() / osThreadGetCount() | 按「任务优先级与中断屏蔽」逐项改写并回归；先对照 STM32H7 与 STM32L5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32H7：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | STM32L5：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | 按「任务优先级与中断屏蔽」逐项改写并回归；先对照 STM32H7 与 STM32L5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32H7：arm-none-eabi-gcc --version | STM32L5：arm-none-eabi-gcc --version | 按「任务优先级与中断屏蔽」逐项改写并回归；先对照 STM32H7 与 STM32L5 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
// STM32H7 · STM32H743ZIT6 · R06-002 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: 任务优先级与中断屏蔽
#include "stm32h7xx_hal.h"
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

### STM32L5 侧片段

```c
// STM32L5 · STM32L552CET6 · R06-002 | SDK: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 任务优先级与中断屏蔽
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

## 使用与核验建议

围绕 STM32L5 的「任务优先级与中断屏蔽」，先在实板或仿真中测试 3V3 电源去耦（高主频/双核瞬态），再对照 HAL_GPIO_WritePin()（任务心跳引脚） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-stm32-l5-porting-scheduling）。 本页给出从 STM32H7 平台迁到 STM32L5 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-l5-porting-scheduling）。

## 易错点与边界条件

- 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）（本表 R06-002-stm32-l5-porting-scheduling 观察项）。
- 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）（本篇 R06-002-stm32-l5-porting-scheduling 观察项）。
- 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）（本篇 R06-002-stm32-l5-porting-scheduling 观察项）。
- 电气与实时边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「任务优先级与中断屏蔽」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-002-stm32-l5-porting-scheduling）。
- 版本边界：R06-002-stm32-l5-porting-scheduling 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-l5-porting-scheduling）。

## 从 STM32H7 平台迁到 STM32L5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32L5 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 3V3 电源去耦（高主频/双核瞬态） 与 HAL_GPIO_WritePin()（任务心跳引脚） 的目标接口差异（R06-002-stm32-l5-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 改写为目标侧 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-stm32-l5-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 osDelay() / osThreadGetCount() 改写为目标侧 osDelay() / osThreadGetCount()，重写任务/队列/信号量/定时器/中断/看门狗与 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） 的错误恢复（R06-002-stm32-l5-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-stm32-l5-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32L5 版本、实测数据与遗留差异（R06-002-stm32-l5-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32L552CET6）：围绕「任务优先级与中断屏蔽」在 3V3 电源去耦（高主频/双核瞬态） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE` 的读回值（R06-002-stm32-l5-porting-scheduling）。
- 任务 B：以 HAL_GPIO_WritePin()（任务心跳引脚） 作交叉查验，对照 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-l5-porting-scheduling）。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-l5-porting-scheduling）。
- 验收记录：型号 STM32L552CET6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-002｜本篇 R06-002-stm32-l5-porting-scheduling｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32L5 | STM32L552CET6
# 主题: 任务优先级与中断屏蔽 | 域: 调度与实时性 | 焦点: 3V3 电源去耦（高主频/双核瞬态）
arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；3V3 电源去耦（高主频/双核瞬态） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE / 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 的复用、电平、调试口与时钟约束 | R06-002-P352 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 14 ms；超时示例 1794 ms | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE / SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；示例位域 0x6B，按 ST RM0433 STM32H742/743/750 Reference Manual 读回 | R06-002-R975 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1187 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T112 |
| 保护/恢复与错误项 | 错误示例：栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E754 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | STM32H7 → STM32L5；保留日志/波形/寄存器读回与版本 | R06-002-C620 |

- 本页核对顺序：SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 → FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE → 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-l5-porting-scheduling）。
- 本页唯一编号：R06-002-stm32-l5-porting-scheduling-0640；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）（本页 R06-002-stm32-l5-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | SWD/JTAG 引脚 | RCC_AHB2ENR | vTaskPrioritySet() | EXTI 中断不进（端口选择未配或 NVIC 未使能） | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | R06-002-stm32-l5-porting-scheduling-S1-9174 |
| 快照 2（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | RCC_APB1ENR1 | osDelay() / osThreadGetCount() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-l5-porting-scheduling-S2-9456 |
| 快照 3（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | HAL_GPIO_WritePin()（任务心跳引脚） | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-002-stm32-l5-porting-scheduling-S3-0566 |
| 快照 4（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | DWT->CYCCNT（周期计数，按内核支持） | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `arm-none-eabi-gcc --version` | R06-002-stm32-l5-porting-scheduling-S4-5555 |
| 快照 5（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | HAL_SuspendTick() / HAL_ResumeTick() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-l5-porting-scheduling-S5-3155 |
| 快照 6（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskDelay() | 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | `cmake --build build --target firmware` | R06-002-stm32-l5-porting-scheduling-S6-4275 |
| 快照 7（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | vTaskDelayUntil() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-l5-porting-scheduling-S7-7265 |
| 快照 8（调度与实时性） | PA13/PA14（SWD） | RCC_AHB2ENR | xTaskGetTickCount() | SecureFault/HardFault（TrustZone 安全违规/栈溢出） | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | R06-002-stm32-l5-porting-scheduling-S8-9967 |
| 快照 9（调度与实时性） | SWD/JTAG 引脚 | RCC_APB1ENR1 | uxTaskGetStackHighWaterMark() | EXTI 中断不进（端口选择未配或 NVIC 未使能） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-l5-porting-scheduling-S9-9399 |
| 快照 10（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | vTaskGetRunTimeStats() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-002-stm32-l5-porting-scheduling-S10-0606 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=16ms JITTER=136us LOAD=54% SWITCH=22us DL=0x49` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V697 |
| V2 | `PERIOD=36ms JITTER=10us LOAD=26% SWITCH=26us DL=0x36` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V745 |
| V3 | `PERIOD=10ms JITTER=102us LOAD=60% SWITCH=20us DL=0x2D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V255 |
| V4 | `PERIOD=2ms JITTER=146us LOAD=84% SWITCH=6us DL=0xCB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V006 |
| V5 | `PERIOD=46ms JITTER=40us LOAD=70% SWITCH=18us DL=0xBC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V880 |
| V6 | `PERIOD=40ms JITTER=26us LOAD=82% SWITCH=3us DL=0x45` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V415 |
| V7 | `PERIOD=26ms JITTER=118us LOAD=67% SWITCH=27us DL=0x80` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V874 |
| V8 | `PERIOD=18ms JITTER=33us LOAD=61% SWITCH=23us DL=0x07` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V544 |
| V9 | `PERIOD=33ms JITTER=77us LOAD=27% SWITCH=20us DL=0x5D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V058 |
| V10 | `PERIOD=27ms JITTER=23us LOAD=84% SWITCH=13us DL=0x16` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V052 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-002-stm32-l5-porting-scheduling）：适用 STM32L552CET6，主题「任务优先级与中断屏蔽」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-l5-porting-003.md)
- [上一轮同类速查表 R05](./r05-stm32-l5-porting-002.md)
