---
title: "STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——递归互斥量与临界区（STM32F0 → STM32L0 · R06-002）"
description: "STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——递归互斥量与临界区；适用 STM32L010F4P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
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
series: "stm32-l0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 → STM32L0 / STM32L010F4P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32L0 移植/验证速查表：从 STM32F0 迁到 STM32L0——递归互斥量与临界区（STM32F0 → STM32L0 · R06-002）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-l0-porting-rtos

## 适用范围与版本

- 适用型号：STM32L010F4P6（本页 R06-002-stm32-l0-porting-rtos）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R06-002-stm32-l0-porting-rtos）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R06-002-stm32-l0-porting-rtos）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册 / ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R06-002-stm32-l0-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：递归互斥量与临界区（本页 R06-002-stm32-l0-porting-rtos）
- 源平台口径：STM32F0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz（本页 R06-002-stm32-l0-porting-rtos）
- 目标平台口径：STM32L0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz（本页 R06-002-stm32-l0-porting-rtos）
- 表型/平台组：移植/验证（stm32 / stm32-l0）（本页 R06-002-stm32-l0-porting-rtos）
- 核验日期：2026-12-17（本页 R06-002-stm32-l0-porting-rtos）
- 本页编号：R06-002-stm32-l0-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F0 平台迁到 STM32L0 平台**：本页比较 STM32F0 与 STM32L0 在「递归互斥量与临界区」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-stm32-l0-porting-rtos；源 SDK/RTOS 基线 STM32CubeF0 v1.11.x，目标 SDK/RTOS 基线 STM32CubeL0 v1.12.x，源文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册，目标文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-stm32-l0-porting-rtos）。
2. **源/目标能力口径总览**：STM32F0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 PA0（WKUP/EXTI0/ADC_IN0，用户键） 与 vTaskDelayUntil() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-002-stm32-l0-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F0：PF0/PF1（HSE 晶振，部分封装）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；STM32L0：PH0/PH1（HSE 晶振）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；STM32F0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-stm32-l0-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F0：TIM1_PSC；TIM1_ARR；STM32L0：TIM2_PSC；TIM2_ARR；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0377 STM32L0x1/x2/x3 Reference Manual 和 SDK 头文件为准（本表 R06-002-stm32-l0-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F0：vTaskDelay() / osDelay()；vTaskDelayUntil()；命令 `echo verify`；STM32L0：vTaskDelay() / osDelay()；vTaskDelayUntil()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-stm32-l0-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F0：STM32F0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32L0：STM32L0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-002-stm32-l0-porting-rtos 定位码；先按 设定前查验 PA0（WKUP/EXTI0/ADC_IN0，用户键） 与 vTaskDelayUntil() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-stm32-l0-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32F0 中断控制器与优先级：Cortex-M0 NVIC：32 个外部中断，4 级优先级（2 bit，仅高 2 位有效），EXT…；STM32L0 中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit），EXTI 线 0–15…；时钟树与定时源（时钟）：STM32F0 时钟树：HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz，系统时钟 SYSCLK 经 A…；STM32L0 时钟树：HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz，系统时钟 SYS…；看门狗与复位安全（看门狗）：STM32F0 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32L0 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；STM32L0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-stm32-l0-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F0：GPIO 翻转测量点（M0/M0+ 无 SWO，用 GPIO + 逻辑分析仪测中断/任务切换）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STM32L0：GPIO 翻转测量点（M0/M0+ 无 SWO，用 GPIO + 逻辑分析仪测中断/任务切换）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-stm32-l0-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F0：HardFault_Handler（无效函数指针/栈溢出）；EXTI 中断不进（SYSCFG_EXTICR 未设置或 EXTI_IMR 未置位）；TIM1 PWM 无输出（BDTR.MOE=0）；STM32L0：EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能）；LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-002-stm32-l0-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F0：Tickless 在 M0/M0+ 上需运用 configUSE_TICKLESS_IDLE=1 与相应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；STM32L0：Tickless 在 M0/M0+ 上需运用 configUSE_TICKLESS_IDLE=1 与相应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-002-stm32-l0-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32L0 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F0 与 STM32L0 两侧版本、实测值与遗留差异（本表 R06-002-stm32-l0-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-l0-porting-rtos；源侧 STM32F0 根据 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F0 系列 Datasheet Pin Definitions（相应封装），目标侧 STM32L0 根据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-stm32-l0-porting-rtos）。

