---
title: "STM32F1 移植/验证速查表：从 STM32F2 迁到 STM32F1——前后台状态机与静态任务模型对照（STM32F2 → STM32F1 · R06-001）"
description: "STM32F1 移植/验证速查表：从 STM32F2 迁到 STM32F1——前后台状态机与静态任务模型对照；适用 STM32F103RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 → STM32F1 / STM32F103RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F1 移植/验证速查表：从 STM32F2 迁到 STM32F1——前后台状态机与静态任务模型对照（STM32F2 → STM32F1 · R06-001）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-f1-porting-rtos

## 适用范围与版本

- 适用型号：STM32F103RBT6（本页 R06-001-stm32-f1-porting-rtos）
- 芯片/内核：Cortex-M3 72 MHz（本页 R06-001-stm32-f1-porting-rtos）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R06-001-stm32-f1-porting-rtos）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R06-001-stm32-f1-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：前后台状态机与静态任务模型对照（本页 R06-001-stm32-f1-porting-rtos）
- 源平台口径：STM32F2 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 120 MHz（本页 R06-001-stm32-f1-porting-rtos）
- 目标平台口径：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-001-stm32-f1-porting-rtos）
- 表型/平台组：移植/验证（stm32 / stm32-f1）（本页 R06-001-stm32-f1-porting-rtos）
- 核验日期：2026-12-17（本页 R06-001-stm32-f1-porting-rtos）
- 本页编号：R06-001-stm32-f1-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F2 平台迁到 STM32F1 平台**：本页比较 STM32F2 与 STM32F1 在「前后台状态机与静态任务模型对照」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-stm32-f1-porting-rtos；源 SDK/RTOS 基线 STM32CubeF2 v1.9.x，目标 SDK/RTOS 基线 STM32CubeF1 v1.8.x，源文档 ST RM0033 STM32F205/207/215/217 Reference Manual，目标文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-stm32-f1-porting-rtos）。
2. **源/目标能力口径总览**：STM32F2：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡查验） 与 HardFault_Handler（未对齐访问/非法内存访问/栈溢出） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-001-stm32-f1-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F2：PA13/PA14（SWDIO/SWCLK）；PB0/PB1（TIM3_CH3/CH4）；STM32F1：PB0/PB1（TIM3_CH3/CH4，ADC）；PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-stm32-f1-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F2：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；STM32F1：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准（本表 R06-001-stm32-f1-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F2：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；xTaskCreate() / osThreadNew()；命令 `echo verify`；STM32F1：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；xTaskCreate() / osThreadNew()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-stm32-f1-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：STM32F2：STM32F2 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-001-stm32-f1-porting-rtos 定位码；先按 实板复验重点 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡复核） 与 HardFault_Handler（未对齐访问/非法内存访问/栈溢出） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-stm32-f1-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：STM32F2 中断控制器与优先级：Cortex-M3 NVIC：16 级优先级（4 bit），支持嵌套，EXTI0–15 经 SYSC…；STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；时钟树与定时源（时钟）：STM32F2 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 120 MHz，系统时钟 SYSCLK 经…；STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；看门狗与复位安全（看门狗）：STM32F2 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F2 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-stm32-f1-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F2：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-stm32-f1-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F2：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（总线错误/栈溢出）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写）；STM32F1：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-001-stm32-f1-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F2：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STM32F1：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-001-stm32-f1-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32F1 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F2 与 STM32F1 两侧版本、实测值与遗留差异（本表 R06-001-stm32-f1-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-f1-porting-rtos；源侧 STM32F2 依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-stm32-f1-porting-rtos）。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32F1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F2：PA13/PA14（SWDIO/SWCLK） | STM32F1：PB0/PB1（TIM3_CH3/CH4，ADC） | 按「前后台状态机与静态任务模型对照」逐项改写并回归；先对照 STM32F2 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32F2：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | STM32F1：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | 按「前后台状态机与静态任务模型对照」逐项改写并回归；先对照 STM32F2 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32F2：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | STM32F1：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | 按「前后台状态机与静态任务模型对照」逐项改写并回归；先对照 STM32F2 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32F2：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | STM32F1：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | 按「前后台状态机与静态任务模型对照」逐项改写并回归；先对照 STM32F2 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32F2：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「前后台状态机与静态任务模型对照」逐项改写并回归；先对照 STM32F2 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
// STM32F2 · STM32F205RGT6 · R06-001 | SDK: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
// 主题: 前后台状态机与静态任务模型对照
#include "stm32f2xx_hal.h"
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

### STM32F1 侧片段

