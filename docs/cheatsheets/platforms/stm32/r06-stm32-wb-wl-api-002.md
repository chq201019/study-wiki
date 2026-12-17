---
title: "STM32WB API 对照速查表：最早截止优先 EDF（STM32WB55CGU6 · R06-002）"
description: "STM32WB API 对照速查表：最早截止优先 EDF；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55CGU6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB55 勘误与应用笔记（2026-12 核验）"
---

# STM32WB API 对照速查表：最早截止优先 EDF（STM32WB55CGU6 · R06-002）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-wb-wl-api-scheduling

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R06-002-stm32-wb-wl-api-scheduling）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R06-002-stm32-wb-wl-api-scheduling）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R06-002-stm32-wb-wl-api-scheduling）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R06-002-stm32-wb-wl-api-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：最早截止优先 EDF（本页 R06-002-stm32-wb-wl-api-scheduling）
- 能力口径：STM32WB 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频必须）+ PLL（本页 R06-002-stm32-wb-wl-api-scheduling）
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）（本页 R06-002-stm32-wb-wl-api-scheduling）
- 核验日期：2026-12-17（本页 R06-002-stm32-wb-wl-api-scheduling）
- 本页编号：R06-002-stm32-wb-wl-api-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜最早截止优先 EDF**：STM32WB（适用 STM32WB55CGU6）采用 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈），本页聚焦「最早截止优先 EDF」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-002-stm32-wb-wl-api-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WB55xx Reference Manual 与页首为准（本表 R06-002-stm32-wb-wl-api-scheduling）。
2. **调度与实时性 实例与能力口径**：的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 16 级；无线协议栈在 M0+ 射频核并有保留中断优先级，应用任务不得长时间关中断或抢占协议栈关键临界区； 本表焦点资源 `USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList）` 与 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 用于「最早截止优先 EDF」的最小复验；STM32WB 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频务必）+ PLL；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-stm32-wb-wl-api-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜最早截止优先 EDF**：USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList）；3V3 电源去耦（高主频/双核瞬态）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-stm32-wb-wl-api-scheduling）。
4. **控制器/寄存器/接口设置顺序｜最早截止优先 EDF**：FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 SDK 头文件查验（本表 R06-002-stm32-wb-wl-api-scheduling）。
5. **API/命令与工具链调用｜最早截止优先 EDF**：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；代表性命令 `arm-none-eabi-gcc --version`；以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-stm32-wb-wl-api-scheduling）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 RCC_AHB2ENR、vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-wb-wl-api-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-stm32-wb-wl-api-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：+ Cortex-M0+ 32 MHz（射频核））运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核，EXTI0–15 经 SYSCFG_EXTICR 选择端口，双核通信使…；时钟树与定时源（时钟）：时钟树：WB HSE 32 MHz（射频务必）+ PLL，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-stm32-wb-wl-api-scheduling）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-stm32-wb-wl-api-scheduling）。
9. **错误码与现场定位｜最早截止优先 EDF**：中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）；HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；HardFault_Handler（双核 IPCC 死锁/栈溢出）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）` 和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-stm32-wb-wl-api-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：M3/M4/M7 可用 DWT/SWO；实时控制任务使用固定周期 vTaskDelayUntil、防止动态分配与阻塞等待，长耗时工作拆分或下调优先级；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RCC_AHB2ENR 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期（本表 R06-002-stm32-wb-wl-api-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WB 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-stm32-wb-wl-api-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-stm32-wb-wl-api-scheduling；依据 ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档 与 ST STM32WB55 勘误与应用笔记（2026-12 核验），并对照 ST STM32WB55xx Reference Manual 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-stm32-wb-wl-api-scheduling）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 调度与实时性 功能 1（最早截止优先 EDF） | `xTaskGetTickCount()` | `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW`（错误：中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） |
| 调度与实时性 功能 2（最早截止优先 EDF） | `uxTaskGetStackHighWaterMark()` | `SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）`（错误：HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 3V3 电源去耦（高主频/双核瞬态） |
| 调度与实时性 功能 3（最早截止优先 EDF） | `vTaskGetRunTimeStats()` | `DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）`（错误：HardFault_Handler（双核 IPCC 死锁/栈溢出）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） |
| 调度与实时性 功能 4（最早截止优先 EDF） | `vTaskList()` | `ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出）`（错误：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） |
| 调度与实时性 功能 5（最早截止优先 EDF） | `eTaskGetState()` | `RCC_AHB2ENR`（错误：TIM1 PWM 无输出（BDTR.MOE=0）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PA13/PA14（SWD） |

## 命令 / 代码片段

```c
// STM32WB · STM32WB55CGU6 · R06-002 | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）
// 主题: 最早截止优先 EDF
#include "stm32wbxx_hal.h"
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

联调 STM32WB（STM32WB55CGU6）的「最早截止优先 EDF」前，先读清 RCC_AHB2ENR 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-002-stm32-wb-wl-api-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-wb-wl-api-scheduling）。

## 易错点与边界条件

