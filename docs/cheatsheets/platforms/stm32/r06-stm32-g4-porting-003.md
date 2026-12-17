---
title: "STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——上下文切换时间测量（STM32MP1 → STM32G4 · R06-003）"
description: "STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——上下文切换时间测量；适用 Nucleo-G474RE 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 → STM32G4 / Nucleo-G474RE / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——上下文切换时间测量（STM32MP1 → STM32G4 · R06-003）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-g4-porting-scheduling

## 适用范围与版本

- 适用型号：Nucleo-G474RE（本页 R06-003-stm32-g4-porting-scheduling）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R06-003-stm32-g4-porting-scheduling）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-003-stm32-g4-porting-scheduling）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R06-003-stm32-g4-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：上下文切换时间测量（本页 R06-003-stm32-g4-porting-scheduling）
- 源平台口径：STM32MP1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-003-stm32-g4-porting-scheduling）
- 目标平台口径：STM32G4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-003-stm32-g4-porting-scheduling）
- 表型/平台组：移植/验证（stm32 / stm32-g4）（本页 R06-003-stm32-g4-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-003-stm32-g4-porting-scheduling）
- 本页编号：R06-003-stm32-g4-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32MP1 平台迁到 STM32G4 平台**：本页比较 STM32MP1 与 STM32G4 在「上下文切换时间测量」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-stm32-g4-porting-scheduling；源 SDK/RTOS 基线 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），目标 SDK/RTOS 基线 STM32CubeG4 v1.6.x，源文档 ST STM32MP157 Reference Manual RM0436，目标文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-stm32-g4-porting-scheduling）。
2. **源/目标能力口径总览**：STM32MP1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 PC13（LED/侵入检测） 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 分别来自源/目标，逐项核实后再动手改写（本篇 R06-003-stm32-g4-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32MP1：PA13/PA14（SWD 调试 M4）；PC13（LED/侵入检测）；STM32G4：PA13/PA14（SWD）；SWD/JTAG 引脚；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-stm32-g4-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32MP1：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；STM32G4：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和 SDK 头文件为准（本表 R06-003-stm32-g4-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32MP1：DWT->CYCCNT（周期计数，按内核支持）；HAL_SuspendTick() / HAL_ResumeTick()；命令 `echo verify`；STM32G4：DWT->CYCCNT（周期计数，按内核支持）；HAL_SuspendTick() / HAL_ResumeTick()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-003-stm32-g4-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32MP1：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；STM32G4：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-003-stm32-g4-porting-scheduling 定位码；先按 联调前复核 PC13（LED/侵入检测） 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-stm32-g4-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32MP1 + Cortex-M4F 209 MHz（RTOS/裸机））采用 FreeRTOS-Kernel（高发经 CMSIS-F…；STM32G4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32MP1 中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 …；STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；时钟树与定时源（时钟）：STM32MP1 时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分…；STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；看门狗与复位安全（看门狗）：STM32MP1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-003-stm32-g4-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32MP1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STM32G4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-stm32-g4-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32MP1：M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）；vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；STM32G4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-003-stm32-g4-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32MP1：M3/M4/M7 可用 DWT/SWO；STM32G4：M3/M4/M7 可用 DWT/SWO；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-003-stm32-g4-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32G4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32MP1 与 STM32G4 两侧版本、实测值与遗留差异（本表 R06-003-stm32-g4-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-g4-porting-scheduling；源侧 STM32MP1 依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），目标侧 STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-stm32-g4-porting-scheduling）。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32G4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32MP1：PA13/PA14（SWD 调试 M4） | STM32G4：PA13/PA14（SWD） | 按「上下文切换时间测量」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | STM32MP1：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | STM32G4：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | 按「上下文切换时间测量」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | STM32MP1：DWT->CYCCNT（周期计数，按内核支持） | STM32G4：DWT->CYCCNT（周期计数，按内核支持） | 按「上下文切换时间测量」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | STM32MP1：M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | STM32G4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | 按「上下文切换时间测量」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | STM32MP1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「上下文切换时间测量」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### STM32MP1 侧片段

```c
// STM32MP1 · STM32MP157A-DK1 · R06-003 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: 上下文切换时间测量
#include "stm32mp1xx_hal.h"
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

### STM32G4 侧片段

```c
// STM32G4 · Nucleo-G474RE · R06-003 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 上下文切换时间测量
#include "stm32g4xx_hal.h"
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

联调 STM32G4（Nucleo-G474RE）的「上下文切换时间测量」前，先读清 SWD/JTAG 引脚 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-003-stm32-g4-porting-scheduling）。 本页给出从 STM32MP1 平台迁到 STM32G4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-g4-porting-scheduling）。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本表 R06-003-stm32-g4-porting-scheduling 观察项）。
- vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期（本表 R06-003-stm32-g4-porting-scheduling 观察项）。
- 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）（本篇 R06-003-stm32-g4-porting-scheduling 观察项）。
- 设定边界：SWD/JTAG 引脚 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本表 R06-003-stm32-g4-porting-scheduling）。
- 版本边界：R06-003-stm32-g4-porting-scheduling 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-stm32-g4-porting-scheduling）。

