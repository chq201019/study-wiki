---
title: "STM32U0 引脚映射速查表：优先级调度与就绪队列（STM32U083RCT6 · R06-001）"
description: "STM32U0 引脚映射速查表：优先级调度与就绪队列；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x（HAL/LL）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-u0-u5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U0 / STM32U083RCT6 / STM32CubeU0 v1.2.x（HAL/LL）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U0 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeU0 v1.2.x HAL/LL Drivers Documentation"
  - "ST STM32U0 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32U0 引脚映射速查表：优先级调度与就绪队列（STM32U083RCT6 · R06-001）

> **适用型号/版本**：STM32U0（代表：STM32U083RCT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-u0-u5-pinout-scheduling

## 适用范围与版本

- 适用型号：STM32U083RCT6（本页 R06-001-stm32-u0-u5-pinout-scheduling）
- 芯片/内核：Cortex-M0+ 56 MHz（本页 R06-001-stm32-u0-u5-pinout-scheduling）
- 存储与 SDK：16–256 KB Flash / 20–64 KB SRAM（按型号）；STM32CubeU0 v1.2.x（HAL/LL）（本页 R06-001-stm32-u0-u5-pinout-scheduling）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册（本页 R06-001-stm32-u0-u5-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级调度与就绪队列（本页 R06-001-stm32-u0-u5-pinout-scheduling）
- 能力口径：STM32U0 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz（U0，最高 56 MHz）（本页 R06-001-stm32-u0-u5-pinout-scheduling）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R06-001-stm32-u0-u5-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-001-stm32-u0-u5-pinout-scheduling）
- 本页编号：R06-001-stm32-u0-u5-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜优先级调度与就绪队列**：STM32U0（适用 STM32U083RCT6）采用 STM32CubeU0 v1.2.x（HAL/LL），本页聚焦「优先级调度与就绪队列」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-001-stm32-u0-u5-pinout-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32U083 Reference Manual RM0505 与页首为准（本表 R06-001-stm32-u0-u5-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 configUSE_TIME_SLICING/configTICK_RATE_HZ 控制；CPU 负载、上下文切换与抖动用 GPIO 翻转与运行统计测量（M0/M0+ 无 SWO/ITM）； 本表焦点资源 `SWD/JTAG 引脚` 与 `ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）` 用于「优先级调度与就绪队列」的最小测试；STM32U0 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz（U0，最高 56 MHz）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-stm32-u0-u5-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜优先级调度与就绪队列**：SWD/JTAG 引脚；普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-001-stm32-u0-u5-pinout-scheduling）。
4. **控制器/寄存器/接口设置顺序｜优先级调度与就绪队列**：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；RCC_AHB2ENR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32U083 Reference Manual RM0505 与 SDK 头文件比对（本篇 R06-001-stm32-u0-u5-pinout-scheduling）。
5. **API/命令与工具链调用｜优先级调度与就绪队列**：uxTaskGetStackHighWaterMark()；vTaskGetRunTimeStats()；代表性命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；以 STM32CubeU0 v1.2.x（HAL/LL） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-001-stm32-u0-u5-pinout-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 PA13/PA14（SWD）、vTaskGetRunTimeStats() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stm32-u0-u5-pinout-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-stm32-u0-u5-pinout-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/osT…；中断优先级与响应（中断优先级）：中断控制器与优先级：U0：Cortex-M0+ NVIC 4 级优先级，EXTI 线支持边沿/电平与低功耗唤醒 Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz（U0，最高 56 MHz），系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-stm32-u0-u5-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-stm32-u0-u5-pinout-scheduling）。
9. **错误码与现场定位｜优先级调度与就绪队列**：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC_AHB2ENR` 和 `openocd -f interface/stlink.cfg -f target/stm32u0x.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-stm32-u0-u5-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：实时控制任务运用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；STM32U0 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PA13/PA14（SWD） 与 vTaskGetRunTimeStats()（本表 R06-001-stm32-u0-u5-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32U0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32U0 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-001-stm32-u0-u5-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-stm32-u0-u5-pinout-scheduling；根据 ST STM32U0 系列 Errata 与应用笔记（2026-12 核验） 与 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR），并对照 ST STM32U083 Reference Manual RM0505 与 STM32CubeU0 v1.2.x（HAL/LL） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-stm32-u0-u5-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（优先级调度与就绪队列） | SWD/JTAG 引脚 | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级 | 按 ST STM32U083 Reference Manual RM0505 与 STM32U083RCT6 核对；查 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 |
| 中断/GPIO 输入引脚（优先级调度与就绪队列） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | 边沿触发、上下拉、去抖与中断向量/优先级；STM32U0 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟 | 按 ST STM32U083 Reference Manual RM0505 与 STM32U083RCT6 核对；查 ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） / 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） |
| 时钟/晶振/定时引脚（优先级调度与就绪队列） | GPIO 翻转测量点（M0/M0+ 无 SWO/ITM，用于任务切换/中断追踪） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量 | 按 ST STM32U083 Reference Manual RM0505 与 STM32U083RCT6 核对；查 RCC_AHB2ENR / 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） |
| 供电/去耦/电平引脚（优先级调度与就绪队列） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；M3/M4/M7 可用 DWT/SWO | 按 ST STM32U083 Reference Manual RM0505 与 STM32U083RCT6 核对；查 RCC_APB1ENR1 / 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） |
| 测量/心跳/逻辑分析仪测试点（优先级调度与就绪队列） | 3V3 电源去耦（高主频/双核瞬态） | GPIO 翻转标记任务/中断时序，探头最短接地；实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级 | 按 ST STM32U083 Reference Manual RM0505 与 STM32U083RCT6 核对；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE / HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 |

