---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——事件驱动任务拆分（STM32F4 → RP2040 · R06-002）"
description: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——事件驱动任务拆分；适用 Raspberry Pi Pico W 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2040 / Raspberry Pi Pico W / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——事件驱动任务拆分（STM32F4 → RP2040 · R06-002）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-rp2040-porting-scheduling

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（本页 R06-002-rp2040-porting-scheduling）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-002-rp2040-porting-scheduling）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-002-rp2040-porting-scheduling）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-002-rp2040-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：事件驱动任务拆分（本页 R06-002-rp2040-porting-scheduling）
- 源平台口径：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-002-rp2040-porting-scheduling）
- 目标平台口径：RP2040 的 调度与实时性 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-002-rp2040-porting-scheduling）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-002-rp2040-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-002-rp2040-porting-scheduling）
- 本页编号：R06-002-rp2040-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 RP2040 平台**：本页比较 STM32F4 与 RP2040 在「事件驱动任务拆分」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-rp2040-porting-scheduling；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-rp2040-porting-scheduling）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） 与 vTaskDelayUntil() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-002-rp2040-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32F4：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；RP2040：GPIO10–GPIO13（SPI1）；GPIO14/GPIO15（UART1/I2C1）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-rp2040-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；RP2040：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-002-rp2040-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32F4：vTaskDelay()；vTaskDelayUntil()；命令 `echo verify`；RP2040：multicore_fifo_push_blocking()；vTaskDelay()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-002-rp2040-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F4：M3/M4/M7 可用 DWT/SWO；RP2040：RP2040 的双核调度须并关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-002-rp2040-porting-scheduling 定位码；先按 先查验 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） 与 vTaskDelayUntil() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-002-rp2040-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-002-rp2040-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-rp2040-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32F4：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）；RP2040：SMP 下未采用锁保护共享全局变量/外设导致竞态；alarm_pool 资源耗尽导致 add_alarm_in_ms 失败；栈水位不足在中断嵌套/打印时溢出；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-002-rp2040-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：实时控制任务使用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；RP2040：实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-002-rp2040-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F4 与 RP2040 两侧版本、实测值与遗留差异（本表 R06-002-rp2040-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-rp2040-porting-scheduling；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-rp2040-porting-scheduling）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | RP2040：GPIO10–GPIO13（SPI1） | 按「事件驱动任务拆分」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32F4：SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | RP2040：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | 按「事件驱动任务拆分」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32F4：vTaskDelay() | RP2040：multicore_fifo_push_blocking() | 按「事件驱动任务拆分」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32F4：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | RP2040：SMP 下未使用锁保护共享全局变量/外设导致竞态 | 按「事件驱动任务拆分」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32F4：cmake --build build --target firmware | RP2040：picotool info -a build/blink.uf2 | 按「事件驱动任务拆分」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-002 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 事件驱动任务拆分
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico W · R06-002
// 主题: 事件驱动任务拆分
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "hardware/timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        uint64_t t = time_us_64();
        (void)t;
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

## 使用与核验建议

阅读本表后可按 Raspberry Pi Pico W 的「事件驱动任务拆分」核对清单复核 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 vTaskDelayUntil()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-002-rp2040-porting-scheduling）。 本页给出从 STM32F4 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-rp2040-porting-scheduling）。

## 易错点与边界条件

- SMP 下未采用锁保护共享全局变量/外设导致竞态（本篇 R06-002-rp2040-porting-scheduling 观察项）。
- alarm_pool 资源耗尽导致 add_alarm_in_ms 失败（本篇 R06-002-rp2040-porting-scheduling 观察项）。
- 栈水位不足在中断嵌套/打印时溢出（本表 R06-002-rp2040-porting-scheduling 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「事件驱动任务拆分」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-002-rp2040-porting-scheduling）。
- 版本边界：R06-002-rp2040-porting-scheduling 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-rp2040-porting-scheduling）。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 vTaskDelayUntil() 的目标接口差异（R06-002-rp2040-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 改写为目标侧 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-rp2040-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskDelay() 改写为目标侧 multicore_fifo_push_blocking()，重写任务/队列/信号量/定时器/中断/看门狗与 SMP 下未使用锁保护共享全局变量/外设导致竞态 的错误恢复（R06-002-rp2040-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-rp2040-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-002-rp2040-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Raspberry Pi Pico W）：围绕「事件驱动任务拆分」在 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 上搭建最小复验，记录 `picotool reboot -u` 的输出，并查验 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 的读回值（R06-002-rp2040-porting-scheduling）。
- 任务 B：以 vTaskDelayUntil() 作交叉核对，对照 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）` 与 `GPIO2/GPIO3（I2C1 SDA/SCL/UART0）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-rp2040-porting-scheduling）。
- 任务 C：构造「任务绑核后目标核被高优先级任务占满」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` 复验，保留修改前后寄存器/日志/波形截图（R06-002-rp2040-porting-scheduling）。
- 验收记录：型号 Raspberry Pi Pico W｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-002｜本表 R06-002-rp2040-porting-scheduling｜核验人/日期：______。

```bash
# R06-002 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: 事件驱动任务拆分 | 域: 调度与实时性 | 焦点: GPIO2/GPIO3（I2C1 SDA/SCL/UART0）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO14/GPIO15（UART1/I2C1）；SWD/USB 调试（断言/日志/panic 输出） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / GPIO10–GPIO13（SPI1） 的复用、电平、调试口与时钟约束 | R06-002-P050 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 8 ms；超时示例 1733 ms | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） / WATCHDOG->CTRL（调度卡死时的最后防线）；示例位域 0x48，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-002-R821 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1208 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T924 |
| 保护/恢复与错误项 | 错误示例：panic: ...（assert/内存越界）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E400 |
| 复核命令与证据 | `ninja -C build` | STM32F4 → RP2040；保留日志/波形/寄存器读回与版本 | R06-002-C817 |

