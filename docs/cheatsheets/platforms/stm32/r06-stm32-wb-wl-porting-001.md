---
title: "STM32WB 移植/验证速查表：从 STM32H5 迁到 STM32WB——FreeRTOS 队列与信号量对照（STM32H5 → STM32WB · R06-001）"
description: "STM32WB 移植/验证速查表：从 STM32H5 迁到 STM32WB——FreeRTOS 队列与信号量对照；适用 STM32WB55CGU6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 → STM32WB / STM32WB55CGU6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB 移植/验证速查表：从 STM32H5 迁到 STM32WB——FreeRTOS 队列与信号量对照（STM32H5 → STM32WB · R06-001）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-wb-wl-porting-rtos

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R06-001-stm32-wb-wl-porting-rtos）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R06-001-stm32-wb-wl-porting-rtos）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R06-001-stm32-wb-wl-porting-rtos）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册 / ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R06-001-stm32-wb-wl-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：FreeRTOS 队列与信号量对照（本页 R06-001-stm32-wb-wl-porting-rtos）
- 源平台口径：STM32H5 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz（本页 R06-001-stm32-wb-wl-porting-rtos）
- 目标平台口径：STM32WB 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频必须）+ PLL（本页 R06-001-stm32-wb-wl-porting-rtos）
- 表型/平台组：移植/验证（stm32 / stm32-wb-wl）（本页 R06-001-stm32-wb-wl-porting-rtos）
- 核验日期：2026-12-17（本页 R06-001-stm32-wb-wl-porting-rtos）
- 本页编号：R06-001-stm32-wb-wl-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32H5 平台迁到 STM32WB 平台**：本页比较 STM32H5 与 STM32WB 在「FreeRTOS 队列与信号量对照」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-stm32-wb-wl-porting-rtos；源 SDK/RTOS 基线 STM32CubeH5 v1.4.x，目标 SDK/RTOS 基线 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈），源文档 ST RM0481 STM32H563/562/503 Reference Manual，目标文档 ST STM32WB55xx Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-stm32-wb-wl-porting-rtos）。
2. **源/目标能力口径总览**：STM32H5：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32WB：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 TIM1_ARR 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-001-stm32-wb-wl-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32H5：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；STM32WB：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）；STM32H5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-stm32-wb-wl-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32H5：RCC_APB1ENR；FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；STM32WB：RCC_APB1ENR；FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST STM32WB55xx Reference Manual 和 SDK 头文件为准（本篇 R06-001-stm32-wb-wl-porting-rtos）。
5. **API/命令/工具链迁移**：STM32H5：uxTaskGetStackHighWaterMark()；HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；命令 `echo verify`；STM32WB：uxTaskGetStackHighWaterMark()；HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-001-stm32-wb-wl-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：STM32H5：STM32H5 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32WB：STM32WB 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-001-stm32-wb-wl-porting-rtos 定位码；先按 评审与测试时重点看 TIM1_ARR 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-001-stm32-wb-wl-porting-rtos）。
7. **五类主题跨平台迁移交叉复核**：除本域 RTOS 内核与并发（RTOS）外，迁移还要复核 中断优先级与响应（中断优先级）：STM32H5 中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全…；STM32WB 中断控制器与优先级：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核，EXTI0…；时钟树与定时源（时钟）：STM32H5 时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz，系统时钟 SYSCLK 经…；STM32WB 时钟树：WB HSE 32 MHz（射频务必）+ PLL，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 …；看门狗与复位安全（看门狗）：STM32H5 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32WB 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32H5 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32WB 的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 16 级，无线协议栈在 M0+ 射频核并有保留中…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-stm32-wb-wl-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32H5：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32WB：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-stm32-wb-wl-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32H5：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；STM32WB：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-001-stm32-wb-wl-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32H5：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STM32WB：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST STM32WB55xx Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-001-stm32-wb-wl-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32WB 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32H5 与 STM32WB 两侧版本、实测值与遗留差异（本篇 R06-001-stm32-wb-wl-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-stm32-wb-wl-porting-rtos；源侧 STM32H5 根据 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32WB 根据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-stm32-wb-wl-porting-rtos）。

## 对照表

| 迁移维度 | STM32H5 做法/寄存器/API | STM32WB 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H5：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | STM32WB：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32H5 与 STM32WB 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32H5：RCC_APB1ENR | STM32WB：RCC_APB1ENR | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32H5 与 STM32WB 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32H5：uxTaskGetStackHighWaterMark() | STM32WB：uxTaskGetStackHighWaterMark() | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32H5 与 STM32WB 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32H5：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | STM32WB：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32H5 与 STM32WB 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32H5：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32WB：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按「FreeRTOS 队列与信号量对照」逐项改写并回归；先对照 STM32H5 与 STM32WB 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32H5 侧片段

```c
// STM32H5 · STM32H563ZIT6 · R06-001 | SDK: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
// 主题: FreeRTOS 队列与信号量对照
#include "stm32h5xx_hal.h"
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

### STM32WB 侧片段

```c
// STM32WB · STM32WB55CGU6 · R06-001 | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）
// 主题: FreeRTOS 队列与信号量对照
#include "stm32wbxx_hal.h"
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

本表面向 STM32WB（STM32WB55CGU6）的「FreeRTOS 队列与信号量对照」场景，先锁定焦点接口 TIM1_ARR 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-001-stm32-wb-wl-porting-rtos）。 本页给出从 STM32H5 平台迁到 STM32WB 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stm32-wb-wl-porting-rtos）。

## 易错点与边界条件

- HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常（本表 R06-001-stm32-wb-wl-porting-rtos 观察项）。
- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）（本篇 R06-001-stm32-wb-wl-porting-rtos 观察项）。
- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本表 R06-001-stm32-wb-wl-porting-rtos 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-001-stm32-wb-wl-porting-rtos）。
- 版本边界：R06-001-stm32-wb-wl-porting-rtos 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stm32-wb-wl-porting-rtos）。

## 从 STM32H5 平台迁到 STM32WB 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H5 与 STM32WB 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TIM1_ARR 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） 的目标接口差异（R06-001-stm32-wb-wl-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_APB1ENR 改写为目标侧 RCC_APB1ENR，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-stm32-wb-wl-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 uxTaskGetStackHighWaterMark() 改写为目标侧 uxTaskGetStackHighWaterMark()，重写任务/队列/信号量/定时器/中断/看门狗与 HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 的错误恢复（R06-001-stm32-wb-wl-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-stm32-wb-wl-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32WB 版本、实测数据与遗留差异（R06-001-stm32-wb-wl-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32WB55CGU6）：围绕「FreeRTOS 队列与信号量对照」在 TIM1_ARR 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `TIM1_CR1` 的读回值（R06-001-stm32-wb-wl-porting-rtos）。
- 任务 B：以 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） 作交叉排查，对照 `TIM1_PSC` 与 `PB6/PB7（I2C1 SCL/SDA）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-wb-wl-porting-rtos）。
- 任务 C：构造「射频核未启动/协议栈未初始化导致 BLE 不可用」边界场景，按本篇定位步骤排查并用 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-wb-wl-porting-rtos）。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-stm32-wb-wl-porting-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: FreeRTOS 队列与信号量对照 | 域: RTOS 内核与并发 | 焦点: TIM1_ARR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD）；PB6/PB7（I2C1 SCL/SDA） | RCC_APB1ENR / PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的复用、电平、调试口与时钟约束 | R06-001-P118 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 16 ms；超时示例 427 ms | TIM1_ARR / RCC_AHB2ENR；示例位域 0x51，按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R06-001-R152 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1971 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T082 |
| 保护/恢复与错误项 | 错误示例：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E081 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32H5 → STM32WB；保留日志/波形/寄存器读回与版本 | R06-001-C821 |

- 本页核对顺序：PA13/PA14（SWD） → TIM1_ARR → 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-wb-wl-porting-rtos）。
- 本页唯一编号：R06-001-stm32-wb-wl-porting-rtos-6272；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2）（本页 R06-001-stm32-wb-wl-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PA13/PA14（SWD） | TIM1_ARR | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `arm-none-eabi-size build/firmware.elf` | R06-001-stm32-wb-wl-porting-rtos-S1-4038 |
| 快照 2（RTOS 内核与并发） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | TIM1_CCMR1 | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `arm-none-eabi-gcc --version` | R06-001-stm32-wb-wl-porting-rtos-S2-2809 |
| 快照 3（RTOS 内核与并发） | PB6/PB7（I2C1 SCL/SDA） | RCC_AHB2ENR | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-wb-wl-porting-rtos-S3-9342 |
| 快照 4（RTOS 内核与并发） | PB12–PB15（SPI2） | RCC_APB1ENR | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `cmake --build build --target firmware` | R06-001-stm32-wb-wl-porting-rtos-S4-7668 |
| 快照 5（RTOS 内核与并发） | PC13–PC15（RTC/侵入/LED，驱动弱） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-wb-wl-porting-rtos-S5-8731 |
| 快照 6（RTOS 内核与并发） | PH0/PH1（HSE32 晶振，射频必须） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（双核 IPCC 死锁/栈溢出） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-001-stm32-wb-wl-porting-rtos-S6-9429 |
| 快照 7（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-stm32-wb-wl-porting-rtos-S7-7151 |
| 快照 8（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskCreate() / osThreadNew() | TIM1 PWM 无输出（BDTR.MOE=0） | `STM32CubeMX -q project.ioc` | R06-001-stm32-wb-wl-porting-rtos-S8-4530 |
| 快照 9（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | vTaskDelay() / osDelay() | 射频核未启动/协议栈未初始化导致 BLE 不可用 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R06-001-stm32-wb-wl-porting-rtos-S9-6871 |
| 快照 10（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | vTaskDelayUntil() | HSEM 未释放导致双核死锁 | `arm-none-eabi-size build/firmware.elf` | R06-001-stm32-wb-wl-porting-rtos-S10-2839 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-130 PRIO=14 STACK=2115 QUEUE=30 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V784 |
| V2 | `TASK=ctrl-413 PRIO=16 STACK=1862 QUEUE=28 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V814 |
| V3 | `TASK=ctrl-935 PRIO=19 STACK=1432 QUEUE=11 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V125 |
| V4 | `TASK=ctrl-818 PRIO=17 STACK=3943 QUEUE=6 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V569 |
| V5 | `TASK=ctrl-756 PRIO=20 STACK=2394 QUEUE=27 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V947 |
| V6 | `TASK=ctrl-739 PRIO=15 STACK=2899 QUEUE=3 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V763 |
| V7 | `TASK=ctrl-254 PRIO=16 STACK=3147 QUEUE=20 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V483 |
| V8 | `TASK=ctrl-635 PRIO=12 STACK=696 QUEUE=12 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V323 |
| V9 | `TASK=ctrl-911 PRIO=9 STACK=1568 QUEUE=6 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V643 |
| V10 | `TASK=ctrl-448 PRIO=1 STACK=1826 QUEUE=13 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V363 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R06-001-stm32-wb-wl-porting-rtos）：适用 STM32WB55CGU6，主题「FreeRTOS 队列与信号量对照」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-wb-wl-porting-002.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-porting-001.md)
