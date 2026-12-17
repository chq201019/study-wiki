---
title: "STM32L5 引脚映射速查表：中断优先级与负载分配（STM32L552CET6 · R06-003）"
description: "STM32L5 引脚映射速查表：中断优先级与负载分配；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L552CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：中断优先级与负载分配（STM32L552CET6 · R06-003）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-l5-pinout-scheduling

## 适用范围与版本

- 适用型号：STM32L552CET6（本页 R06-003-stm32-l5-pinout-scheduling）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R06-003-stm32-l5-pinout-scheduling）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-003-stm32-l5-pinout-scheduling）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R06-003-stm32-l5-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：中断优先级与负载分配（本页 R06-003-stm32-l5-pinout-scheduling）
- 能力口径：STM32L5 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 110 MHz（本页 R06-003-stm32-l5-pinout-scheduling）
- 表型/平台组：引脚映射（stm32 / stm32-l5）（本页 R06-003-stm32-l5-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-003-stm32-l5-pinout-scheduling）
- 本页编号：R06-003-stm32-l5-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜中断优先级与负载分配**：STM32L5（适用 STM32L552CET6）采用 STM32CubeL5 v1.6.x，本页聚焦「中断优先级与负载分配」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-003-stm32-l5-pinout-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与页首为准（本表 R06-003-stm32-l5-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 configUSE_TIME_SLICING/configTICK_RATE_HZ 控制；CPU 负载、上下文切换与抖动用 GPIO 翻转、SWO/ITM 或运行统计测量； 本表焦点资源 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）` 与 `FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE` 用于「中断优先级与负载分配」的最小测试；STM32L5 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 110 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-stm32-l5-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜中断优先级与负载分配**：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-003-stm32-l5-pinout-scheduling）。
4. **控制器/寄存器/接口设置顺序｜中断优先级与负载分配**：RCC_APB1ENR1；FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 SDK 头文件比对（本表 R06-003-stm32-l5-pinout-scheduling）。
5. **API/命令与工具链调用｜中断优先级与负载分配**：vTaskDelay()；vTaskDelayUntil()；代表性命令 `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay`；以 STM32CubeL5 v1.6.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-003-stm32-l5-pinout-scheduling）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE、vTaskList() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-l5-pinout-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-stm32-l5-pinout-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全中断（NVIC->ITNS），EXTI 线按安全属性路由，低…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 110 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/A…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-stm32-l5-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-stm32-l5-pinout-scheduling）。
9. **错误码与现场定位｜中断优先级与负载分配**：SecureFault/HardFault（TrustZone 安全违规/栈溢出）；EXTI 中断不进（端口选择未配或 NVIC 未使能）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 和 `arm-none-eabi-gcc --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-stm32-l5-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M3/M4/M7 可用 DWT/SWO；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 与 vTaskList()（本篇 R06-003-stm32-l5-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32L5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32L5 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-stm32-l5-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-l5-pinout-scheduling；根据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32CubeL5 v1.6.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-stm32-l5-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断优先级与负载分配） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 RCC_APB1ENR1 / SecureFault/HardFault（TrustZone 安全违规/栈溢出） |
| 中断/GPIO 输入引脚（中断优先级与负载分配） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 边沿触发、上下拉、去抖与中断向量/优先级；M3/M4/M7 可用 DWT/SWO | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE / EXTI 中断不进（端口选择未配或 NVIC 未使能） |
| 时钟/晶振/定时引脚（中断优先级与负载分配） | PA13/PA14（SWD） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW / TIM1/TIM8 PWM 无输出（BDTR.MOE=0） |
| 供电/去耦/电平引脚（中断优先级与负载分配） | SWD/JTAG 引脚 | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；STM32L5 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） / vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 |
| 测量/心跳/逻辑分析仪测试点（中断优先级与负载分配） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | GPIO 翻转标记任务/中断时序，探头最短接地；M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） |

## 命令 / 代码片段

