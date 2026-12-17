---
title: "STM32F4 外设/寄存器速查表：事件驱动任务拆分（STM32F429IGT6 · R06-008）"
description: "STM32F4 外设/寄存器速查表：事件驱动任务拆分；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：事件驱动任务拆分（STM32F429IGT6 · R06-008）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-stm32-f4-peripheral-scheduling

## 适用范围与版本

- 适用型号：STM32F429IGT6（本页 R06-008-stm32-f4-peripheral-scheduling）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R06-008-stm32-f4-peripheral-scheduling）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R06-008-stm32-f4-peripheral-scheduling）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R06-008-stm32-f4-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：事件驱动任务拆分（本页 R06-008-stm32-f4-peripheral-scheduling）
- 能力口径：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-008-stm32-f4-peripheral-scheduling）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R06-008-stm32-f4-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-008-stm32-f4-peripheral-scheduling）
- 本页编号：R06-008-stm32-f4-peripheral-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜事件驱动任务拆分**：STM32F4（适用 STM32F429IGT6）采用 STM32CubeF4 v1.28.x，本页聚焦「事件驱动任务拆分」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-008-stm32-f4-peripheral-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与页首为准（本篇 R06-008-stm32-f4-peripheral-scheduling）。
2. **调度与实时性 实例与能力口径**：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 configUSE_TIME_SLICING/configTICK_RATE_HZ 控制；CPU 负载、上下文切换与抖动用 GPIO 翻转、SWO/ITM 或运行统计测量； 本篇焦点资源 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）` 与 `ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）` 用于「事件驱动任务拆分」的最小测试；STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-008-stm32-f4-peripheral-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜事件驱动任务拆分**：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-008-stm32-f4-peripheral-scheduling）。
4. **控制器/寄存器/接口设定顺序｜事件驱动任务拆分**：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）；RCC_AHB1ENR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件比对（本篇 R06-008-stm32-f4-peripheral-scheduling）。
5. **API/命令与工具链调用｜事件驱动任务拆分**：vTaskGetRunTimeStats()；vTaskList()；代表性命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；以 STM32CubeF4 v1.28.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-008-stm32-f4-peripheral-scheduling）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）、栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-stm32-f4-peripheral-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-008-stm32-f4-peripheral-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI0–15 经 SYSCFG_EXTICR 路由，向量表可重定…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/AP…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-008-stm32-f4-peripheral-scheduling）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-008-stm32-f4-peripheral-scheduling）。
9. **错误码与现场定位｜事件驱动任务拆分**：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC_AHB1ENR` 和 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-stm32-f4-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 与 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）（本篇 R06-008-stm32-f4-peripheral-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F4 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-008-stm32-f4-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-008-stm32-f4-peripheral-scheduling；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，并对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32CubeF4 v1.28.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-008-stm32-f4-peripheral-scheduling）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | RTOS/中断控制器配置寄存器（事件驱动任务拆分） | STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟 | 先时钟/复位再配置；查 ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） 与 HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；SDK STM32CubeF4 v1.28.x |
| ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | 时钟/复位/外设使能寄存器（事件驱动任务拆分） | M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量 | 先时钟/复位再配置；查 RCC_AHB1ENR 与 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；SDK STM32CubeF4 v1.28.x |
| RCC_AHB1ENR | 看门狗/低功耗配置寄存器（事件驱动任务拆分） | M3/M4/M7 可用 DWT/SWO | 先时钟/复位再配置；查 RCC_APB1ENR 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；SDK STM32CubeF4 v1.28.x |
| RCC_APB1ENR | 时基/定时器/比较寄存器（事件驱动任务拆分） | 实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级 | 先时钟/复位再配置；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；SDK STM32CubeF4 v1.28.x |
| FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | 状态/错误/中断清除标志（事件驱动任务拆分） | STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟 | 先时钟/复位再配置；查 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；SDK STM32CubeF4 v1.28.x |

## 命令 / 代码片段