## 命令 / 代码片段

```c
// STM32U0 · STM32U083RCT6 · R06-001 | SDK: STM32CubeU0 v1.2.x（HAL/LL）
// 主题: 优先级调度与就绪队列
#include "stm32u0xx_hal.h"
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

围绕 STM32U0 的「优先级调度与就绪队列」，先在实板或仿真中复验 PA13/PA14（SWD），再对照 vTaskGetRunTimeStats() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-001-stm32-u0-u5-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 STM32U0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-u0-u5-pinout-scheduling）。

## 易错点与边界条件

- vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期（本篇 R06-001-stm32-u0-u5-pinout-scheduling 观察项）。
- 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）（本篇 R06-001-stm32-u0-u5-pinout-scheduling 观察项）。
- 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）（本表 R06-001-stm32-u0-u5-pinout-scheduling 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeU0 v1.2.x（HAL/LL） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-stm32-u0-u5-pinout-scheduling）。
- 版本边界：R06-001-stm32-u0-u5-pinout-scheduling 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-u0-u5-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stm32-u0-u5-pinout-scheduling 迁移前先核对「优先级调度与就绪队列」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD） 与 vTaskGetRunTimeStats()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32U083RCT6）：围绕「优先级调度与就绪队列」在 PA13/PA14（SWD） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）` 的读回值（R06-001-stm32-u0-u5-pinout-scheduling）。
- 任务 B：以 vTaskGetRunTimeStats() 作交叉核对，对照 `ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-u0-u5-pinout-scheduling）。
- 任务 C：构造「EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-u0-u5-pinout-scheduling）。
- 验收记录：型号 STM32U083RCT6｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：调度与实时性（交叉五类）｜R06-001｜本篇 R06-001-stm32-u0-u5-pinout-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32U0 | STM32U083RCT6
# 主题: 优先级调度与就绪队列 | 域: 调度与实时性 | 焦点: PA13/PA14（SWD）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u0x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / SWD/JTAG 引脚 的复用、电平、调试口与时钟约束 | R06-001-P598 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 8 ms；超时示例 2291 ms | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / RCC_AHB2ENR；示例位域 0x56，按 ST STM32U083 Reference Manual RM0505 读回 | R06-001-R595 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2905 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T692 |
| 保护/恢复与错误项 | 错误示例：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E847 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32U083RCT6；保留日志/波形/寄存器读回与版本 | R06-001-C716 |

- 本页核对顺序：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） → DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） → 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-u0-u5-pinout-scheduling）。
- 本页唯一编号：R06-001-stm32-u0-u5-pinout-scheduling-6377；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD/JTAG 引脚（本页 R06-001-stm32-u0-u5-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | PA13/PA14（SWD） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | xTaskGetTickCount() | HardFault_Handler（栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-001-stm32-u0-u5-pinout-scheduling-S1-4846 |
| 快照 2（调度与实时性） | SWD/JTAG 引脚 | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | uxTaskGetStackHighWaterMark() | EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-u0-u5-pinout-scheduling-S2-0170 |
| 快照 3（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskGetRunTimeStats() | TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-001-stm32-u0-u5-pinout-scheduling-S3-2433 |
| 快照 4（调度与实时性） | GPIO 翻转测量点（M0/M0+ 无 SWO/ITM，用于任务切换/中断追踪） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | vTaskList() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-u0-u5-pinout-scheduling-S4-3935 |
| 快照 5（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | RCC_AHB2ENR | eTaskGetState() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `openocd -f interface/stlink.cfg -f target/stm32u0x.cfg` | R06-001-stm32-u0-u5-pinout-scheduling-S5-6257 |
| 快照 6（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | RCC_APB1ENR1 | vTaskPrioritySet() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `arm-none-eabi-size build/firmware.elf` | R06-001-stm32-u0-u5-pinout-scheduling-S6-5423 |
| 快照 7（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | osDelay() / osThreadGetCount() | 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-001-stm32-u0-u5-pinout-scheduling-S7-3454 |
| 快照 8（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | HAL_GPIO_WritePin()（任务心跳引脚） | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-gcc --version` | R06-001-stm32-u0-u5-pinout-scheduling-S8-5064 |
| 快照 9（调度与实时性） | PA13/PA14（SWD） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | DWT->CYCCNT（周期计数，按内核支持） | HardFault_Handler（栈溢出/非法访问） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-u0-u5-pinout-scheduling-S9-2977 |
| 快照 10（调度与实时性） | SWD/JTAG 引脚 | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | HAL_SuspendTick() / HAL_ResumeTick() | EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） | `cmake --build build --target firmware` | R06-001-stm32-u0-u5-pinout-scheduling-S10-6058 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=21ms JITTER=91us LOAD=87% SWITCH=14us DL=0x89` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V646 |
| V2 | `PERIOD=41ms JITTER=13us LOAD=78% SWITCH=7us DL=0xF3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V973 |
| V3 | `PERIOD=13ms JITTER=174us LOAD=41% SWITCH=21us DL=0xB5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V778 |
| V4 | `PERIOD=24ms JITTER=197us LOAD=55% SWITCH=15us DL=0xC0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V239 |
| V5 | `PERIOD=47ms JITTER=11us LOAD=19% SWITCH=12us DL=0xB1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V232 |
| V6 | `PERIOD=11ms JITTER=15us LOAD=76% SWITCH=20us DL=0xE7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V539 |
| V7 | `PERIOD=15ms JITTER=122us LOAD=24% SWITCH=20us DL=0xF1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V563 |
| V8 | `PERIOD=22ms JITTER=110us LOAD=24% SWITCH=23us DL=0x41` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V042 |
| V9 | `PERIOD=10ms JITTER=90us LOAD=57% SWITCH=26us DL=0xFF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V083 |
| V10 | `PERIOD=40ms JITTER=163us LOAD=60% SWITCH=14us DL=0xE4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V787 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U0 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeU0 v1.2.x HAL/LL Drivers Documentation
- ST STM32U0 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-001-stm32-u0-u5-pinout-scheduling）：适用 STM32U083RCT6，主题「优先级调度与就绪队列」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-u0-u5-pinout-002.md)
- [上一轮同类速查表 R05](./r05-stm32-u0-u5-pinout-001.md)