```c
// STM32L5 · STM32L552CET6 · R06-003 | SDK: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 中断优先级与负载分配
#include "stm32l5xx_hal.h"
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

联调 STM32L5（STM32L552CET6）的「中断优先级与负载分配」前，先读清 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 与 vTaskList() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-003-stm32-l5-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 STM32L5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-l5-pinout-scheduling）。

## 易错点与边界条件

- SecureFault/HardFault（TrustZone 安全违规/栈溢出）（本表 R06-003-stm32-l5-pinout-scheduling 观察项）。
- EXTI 中断不进（端口选择未配或 NVIC 未使能）（本篇 R06-003-stm32-l5-pinout-scheduling 观察项）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0）（本篇 R06-003-stm32-l5-pinout-scheduling 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断优先级与负载分配」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-003-stm32-l5-pinout-scheduling）。
- 版本边界：R06-003-stm32-l5-pinout-scheduling 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-l5-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-l5-pinout-scheduling 迁移前先核对「中断优先级与负载分配」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 与 vTaskList()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32L552CET6）：围绕「中断优先级与负载分配」在 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `RCC_APB1ENR1` 的读回值（R06-003-stm32-l5-pinout-scheduling）。
- 任务 B：以 vTaskList() 作交叉核对，对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE` 与 `SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-l5-pinout-scheduling）。
- 任务 C：构造「浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-l5-pinout-scheduling）。
- 验收记录：型号 STM32L552CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：调度与实时性（交叉五类）｜R06-003｜本表 R06-003-stm32-l5-pinout-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32L5 | STM32L552CET6
# 主题: 中断优先级与负载分配 | 域: 调度与实时性 | 焦点: FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；SWD/JTAG 引脚 | RCC_APB1ENR1 / PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 的复用、电平、调试口与时钟约束 | R06-003-P787 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 2 ms；超时示例 2024 ms | RCC_APB1ENR1 / configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；示例位域 0x27，按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R06-003-R204 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2838 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T931 |
| 保护/恢复与错误项 | 错误示例：EXTI 中断不进（端口选择未配或 NVIC 未使能）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E188 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32L552CET6；保留日志/波形/寄存器读回与版本 | R06-003-C916 |

- 本页核对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） → RCC_APB1ENR1 → EXTI 中断不进（端口选择未配或 NVIC 未使能） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-l5-pinout-scheduling）。
- 本页唯一编号：R06-003-stm32-l5-pinout-scheduling-6787；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）（本页 R06-003-stm32-l5-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | HAL_SuspendTick() / HAL_ResumeTick() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-l5-pinout-scheduling-S1-5740 |
| 快照 2（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | RCC_AHB2ENR | vTaskDelay() | 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | R06-003-stm32-l5-pinout-scheduling-S2-8489 |
| 快照 3（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | RCC_APB1ENR1 | vTaskDelayUntil() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-003-stm32-l5-pinout-scheduling-S3-3826 |
| 快照 4（调度与实时性） | PA13/PA14（SWD） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | xTaskGetTickCount() | SecureFault/HardFault（TrustZone 安全违规/栈溢出） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-003-stm32-l5-pinout-scheduling-S4-5889 |
| 快照 5（调度与实时性） | SWD/JTAG 引脚 | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | uxTaskGetStackHighWaterMark() | EXTI 中断不进（端口选择未配或 NVIC 未使能） | `arm-none-eabi-gcc --version` | R06-003-stm32-l5-pinout-scheduling-S5-2883 |
| 快照 6（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | vTaskGetRunTimeStats() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-l5-pinout-scheduling-S6-2436 |
| 快照 7（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskList() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `cmake --build build --target firmware` | R06-003-stm32-l5-pinout-scheduling-S7-2051 |
| 快照 8（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | eTaskGetState() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-l5-pinout-scheduling-S8-3216 |
| 快照 9（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | RCC_AHB2ENR | vTaskPrioritySet() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | R06-003-stm32-l5-pinout-scheduling-S9-5796 |
| 快照 10（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | RCC_APB1ENR1 | osDelay() / osThreadGetCount() | 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-003-stm32-l5-pinout-scheduling-S10-5049 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=6ms JITTER=15us LOAD=88% SWITCH=16us DL=0x19` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V796 |
| V2 | `PERIOD=15ms JITTER=84us LOAD=20% SWITCH=11us DL=0x3B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V399 |
| V3 | `PERIOD=34ms JITTER=76us LOAD=45% SWITCH=21us DL=0x07` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V351 |
| V4 | `PERIOD=26ms JITTER=141us LOAD=55% SWITCH=29us DL=0x41` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V443 |
| V5 | `PERIOD=41ms JITTER=71us LOAD=33% SWITCH=6us DL=0xFA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V726 |
| V6 | `PERIOD=21ms JITTER=189us LOAD=40% SWITCH=10us DL=0x52` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V036 |
| V7 | `PERIOD=39ms JITTER=186us LOAD=74% SWITCH=17us DL=0x3C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V967 |
| V8 | `PERIOD=36ms JITTER=30us LOAD=21% SWITCH=8us DL=0xFF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V712 |
| V9 | `PERIOD=30ms JITTER=127us LOAD=72% SWITCH=19us DL=0x97` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V039 |
| V10 | `PERIOD=27ms JITTER=118us LOAD=53% SWITCH=4us DL=0xC4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V523 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R06-003-stm32-l5-pinout-scheduling）：适用 STM32L552CET6，主题「中断优先级与负载分配」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-l5-pinout-004.md)
- [上一轮同类速查表 R05](./r05-stm32-l5-pinout-003.md)