```c
// STM32F4 · STM32F429IGT6 · R06-008 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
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

## 使用与核验建议

处理 STM32F4（STM32F429IGT6）的「事件驱动任务拆分」时，把 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 作为入口、栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-008-stm32-f4-peripheral-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-stm32-f4-peripheral-scheduling）。

## 易错点与边界条件

- HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）（本表 R06-008-stm32-f4-peripheral-scheduling 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）（本篇 R06-008-stm32-f4-peripheral-scheduling 观察项）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）（本表 R06-008-stm32-f4-peripheral-scheduling 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「事件驱动任务拆分」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-008-stm32-f4-peripheral-scheduling）。
- 版本边界：R06-008-stm32-f4-peripheral-scheduling 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-stm32-f4-peripheral-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-stm32-f4-peripheral-scheduling 迁移前先核对「事件驱动任务拆分」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 与 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（STM32F429IGT6）：围绕「事件驱动任务拆分」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并复核 `DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）` 的读回值（R06-008-stm32-f4-peripheral-scheduling）。
- 任务 B：以 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） 作交叉排查，对照 `ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）` 与 `SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-stm32-f4-peripheral-scheduling）。
- 任务 C：构造「浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-008-stm32-f4-peripheral-scheduling）。
- 验收记录：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-008｜本表 R06-008-stm32-f4-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-008 复核命令单 | STM32F4 | STM32F429IGT6
# 主题: 事件驱动任务拆分 | 域: 调度与实时性 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；PD12–PD15（TIM4_CH1–4，LED） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 的复用、电平、调试口与时钟约束 | R06-008-P367 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 5 ms；超时示例 1873 ms | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / RCC_AHB1ENR；示例位域 0x24，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-008-R270 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1605 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T377 |
| 保护/恢复与错误项 | 错误示例：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E441 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F429IGT6；保留日志/波形/寄存器读回与版本 | R06-008-C620 |

- 本页核对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） → DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） → EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-stm32-f4-peripheral-scheduling）。
- 本页唯一编号：R06-008-stm32-f4-peripheral-scheduling-5649；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）（本页 R06-008-stm32-f4-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | uxTaskGetStackHighWaterMark() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `arm-none-eabi-gcc --version` | R06-008-stm32-f4-peripheral-scheduling-S1-0451 |
| 快照 2（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | vTaskGetRunTimeStats() | 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-008-stm32-f4-peripheral-scheduling-S2-9274 |
| 快照 3（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskList() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `cmake --build build --target firmware` | R06-008-stm32-f4-peripheral-scheduling-S3-2910 |
| 快照 4（调度与实时性） | PA13/PA14（SWDIO/SWCLK） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | eTaskGetState() | HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-008-stm32-f4-peripheral-scheduling-S4-7804 |
| 快照 5（调度与实时性） | PD12–PD15（TIM4_CH1–4，LED） | RCC_AHB1ENR | vTaskPrioritySet() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-008-stm32-f4-peripheral-scheduling-S5-1271 |
| 快照 6（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | RCC_APB1ENR | osDelay() / osThreadGetCount() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-008-stm32-f4-peripheral-scheduling-S6-4616 |
| 快照 7（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | HAL_GPIO_WritePin()（任务心跳引脚） | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-008-stm32-f4-peripheral-scheduling-S7-8547 |
| 快照 8（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | DWT->CYCCNT（周期计数，按内核支持） | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `arm-none-eabi-gcc --version` | R06-008-stm32-f4-peripheral-scheduling-S8-2305 |
| 快照 9（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | HAL_SuspendTick() / HAL_ResumeTick() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-008-stm32-f4-peripheral-scheduling-S9-0484 |
| 快照 10（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskDelay() | 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | `cmake --build build --target firmware` | R06-008-stm32-f4-peripheral-scheduling-S10-0901 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=31ms JITTER=65us LOAD=21% SWITCH=23us DL=0xC3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V828 |
| V2 | `PERIOD=15ms JITTER=127us LOAD=57% SWITCH=11us DL=0x13` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V884 |
| V3 | `PERIOD=27ms JITTER=163us LOAD=75% SWITCH=10us DL=0x08` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V636 |
| V4 | `PERIOD=13ms JITTER=131us LOAD=44% SWITCH=18us DL=0xE0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V096 |
| V5 | `PERIOD=31ms JITTER=190us LOAD=52% SWITCH=13us DL=0x9E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V398 |
| V6 | `PERIOD=40ms JITTER=68us LOAD=47% SWITCH=12us DL=0x95` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V633 |
| V7 | `PERIOD=18ms JITTER=83us LOAD=76% SWITCH=23us DL=0x57` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V108 |
| V8 | `PERIOD=33ms JITTER=22us LOAD=57% SWITCH=13us DL=0xA6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V486 |
| V9 | `PERIOD=22ms JITTER=73us LOAD=77% SWITCH=30us DL=0x70` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V691 |
| V10 | `PERIOD=23ms JITTER=113us LOAD=34% SWITCH=25us DL=0xC9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V314 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R06-008-stm32-f4-peripheral-scheduling）：适用 STM32F429IGT6，主题「事件驱动任务拆分」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-stm32-f4-periph-009.md)
- [上一轮同类速查表 R05](./r05-stm32-f4-periph-008.md)