- 本页核对顺序：GPIO14/GPIO15（UART1/I2C1） → TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） → panic: ...（assert/内存越界） → `ninja -C build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-rp2040-porting-scheduling）。
- 本页唯一编号：R06-002-rp2040-porting-scheduling-5133；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO10–GPIO13（SPI1）（本页 R06-002-rp2040-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | vTaskDelayUntil() | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-002-rp2040-porting-scheduling-S1-8262 |
| 快照 2（调度与实时性） | GPIO10–GPIO13（SPI1） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | xTaskGetTickCount() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-002-rp2040-porting-scheduling-S2-3919 |
| 快照 3（调度与实时性） | GPIO14/GPIO15（UART1/I2C1） | WATCHDOG->CTRL（调度卡死时的最后防线） | uxTaskGetStackHighWaterMark() | panic: ...（assert/内存越界） | `ninja -C build` | R06-002-rp2040-porting-scheduling-S3-2168 |
| 快照 4（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | vTaskGetRunTimeStats() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-002-rp2040-porting-scheduling-S4-0249 |
| 快照 5（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskList() | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-002-rp2040-porting-scheduling-S5-7419 |
| 快照 6（调度与实时性） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | xTaskCreatePinnedToCore() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-002-rp2040-porting-scheduling-S6-7105 |
| 快照 7（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | taskYIELD() | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-002-rp2040-porting-scheduling-S7-0306 |
| 快照 8（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | get_core_num()（SDK 查询当前核） | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-002-rp2040-porting-scheduling-S8-6195 |
| 快照 9（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | WATCHDOG->CTRL（调度卡死时的最后防线） | time_us_64()（TIMER 微秒时间戳） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-002-rp2040-porting-scheduling-S9-5604 |
| 快照 10（调度与实时性） | GPIO10–GPIO13（SPI1） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | multicore_fifo_push_blocking() | panic: ...（assert/内存越界） | `ninja -C build` | R06-002-rp2040-porting-scheduling-S10-7316 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=28ms JITTER=21us LOAD=21% SWITCH=4us DL=0xD5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V383 |
| V2 | `PERIOD=21ms JITTER=87us LOAD=38% SWITCH=28us DL=0x93` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V722 |
| V3 | `PERIOD=37ms JITTER=84us LOAD=62% SWITCH=16us DL=0x66` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V680 |
| V4 | `PERIOD=34ms JITTER=28us LOAD=50% SWITCH=3us DL=0x75` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V870 |
| V5 | `PERIOD=28ms JITTER=196us LOAD=7% SWITCH=6us DL=0xD1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V079 |
| V6 | `PERIOD=46ms JITTER=83us LOAD=40% SWITCH=26us DL=0xD7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V756 |
| V7 | `PERIOD=33ms JITTER=46us LOAD=30% SWITCH=20us DL=0x25` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V372 |
| V8 | `PERIOD=46ms JITTER=106us LOAD=24% SWITCH=27us DL=0xFF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V744 |
| V9 | `PERIOD=6ms JITTER=80us LOAD=91% SWITCH=12us DL=0x3E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V310 |
| V10 | `PERIOD=30ms JITTER=17us LOAD=16% SWITCH=9us DL=0x0B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V534 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-002-rp2040-porting-scheduling）：适用 Raspberry Pi Pico W，主题「事件驱动任务拆分」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-rp2040-porting-003.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-002.md)