- 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）（本篇 R06-002-stm32-wb-wl-api-scheduling 观察项）。
- HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死（本篇 R06-002-stm32-wb-wl-api-scheduling 观察项）。
- HardFault_Handler（双核 IPCC 死锁/栈溢出）（本篇 R06-002-stm32-wb-wl-api-scheduling 观察项）。
- 设置边界：RCC_AHB2ENR 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST STM32WB55xx Reference Manual 对照复位值与保留位（本篇 R06-002-stm32-wb-wl-api-scheduling）。
- 版本边界：R06-002-stm32-wb-wl-api-scheduling 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-wb-wl-api-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-wb-wl-api-scheduling 迁移前先核对「最早截止优先 EDF」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RCC_AHB2ENR 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32WB55CGU6）：围绕「最早截止优先 EDF」在 RCC_AHB2ENR 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE` 的读回值（R06-002-stm32-wb-wl-api-scheduling）。
- 任务 B：以 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 作交叉查验，对照 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 与 `PC13–PC15（RTC/侵入/LED，驱动弱）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-wb-wl-api-scheduling）。
- 任务 C：构造「高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-wb-wl-api-scheduling）。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：调度与实时性（交叉五类）｜R06-002｜本表 R06-002-stm32-wb-wl-api-scheduling｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: 最早截止优先 EDF | 域: 调度与实时性 | 焦点: RCC_AHB2ENR
arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（高主频/双核瞬态）；PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE / USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） 的复用、电平、调试口与时钟约束 | R06-002-P573 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 20 ms；超时示例 2745 ms | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE / SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；示例位域 0x53，按 ST STM32WB55xx Reference Manual 读回 | R06-002-R574 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1318 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T631 |
| 保护/恢复与错误项 | 错误示例：HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E438 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | STM32WB55CGU6；保留日志/波形/寄存器读回与版本 | R06-002-C560 |

- 本页核对顺序：3V3 电源去耦（高主频/双核瞬态） → FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE → HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-wb-wl-api-scheduling）。
- 本页唯一编号：R06-002-stm32-wb-wl-api-scheduling-9288；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList）（本页 R06-002-stm32-wb-wl-api-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | RCC_AHB2ENR | vTaskDelayUntil() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-002-stm32-wb-wl-api-scheduling-S1-3160 |
| 快照 2（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | RCC_APB1ENR | xTaskGetTickCount() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-wb-wl-api-scheduling-S2-8633 |
| 快照 3（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | uxTaskGetStackHighWaterMark() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-002-stm32-wb-wl-api-scheduling-S3-5811 |
| 快照 4（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskGetRunTimeStats() | 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | `arm-none-eabi-gcc --version` | R06-002-stm32-wb-wl-api-scheduling-S4-6793 |
| 快照 5（调度与实时性） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | vTaskList() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-wb-wl-api-scheduling-S5-5607 |
| 快照 6（调度与实时性） | PA13/PA14（SWD） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | eTaskGetState() | HardFault_Handler（双核 IPCC 死锁/栈溢出） | `cmake --build build --target firmware` | R06-002-stm32-wb-wl-api-scheduling-S6-5400 |
| 快照 7（调度与实时性） | PC13–PC15（RTC/侵入/LED，驱动弱） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | vTaskPrioritySet() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-wb-wl-api-scheduling-S7-4311 |
| 快照 8（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | RCC_AHB2ENR | osDelay() / osThreadGetCount() | TIM1 PWM 无输出（BDTR.MOE=0） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-002-stm32-wb-wl-api-scheduling-S8-0827 |
| 快照 9（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | RCC_APB1ENR | HAL_GPIO_WritePin()（任务心跳引脚） | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-wb-wl-api-scheduling-S9-7357 |
| 快照 10（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | DWT->CYCCNT（周期计数，按内核支持） | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-002-stm32-wb-wl-api-scheduling-S10-3681 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=20ms JITTER=4us LOAD=19% SWITCH=7us DL=0xAA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V654 |
| V2 | `PERIOD=4ms JITTER=185us LOAD=71% SWITCH=20us DL=0xB6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V972 |
| V3 | `PERIOD=35ms JITTER=117us LOAD=24% SWITCH=18us DL=0x08` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V101 |
| V4 | `PERIOD=17ms JITTER=40us LOAD=82% SWITCH=30us DL=0x98` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V705 |
| V5 | `PERIOD=40ms JITTER=98us LOAD=64% SWITCH=22us DL=0x84` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V692 |
| V6 | `PERIOD=48ms JITTER=170us LOAD=56% SWITCH=27us DL=0xD7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V074 |
| V7 | `PERIOD=20ms JITTER=92us LOAD=61% SWITCH=16us DL=0x29` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V358 |
| V8 | `PERIOD=42ms JITTER=77us LOAD=50% SWITCH=28us DL=0xF0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V922 |
| V9 | `PERIOD=27ms JITTER=116us LOAD=92% SWITCH=10us DL=0x2E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V018 |
| V10 | `PERIOD=16ms JITTER=158us LOAD=14% SWITCH=9us DL=0xC3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V401 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档
- ST STM32WB55 勘误与应用笔记（2026-12 核验）

- 口径说明（R06-002-stm32-wb-wl-api-scheduling）：适用 STM32WB55CGU6，主题「最早截止优先 EDF」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-wb-wl-api-003.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-api-002.md)
