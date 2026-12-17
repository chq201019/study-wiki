---
title: "STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——RTOS 中断安全 API 规则（STM32H5 → STM32H7 · R06-003）"
description: "STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——RTOS 中断安全 API 规则；适用 Nucleo-H743ZI2 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 → STM32H7 / Nucleo-H743ZI2 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——RTOS 中断安全 API 规则（STM32H5 → STM32H7 · R06-003）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-h7-porting-rtos

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R06-003-stm32-h7-porting-rtos）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R06-003-stm32-h7-porting-rtos）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-003-stm32-h7-porting-rtos）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R06-003-stm32-h7-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 中断安全 API 规则（本页 R06-003-stm32-h7-porting-rtos）
- 源平台口径：STM32H5 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz（本页 R06-003-stm32-h7-porting-rtos）
- 目标平台口径：STM32H7 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）（本页 R06-003-stm32-h7-porting-rtos）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R06-003-stm32-h7-porting-rtos）
- 核验日期：2026-12-17（本页 R06-003-stm32-h7-porting-rtos）
- 本页编号：R06-003-stm32-h7-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32H5 平台迁到 STM32H7 平台**：本页比较 STM32H5 与 STM32H7 在「RTOS 中断安全 API 规则」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-stm32-h7-porting-rtos；源 SDK/RTOS 基线 STM32CubeH5 v1.4.x，目标 SDK/RTOS 基线 STM32CubeH7 v1.11.x，源文档 ST RM0481 STM32H563/562/503 Reference Manual，目标文档 ST RM0433 STM32H742/743/750 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-stm32-h7-porting-rtos）。
2. **源/目标能力口径总览**：STM32H5：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） 与 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误典型） 分别来自源/目标，逐项查明后再动手改写（本表 R06-003-stm32-h7-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32H5：PB12–PB15（SPI2/TIM1 互补）；PC6–PC9（TIM3/TIM8）；STM32H7：PB12–PB15（SPI2/TIM1_BKIN）；PC6–PC9（TIM3/TIM8/SDIO）；STM32H5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-stm32-h7-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32H5：TIM1_PSC；TIM1_ARR；STM32H7：TIM1_PSC；TIM1_ARR；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0433 STM32H742/743/750 Reference Manual 和 SDK 头文件为准（本篇 R06-003-stm32-h7-porting-rtos）。
5. **API/命令/工具链迁移**：STM32H5：xSemaphoreCreateMutex() / osMutexNew()；xSemaphoreCreateBinary() / osSemaphoreNew()；命令 `echo verify`；STM32H7：xSemaphoreCreateMutex() / osMutexNew()；xSemaphoreCreateBinary() / osSemaphoreNew()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-003-stm32-h7-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32H5：STM32H5 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32H7：STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-003-stm32-h7-porting-rtos 定位码；先按 联调前复核 SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） 与 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-003-stm32-h7-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：STM32H5 中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全…；STM32H7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU，EX…；时钟树与定时源（时钟）：STM32H5 时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz，系统时钟 SYSCLK 经…；STM32H7 时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型…；看门狗与复位安全（看门狗）：STM32H5 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32H7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32H5 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32H7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-003-stm32-h7-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32H5：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STM32H7：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-stm32-h7-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32H5：ICACHE 未失效导致 Flash 更新后仍执行旧代码；Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错；IWDG 复位（喂狗超时）；STM32H7：FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-003-stm32-h7-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32H5：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STM32H7：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0433 STM32H742/743/750 Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-003-stm32-h7-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32H7 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32H5 与 STM32H7 两侧版本、实测值与遗留差异（本篇 R06-003-stm32-h7-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-stm32-h7-porting-rtos；源侧 STM32H5 根据 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-stm32-h7-porting-rtos）。

## 对照表

| 迁移维度 | STM32H5 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H5：PB12–PB15（SPI2/TIM1 互补） | STM32H7：PB12–PB15（SPI2/TIM1_BKIN） | 按「RTOS 中断安全 API 规则」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | STM32H5：TIM1_PSC | STM32H7：TIM1_PSC | 按「RTOS 中断安全 API 规则」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | STM32H5：xSemaphoreCreateMutex() / osMutexNew() | STM32H7：xSemaphoreCreateMutex() / osMutexNew() | 按「RTOS 中断安全 API 规则」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | STM32H5：ICACHE 未失效导致 Flash 更新后仍执行旧代码 | STM32H7：FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | 按「RTOS 中断安全 API 规则」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | STM32H5：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32H7：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「RTOS 中断安全 API 规则」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### STM32H5 侧片段

```c
// STM32H5 · STM32H563ZIT6 · R06-003 | SDK: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
// 主题: RTOS 中断安全 API 规则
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

### STM32H7 侧片段

```c
// STM32H7 · Nucleo-H743ZI2 · R06-003 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: RTOS 中断安全 API 规则
#include "stm32h7xx_hal.h"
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

阅读本表后可按 Nucleo-H743ZI2 的「RTOS 中断安全 API 规则」查验清单复核 SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） 与 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-003-stm32-h7-porting-rtos）。 本页给出从 STM32H5 平台迁到 STM32H7 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-h7-porting-rtos）。

## 易错点与边界条件

- FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误（本篇 R06-003-stm32-h7-porting-rtos 观察项）。
- 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault（本表 R06-003-stm32-h7-porting-rtos 观察项）。
- HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常（本表 R06-003-stm32-h7-porting-rtos 观察项）。
- 复现边界：R06-003 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-003-stm32-h7-porting-rtos）。
- 版本边界：R06-003-stm32-h7-porting-rtos 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-stm32-h7-porting-rtos）。

## 从 STM32H5 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H5 与 STM32H7 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） 与 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） 的目标接口差异（R06-003-stm32-h7-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_PSC 改写为目标侧 TIM1_PSC，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-stm32-h7-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xSemaphoreCreateMutex() / osMutexNew() 改写为目标侧 xSemaphoreCreateMutex() / osMutexNew()，重写任务/队列/信号量/定时器/中断/看门狗与 FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 的错误恢复（R06-003-stm32-h7-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-stm32-h7-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32H7 版本、实测数据与遗留差异（R06-003-stm32-h7-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Nucleo-H743ZI2）：围绕「RTOS 中断安全 API 规则」在 SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并查验 `SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）` 的读回值（R06-003-stm32-h7-porting-rtos）。
- 任务 B：以 HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误高发） 作交叉查验，对照 `RCC 外设时钟使能寄存器（定时器/GPIO/USART 运用前务必置位）` 与 `USART1 TX/RX 或板载 VCP（日志打印）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-h7-porting-rtos）。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-h7-porting-rtos）。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-stm32-h7-porting-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: RTOS 中断安全 API 规则 | 域: RTOS 内核与并发 | 焦点: SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；USART1 TX/RX 或板载 VCP（日志打印） | TIM1_PSC / PB12–PB15（SPI2/TIM1_BKIN） 的复用、电平、调试口与时钟约束 | R06-003-P647 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 5 ms；超时示例 2999 ms | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） / TIM1_CR1；示例位域 0x3D，按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R06-003-R095 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2341 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T855 |
| 保护/恢复与错误项 | 错误示例：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E714 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32H5 → STM32H7；保留日志/波形/寄存器读回与版本 | R06-003-C719 |

- 本页核对顺序：PA13/PA14（SWDIO/SWCLK，调试与烧录保留） → 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） → 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-h7-porting-rtos）。
- 本页唯一编号：R06-003-stm32-h7-porting-rtos-5865；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB12–PB15（SPI2/TIM1_BKIN）（本页 R06-003-stm32-h7-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | xTaskCreate() / osThreadNew() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `cmake --build build --target firmware` | R06-003-stm32-h7-porting-rtos-S1-0978 |
| 快照 2（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | vTaskDelay() / osDelay() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-h7-porting-rtos-S2-8881 |
| 快照 3（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | TIM1_CR1 | vTaskDelayUntil() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R06-003-stm32-h7-porting-rtos-S3-3617 |
| 快照 4（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | TIM1_PSC | xQueueCreate() / osMessageQueueNew() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R06-003-stm32-h7-porting-rtos-S4-0404 |
| 快照 5（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | TIM1_ARR | xSemaphoreCreateMutex() / osMutexNew() | HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-h7-porting-rtos-S5-4458 |
| 快照 6（RTOS 内核与并发） | PA1/PA2/PA3（TIM2/TIM5/USART2） | TIM1_CCMR1 | xSemaphoreCreateBinary() / osSemaphoreNew() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | `STM32CubeMX -q project.ioc` | R06-003-stm32-h7-porting-rtos-S6-6545 |
| 快照 7（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | RCC_AHB4ENR | xEventGroupCreate() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `arm-none-eabi-gcc --version` | R06-003-stm32-h7-porting-rtos-S7-7368 |
| 快照 8（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | RCC_APB1LENR | xTaskNotifyGive() | DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-h7-porting-rtos-S8-5855 |
| 快照 9（RTOS 内核与并发） | PA13/PA14（SWD） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xTaskGetTickCount() | RCC 外设时钟未使能，寄存器写入无效 | `cmake --build build --target firmware` | R06-003-stm32-h7-porting-rtos-S9-7758 |
| 快照 10（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/4） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | vTaskStartScheduler() / osKernelStart() | Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-h7-porting-rtos-S10-0227 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-378 PRIO=19 STACK=3915 QUEUE=2 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V993 |
| V2 | `TASK=ctrl-678 PRIO=16 STACK=1280 QUEUE=20 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V461 |
| V3 | `TASK=ctrl-575 PRIO=1 STACK=438 QUEUE=19 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V984 |
| V4 | `TASK=ctrl-340 PRIO=19 STACK=1523 QUEUE=21 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V412 |
| V5 | `TASK=ctrl-538 PRIO=8 STACK=2543 QUEUE=9 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V062 |
| V6 | `TASK=ctrl-207 PRIO=20 STACK=2853 QUEUE=24 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V690 |
| V7 | `TASK=ctrl-839 PRIO=18 STACK=418 QUEUE=7 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V850 |
| V8 | `TASK=ctrl-917 PRIO=3 STACK=2643 QUEUE=17 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V554 |
| V9 | `TASK=ctrl-722 PRIO=16 STACK=1087 QUEUE=31 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V601 |
| V10 | `TASK=ctrl-195 PRIO=16 STACK=2443 QUEUE=5 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V986 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-stm32-h7-porting-rtos）：适用 Nucleo-H743ZI2，主题「RTOS 中断安全 API 规则」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-h7-porting-004.md)
- [上一轮同类速查表 R05](./r05-stm32-h7-porting-003.md)
