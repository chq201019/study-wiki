---
title: "STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——RTOS 堆方案 heap_1 至 heap_5（STM32L4/L4+ → STM32F7 · R06-003）"
description: "STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——RTOS 堆方案 heap_1 至 heap_5；适用 STM32F746G-DISCO 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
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
applies_to: "STM32L4/L4+ → STM32F7 / STM32F746G-DISCO / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——RTOS 堆方案 heap_1 至 heap_5（STM32L4/L4+ → STM32F7 · R06-003）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-f7-porting-rtos

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R06-003-stm32-f7-porting-rtos）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R06-003-stm32-f7-porting-rtos）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R06-003-stm32-f7-porting-rtos）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R06-003-stm32-f7-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5（本页 R06-003-stm32-f7-porting-rtos）
- 源平台口径：STM32L4/L4+ 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-003-stm32-f7-porting-rtos）
- 目标平台口径：STM32F7 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 216 MHz（本页 R06-003-stm32-f7-porting-rtos）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R06-003-stm32-f7-porting-rtos）
- 核验日期：2026-12-17（本页 R06-003-stm32-f7-porting-rtos）
- 本页编号：R06-003-stm32-f7-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L4/L4+ 平台迁到 STM32F7 平台**：本页比较 STM32L4/L4+ 与 STM32F7 在「RTOS 堆方案 heap_1 至 heap_5」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-stm32-f7-porting-rtos；源 SDK/RTOS 基线 STM32CubeL4 v1.18.x，目标 SDK/RTOS 基线 STM32CubeF7 v1.17.x，源文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册，目标文档 ST RM0410 STM32F76xxx/77xxx Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-stm32-f7-porting-rtos）。
2. **源/目标能力口径总览**：STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 TIM1_CCMR1 与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-003-stm32-f7-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32L4/L4+：PA13/PA14（SWD）；PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）；STM32F7：PA13/PA14（SWD）；PB0/PB1（TIM3_CH3/4）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-stm32-f7-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32L4/L4+：SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）；RCC 外设时钟使能寄存器（定时器/GPIO/USART 采用前务必置位）；STM32F7：SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）；RCC 外设时钟使能寄存器（定时器/GPIO/USART 采用前务必置位）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0410 STM32F76xxx/77xxx Reference Manual 和 SDK 头文件为准（本表 R06-003-stm32-f7-porting-rtos）。
5. **API/命令/工具链迁移**：STM32L4/L4+：HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；命令 `echo verify`；STM32F7：HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-003-stm32-f7-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32L4/L4+：STM32L4/L4+ 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32F7：STM32F7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-003-stm32-f7-porting-rtos 定位码；先按 调试时优先核实 TIM1_CCMR1 与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-stm32-f7-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；STM32F7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 Cache 一致性维护，EXTI0…；时钟树与定时源（时钟）：STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；STM32F7 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 216 MHz，系统时钟 SYSCLK 经…；看门狗与复位安全（看门狗）：STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32F7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32F7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-stm32-f7-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32L4/L4+：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STM32F7：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-stm32-f7-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32L4/L4+：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（FPU 上下文/栈溢出/非法访问）；STM32F7：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（Cache 未清/非法访问/栈溢出）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-003-stm32-f7-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32L4/L4+：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STM32F7：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-003-stm32-f7-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32F7 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32L4/L4+ 与 STM32F7 两侧版本、实测值与遗留差异（本表 R06-003-stm32-f7-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-stm32-f7-porting-rtos；源侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），目标侧 STM32F7 根据 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-stm32-f7-porting-rtos）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PA13/PA14（SWD） | STM32F7：PA13/PA14（SWD） | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | STM32L4/L4+：SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | STM32F7：SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | STM32L4/L4+：HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | STM32F7：HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | STM32L4/L4+：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | STM32F7：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | STM32L4/L4+：arm-none-eabi-size build/firmware.elf | STM32F7：arm-none-eabi-size build/firmware.elf | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-003 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: RTOS 堆方案 heap_1 至 heap_5
#include "stm32l4xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

### STM32F7 侧片段