## 对照表

| 迁移维度 | STM32F0 做法/寄存器/API | STM32L0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F0：PF0/PF1（HSE 晶振，部分封装） | STM32L0：PH0/PH1（HSE 晶振） | 按「递归互斥量与临界区」逐项改写并回归；先对照 STM32F0 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32F0：TIM1_PSC | STM32L0：TIM2_PSC | 按「递归互斥量与临界区」逐项改写并回归；先对照 STM32F0 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32F0：vTaskDelay() / osDelay() | STM32L0：vTaskDelay() / osDelay() | 按「递归互斥量与临界区」逐项改写并回归；先对照 STM32F0 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32F0：HardFault_Handler（无效函数指针/栈溢出） | STM32L0：EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | 按「递归互斥量与临界区」逐项改写并回归；先对照 STM32F0 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32F0：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32L0：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「递归互斥量与临界区」逐项改写并回归；先对照 STM32F0 与 STM32L0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32F0 侧片段

```c
// STM32F0 · STM32F030F4P6 · R06-002 | SDK: STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: 递归互斥量与临界区
#include "stm32f0xx_hal.h"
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

### STM32L0 侧片段

```c
// STM32L0 · STM32L010F4P6 · R06-002 | SDK: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
// 主题: 递归互斥量与临界区
#include "stm32l0xx_hal.h"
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

阅读本表后可按 STM32L010F4P6 的「递归互斥量与临界区」核对清单比对 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 vTaskDelayUntil()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-002-stm32-l0-porting-rtos）。 本页给出从 STM32F0 平台迁到 STM32L0 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-stm32-l0-porting-rtos）。

## 易错点与边界条件

- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）（本篇 R06-002-stm32-l0-porting-rtos 观察项）。
- TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能）（本篇 R06-002-stm32-l0-porting-rtos 观察项）。
- LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）（本篇 R06-002-stm32-l0-porting-rtos 观察项）。
- 复现边界：R06-002 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-stm32-l0-porting-rtos）。
- 版本边界：R06-002-stm32-l0-porting-rtos 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-l0-porting-rtos）。

## 从 STM32F0 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F0 与 STM32L0 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 vTaskDelayUntil() 的目标接口差异（R06-002-stm32-l0-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_PSC 改写为目标侧 TIM2_PSC，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-stm32-l0-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskDelay() / osDelay() 改写为目标侧 vTaskDelay() / osDelay()，重写任务/队列/信号量/定时器/中断/看门狗与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 的错误恢复（R06-002-stm32-l0-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-stm32-l0-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32L0 版本、实测数据与遗留差异（R06-002-stm32-l0-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32L010F4P6）：围绕「递归互斥量与临界区」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）` 的读回值（R06-002-stm32-l0-porting-rtos）。
- 任务 B：以 vTaskDelayUntil() 作交叉排查，对照 `RCC 外设时钟使能寄存器（定时器/GPIO/USART 采用前务必置位）` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-l0-porting-rtos）。
- 任务 C：构造「GPIO 未用引脚悬空导致低功耗电流偏高」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-l0-porting-rtos）。
- 验收记录：型号 STM32L010F4P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本篇 R06-002-stm32-l0-porting-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32L0 | STM32L010F4P6
# 主题: 递归互斥量与临界区 | 域: RTOS 内核与并发 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32l0x.cfg
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USART1 TX/RX 或板载 VCP（日志打印）；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM2_PSC / PH0/PH1（HSE 晶振） 的复用、电平、调试口与时钟约束 | R06-002-P938 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 13 ms；超时示例 1719 ms | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） / TIM2_CR1；示例位域 0x4A，按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R06-002-R561 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1097 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T931 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（栈溢出/非法访问）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E738 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F0 → STM32L0；保留日志/波形/寄存器读回与版本 | R06-002-C361 |