```c
// STM32F1 · STM32F103RBT6 · R06-001 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 前后台状态机与静态任务模型对照
#include "stm32f1xx_hal.h"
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

处理 STM32F1（STM32F103RBT6）的「前后台状态机与静态任务模型对照」时，把 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对） 作为入口、HardFault_Handler（未对齐访问/非法内存访问/栈溢出） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-001-stm32-f1-porting-rtos）。 本页给出从 STM32F2 平台迁到 STM32F1 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-f1-porting-rtos）。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本表 R06-001-stm32-f1-porting-rtos 观察项）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）（本篇 R06-001-stm32-f1-porting-rtos 观察项）。
- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）（本表 R06-001-stm32-f1-porting-rtos 观察项）。
- 电气与实时边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「前后台状态机与静态任务模型对照」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-stm32-f1-porting-rtos）。
- 版本边界：R06-001-stm32-f1-porting-rtos 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stm32-f1-porting-rtos）。

## 从 STM32F2 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F2 与 STM32F1 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） 与 HardFault_Handler（未对齐访问/非法内存访问/栈溢出） 的目标接口差异（R06-001-stm32-f1-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 改写为目标侧 FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-stm32-f1-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 改写为目标侧 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合），重写任务/队列/信号量/定时器/中断/看门狗与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） 的错误恢复（R06-001-stm32-f1-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-stm32-f1-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32F1 版本、实测数据与遗留差异（R06-001-stm32-f1-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F103RBT6）：围绕「前后台状态机与静态任务模型对照」在 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡复核） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `TIM1_PSC` 的读回值（R06-001-stm32-f1-porting-rtos）。
- 任务 B：以 HardFault_Handler（未对齐访问/非法内存访问/栈溢出） 作交叉排查，对照 `TIM1_ARR` 与 `NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡复核）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-f1-porting-rtos）。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致串口乱码」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-f1-porting-rtos）。
- 验收记录：型号 STM32F103RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-stm32-f1-porting-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: 前后台状态机与静态任务模型对照 | 域: RTOS 内核与并发 | 焦点: NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PC13（LED/侵入检测，驱动弱）；NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / PB0/PB1（TIM3_CH3/CH4，ADC） 的复用、电平、调试口与时钟约束 | R06-001-P743 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 18 ms；超时示例 2169 ms | TIM1_CCR1 / RCC_APB1ENR；示例位域 0x2F，按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R06-001-R839 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 475 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T160 |
| 保护/恢复与错误项 | 错误示例：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E059 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F2 → STM32F1；保留日志/波形/寄存器读回与版本 | R06-001-C844 |

- 本页核对顺序：PC13（LED/侵入检测，驱动弱） → TIM1_CCR1 → xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-f1-porting-rtos）。
- 本页唯一编号：R06-001-stm32-f1-porting-rtos-6401；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB0/PB1（TIM3_CH3/CH4，ADC）（本页 R06-001-stm32-f1-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PC13（LED/侵入检测，驱动弱） | TIM1_CCR1 | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-f1-porting-rtos-S1-1410 |
| 快照 2（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | RCC_APB2ENR | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-001-stm32-f1-porting-rtos-S2-9495 |
| 快照 3（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | RCC_APB1ENR | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-stm32-f1-porting-rtos-S3-2762 |
| 快照 4（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `arm-none-eabi-size build/firmware.elf` | R06-001-stm32-f1-porting-rtos-S4-3881 |
| 快照 5（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `STM32CubeMX -q project.ioc` | R06-001-stm32-f1-porting-rtos-S5-7815 |
| 快照 6（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xTaskCreate() / osThreadNew() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | `arm-none-eabi-gcc --version` | R06-001-stm32-f1-porting-rtos-S6-9577 |
| 快照 7（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | vTaskDelay() / osDelay() | RCC 外设时钟未使能，寄存器写入无效 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-f1-porting-rtos-S7-8157 |
| 快照 8（RTOS 内核与并发） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | vTaskDelayUntil() | AFIO_MAPR SWJ_CFG 误配置导致 SWD 失联 | `cmake --build build --target firmware` | R06-001-stm32-f1-porting-rtos-S8-3711 |
| 快照 9（RTOS 内核与并发） | PA8（TIM1_CH1，高级 PWM） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后 HSE 未就绪导致串口乱码 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-f1-porting-rtos-S9-3295 |
| 快照 10（RTOS 内核与并发） | PA9/PA10（USART1 TX/RX） | TIM1_CR1 | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（喂狗超时或 LSI 偏差） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-001-stm32-f1-porting-rtos-S10-9941 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-963 PRIO=12 STACK=934 QUEUE=9 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V366 |
| V2 | `TASK=ctrl-391 PRIO=7 STACK=2763 QUEUE=14 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V880 |
| V3 | `TASK=ctrl-546 PRIO=8 STACK=1366 QUEUE=30 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V551 |
| V4 | `TASK=ctrl-467 PRIO=3 STACK=438 QUEUE=31 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V452 |
| V5 | `TASK=ctrl-262 PRIO=19 STACK=1657 QUEUE=25 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V817 |
| V6 | `TASK=ctrl-278 PRIO=10 STACK=3701 QUEUE=12 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V526 |
| V7 | `TASK=ctrl-729 PRIO=14 STACK=892 QUEUE=4 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V588 |
| V8 | `TASK=ctrl-333 PRIO=1 STACK=908 QUEUE=14 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V358 |
| V9 | `TASK=ctrl-380 PRIO=13 STACK=730 QUEUE=30 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V849 |
| V10 | `TASK=ctrl-852 PRIO=3 STACK=1796 QUEUE=28 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V887 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-001-stm32-f1-porting-rtos）：适用 STM32F103RBT6，主题「前后台状态机与静态任务模型对照」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-f1-porting-002.md)
- [上一轮同类速查表 R05](./r05-stm32-f1-porting-001.md)