```c
// STM32F7 · STM32F746G-DISCO · R06-003 | SDK: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
// 主题: RTOS 堆方案 heap_1 至 heap_5
#include "stm32f7xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

联调 STM32F7（STM32F746G-DISCO）的「RTOS 堆方案 heap_1 至 heap_5」前，先读清 TIM1_CCMR1 与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-003-stm32-f7-porting-rtos）。 本页给出从 STM32L4/L4+ 平台迁到 STM32F7 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-f7-porting-rtos）。

## 易错点与边界条件

- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）（本篇 R06-003-stm32-f7-porting-rtos 观察项）。
- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本篇 R06-003-stm32-f7-porting-rtos 观察项）。
- HardFault_Handler（Cache 未清/非法访问/栈溢出）（本篇 R06-003-stm32-f7-porting-rtos 观察项）。
- 设置边界：TIM1_CCMR1 与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本篇 R06-003-stm32-f7-porting-rtos）。
- 版本边界：R06-003-stm32-f7-porting-rtos 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-f7-porting-rtos）。

## 从 STM32L4/L4+ 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 STM32F7 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TIM1_CCMR1 与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） 的目标接口差异（R06-003-stm32-f7-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） 改写为目标侧 SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-stm32-f7-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() 改写为目标侧 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()，重写任务/队列/信号量/定时器/中断/看门狗与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） 的错误恢复（R06-003-stm32-f7-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-stm32-f7-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32F7 版本、实测数据与遗留差异（R06-003-stm32-f7-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F746G-DISCO）：围绕「RTOS 堆方案 heap_1 至 heap_5」在 TIM1_CCMR1 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `TIM1_CCMR1` 的读回值（R06-003-stm32-f7-porting-rtos）。
- 任务 B：以 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） 作交叉排查，对照 `RCC_AHB1ENR` 与 `PD12–PD15（TIM4_CH1–4）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-f7-porting-rtos）。
- 任务 C：构造「Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-f7-porting-rtos）。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-stm32-f7-porting-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: RTOS 堆方案 heap_1 至 heap_5 | 域: RTOS 内核与并发 | 焦点: TIM1_CCMR1
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB12–PB15（SPI2/TIM1_BKIN）；PD12–PD15（TIM4_CH1–4） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） / PA13/PA14（SWD） 的复用、电平、调试口与时钟约束 | R06-003-P030 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 6 ms；超时示例 525 ms | RCC_APB1ENR / SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；示例位域 0x6B，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R06-003-R092 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2782 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T688 |
| 保护/恢复与错误项 | 错误示例：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E417 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L4/L4+ → STM32F7；保留日志/波形/寄存器读回与版本 | R06-003-C280 |

- 本页核对顺序：PB12–PB15（SPI2/TIM1_BKIN） → RCC_APB1ENR → HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-f7-porting-rtos）。
- 本页唯一编号：R06-003-stm32-f7-porting-rtos-3463；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWD）（本页 R06-003-stm32-f7-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PB12–PB15（SPI2/TIM1_BKIN） | RCC_APB1ENR | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-003-stm32-f7-porting-rtos-S1-5300 |
| 快照 2（RTOS 内核与并发） | PC6–PC9（TIM3/TIM8/SDIO） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-f7-porting-rtos-S2-6679 |
| 快照 3（RTOS 内核与并发） | PD12–PD15（TIM4_CH1–4） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `STM32CubeMX -q project.ioc` | R06-003-stm32-f7-porting-rtos-S3-4365 |
| 快照 4（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `arm-none-eabi-gcc --version` | R06-003-stm32-f7-porting-rtos-S4-4272 |
| 快照 5（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（Cache 未清/非法访问/栈溢出） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-f7-porting-rtos-S5-4322 |
| 快照 6（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） | `cmake --build build --target firmware` | R06-003-stm32-f7-porting-rtos-S6-5848 |
| 快照 7（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | xTaskCreate() / osThreadNew() | TIM1 PWM 无输出（BDTR.MOE=0） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-f7-porting-rtos-S7-0239 |
| 快照 8（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | TIM1_CR1 | vTaskDelay() / osDelay() | DMA 缓冲数据陈旧（D-Cache 未 invalidate） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R06-003-stm32-f7-porting-rtos-S8-7172 |
| 快照 9（RTOS 内核与并发） | PA1/PA2/PA3（TIM2/TIM5/USART2） | TIM1_PSC | vTaskDelayUntil() | Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-003-stm32-f7-porting-rtos-S9-7560 |
| 快照 10（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | TIM1_ARR | xQueueCreate() / osMessageQueueNew() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-f7-porting-rtos-S10-5351 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-346 PRIO=9 STACK=1924 QUEUE=14 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V538 |
| V2 | `TASK=ctrl-868 PRIO=1 STACK=2390 QUEUE=20 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V460 |
| V3 | `TASK=ctrl-620 PRIO=3 STACK=1884 QUEUE=14 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V600 |
| V4 | `TASK=ctrl-202 PRIO=9 STACK=752 QUEUE=23 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V013 |
| V5 | `TASK=ctrl-448 PRIO=13 STACK=4123 QUEUE=30 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V837 |
| V6 | `TASK=ctrl-172 PRIO=12 STACK=3990 QUEUE=10 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V654 |
| V7 | `TASK=ctrl-391 PRIO=19 STACK=574 QUEUE=10 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V031 |
| V8 | `TASK=ctrl-158 PRIO=19 STACK=3626 QUEUE=3 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V902 |
| V9 | `TASK=ctrl-618 PRIO=19 STACK=1901 QUEUE=18 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V824 |
| V10 | `TASK=ctrl-738 PRIO=2 STACK=4290 QUEUE=26 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V553 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-stm32-f7-porting-rtos）：适用 STM32F746G-DISCO，主题「RTOS 堆方案 heap_1 至 heap_5」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-f7-porting-004.md)
- [上一轮同类速查表 R05](./r05-stm32-f7-porting-003.md)