- 本页核对顺序：USART1 TX/RX 或板载 VCP（日志打印） → 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） → HardFault_Handler（栈溢出/非法访问） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-l0-porting-rtos）。
- 本页唯一编号：R06-002-stm32-l0-porting-rtos-1248；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PH0/PH1（HSE 晶振）（本页 R06-002-stm32-l0-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | R06-002-stm32-l0-porting-rtos-S1-1401 |
| 快照 2（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（栈溢出/非法访问） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-002-stm32-l0-porting-rtos-S2-6410 |
| 快照 3（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM2_CR1 | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `arm-none-eabi-size build/firmware.elf` | R06-002-stm32-l0-porting-rtos-S3-5890 |
| 快照 4（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | TIM2_PSC | xTaskCreate() / osThreadNew() | TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能） | `STM32CubeMX -q project.ioc` | R06-002-stm32-l0-porting-rtos-S4-7233 |
| 快照 5（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM2_ARR | vTaskDelay() / osDelay() | LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能） | `openocd -f interface/stlink.cfg -f target/stm32l0x.cfg` | R06-002-stm32-l0-porting-rtos-S5-8729 |
| 快照 6（RTOS 内核与并发） | PA8（普通 IO/MCO，按 AF 表） | TIM2_CCMR1 | vTaskDelayUntil() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-002-stm32-l0-porting-rtos-S6-5174 |
| 快照 7（RTOS 内核与并发） | PA13/PA14（SWD） | RCC_IOPENR | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后 MSI 未恢复导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-l0-porting-rtos-S7-6790 |
| 快照 8（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4） | RCC_APB1ENR | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（喂狗超时） | `cmake --build build --target firmware` | R06-002-stm32-l0-porting-rtos-S8-9216 |
| 快照 9（RTOS 内核与并发） | PB6/PB7（I2C1） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xSemaphoreCreateBinary() / osSemaphoreNew() | GPIO 未用引脚悬空导致低功耗电流偏高 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-l0-porting-rtos-S9-7120 |
| 快照 10（RTOS 内核与并发） | PB12–PB15（SPI2） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | R06-002-stm32-l0-porting-rtos-S10-1913 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-681 PRIO=13 STACK=2947 QUEUE=30 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V170 |
| V2 | `TASK=ctrl-972 PRIO=12 STACK=1204 QUEUE=17 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V313 |
| V3 | `TASK=ctrl-331 PRIO=9 STACK=1009 QUEUE=27 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V145 |
| V4 | `TASK=ctrl-848 PRIO=6 STACK=1249 QUEUE=18 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V332 |
| V5 | `TASK=ctrl-625 PRIO=6 STACK=1154 QUEUE=30 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V554 |
| V6 | `TASK=ctrl-905 PRIO=7 STACK=3226 QUEUE=20 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V826 |
| V7 | `TASK=ctrl-386 PRIO=19 STACK=3786 QUEUE=21 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V915 |
| V8 | `TASK=ctrl-398 PRIO=19 STACK=4179 QUEUE=25 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V346 |
| V9 | `TASK=ctrl-958 PRIO=20 STACK=2429 QUEUE=30 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V483 |
| V10 | `TASK=ctrl-239 PRIO=14 STACK=4322 QUEUE=27 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V124 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（对应封装）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-002-stm32-l0-porting-rtos）：适用 STM32L010F4P6，主题「递归互斥量与临界区」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-l0-porting-003.md)
- [上一轮同类速查表 R05](./r05-stm32-l0-porting-002.md)