## 从 STM32MP1 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32MP1 与 STM32G4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 SWD/JTAG 引脚 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 的目标接口差异（R06-003-stm32-g4-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） 改写为目标侧 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-stm32-g4-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 DWT->CYCCNT（周期计数，按内核支持） 改写为目标侧 DWT->CYCCNT（周期计数，按内核支持），重写任务/队列/信号量/定时器/中断/看门狗与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 的错误恢复（R06-003-stm32-g4-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-stm32-g4-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32G4 版本、实测数据与遗留差异（R06-003-stm32-g4-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Nucleo-G474RE）：围绕「上下文切换时间测量」在 SWD/JTAG 引脚 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并比对 `DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）` 的读回值（R06-003-stm32-g4-porting-scheduling）。
- 任务 B：以 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 作交叉查验，对照 `ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）` 与 `3V3 电源去耦（高主频/双核瞬态）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-g4-porting-scheduling）。
- 任务 C：构造「HardFault_Handler（FPU 上下文/非法访问/栈溢出）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-g4-porting-scheduling）。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-stm32-g4-porting-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 上下文切换时间测量 | 域: 调度与实时性 | 焦点: SWD/JTAG 引脚
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWD/JTAG 引脚；SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / PA13/PA14（SWD） 的复用、电平、调试口与时钟约束 | R06-003-P591 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 2 ms；超时示例 2169 ms | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / RCC_AHB1ENR；示例位域 0x1B，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-003-R787 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2424 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T805 |
| 保护/恢复与错误项 | 错误示例：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E695 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32MP1 → STM32G4；保留日志/波形/寄存器读回与版本 | R06-003-C581 |

- 本页核对顺序：SWD/JTAG 引脚 → DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） → vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-g4-porting-scheduling）。
- 本页唯一编号：R06-003-stm32-g4-porting-scheduling-5126；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWD）（本页 R06-003-stm32-g4-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | HAL_GPIO_WritePin()（任务心跳引脚） | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-gcc --version` | R06-003-stm32-g4-porting-scheduling-S1-0990 |
| 快照 2（调度与实时性） | PA13/PA14（SWD） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | DWT->CYCCNT（周期计数，按内核支持） | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-g4-porting-scheduling-S2-4945 |
| 快照 3（调度与实时性） | SWD/JTAG 引脚 | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | HAL_SuspendTick() / HAL_ResumeTick() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `cmake --build build --target firmware` | R06-003-stm32-g4-porting-scheduling-S3-5153 |
| 快照 4（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | vTaskDelay() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-g4-porting-scheduling-S4-8963 |
| 快照 5（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | RCC_AHB1ENR | vTaskDelayUntil() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-003-stm32-g4-porting-scheduling-S5-6471 |
| 快照 6（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | RCC_AHB2ENR | xTaskGetTickCount() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | R06-003-stm32-g4-porting-scheduling-S6-1716 |
| 快照 7（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | uxTaskGetStackHighWaterMark() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-003-stm32-g4-porting-scheduling-S7-3619 |
| 快照 8（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskGetRunTimeStats() | 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | `arm-none-eabi-gcc --version` | R06-003-stm32-g4-porting-scheduling-S8-3636 |
| 快照 9（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | vTaskList() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-g4-porting-scheduling-S9-0235 |
| 快照 10（调度与实时性） | PA13/PA14（SWD） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | eTaskGetState() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `cmake --build build --target firmware` | R06-003-stm32-g4-porting-scheduling-S10-7741 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=37ms JITTER=72us LOAD=24% SWITCH=3us DL=0xAB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V392 |
| V2 | `PERIOD=22ms JITTER=110us LOAD=7% SWITCH=29us DL=0xC8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V184 |
| V3 | `PERIOD=10ms JITTER=13us LOAD=33% SWITCH=22us DL=0xE4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V254 |
| V4 | `PERIOD=13ms JITTER=79us LOAD=86% SWITCH=7us DL=0x1A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V489 |
| V5 | `PERIOD=29ms JITTER=62us LOAD=71% SWITCH=24us DL=0x5A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V772 |
| V6 | `PERIOD=12ms JITTER=107us LOAD=28% SWITCH=28us DL=0x50` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V141 |
| V7 | `PERIOD=7ms JITTER=124us LOAD=32% SWITCH=26us DL=0xB8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V579 |
| V8 | `PERIOD=24ms JITTER=58us LOAD=90% SWITCH=6us DL=0x0E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V682 |
| V9 | `PERIOD=8ms JITTER=146us LOAD=10% SWITCH=26us DL=0xE2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V158 |
| V10 | `PERIOD=46ms JITTER=196us LOAD=90% SWITCH=24us DL=0x44` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V537 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-stm32-g4-porting-scheduling）：适用 Nucleo-G474RE，主题「上下文切换时间测量」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-g4-porting-004.md)
- [上一轮同类速查表 R05](./r05-stm32-g4-porting-003.md)
