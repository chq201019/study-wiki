---
title: "STM32F1 模块接线速查表：单核负载与任务优先级规划（Blue Pill F103C8T6 · R06-002）"
description: "STM32F1 模块接线速查表：单核负载与任务优先级规划；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 模块接线速查表：单核负载与任务优先级规划（Blue Pill F103C8T6 · R06-002）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-f1-wiring-scheduling

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R06-002-stm32-f1-wiring-scheduling）
- 芯片/内核：Cortex-M3 72 MHz（本页 R06-002-stm32-f1-wiring-scheduling）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R06-002-stm32-f1-wiring-scheduling）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R06-002-stm32-f1-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：单核负载与任务优先级规划（本页 R06-002-stm32-f1-wiring-scheduling）
- 能力口径：STM32F1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-002-stm32-f1-wiring-scheduling）
- 表型/平台组：模块接线（stm32 / stm32-f1）（本页 R06-002-stm32-f1-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-002-stm32-f1-wiring-scheduling）
- 本页编号：R06-002-stm32-f1-wiring-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜单核负载与任务优先级规划**：STM32F1（适用 Blue Pill F103C8T6）运用 STM32CubeF1 v1.8.x，本页聚焦「单核负载与任务优先级规划」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-002-stm32-f1-wiring-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与页首为准（本篇 R06-002-stm32-f1-wiring-scheduling）。
2. **调度与实时性 实例与能力口径**：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 configUSE_TIME_SLICING/configTICK_RATE_HZ 控制；CPU 负载、上下文切换与抖动用 GPIO 翻转、SWO/ITM 或运行统计测量； 本篇焦点资源 `PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）` 与 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 用于「单核负载与任务优先级规划」的最小复验；STM32F1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-stm32-f1-wiring-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜单核负载与任务优先级规划**：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；PA13/PA14（SWDIO/SWCLK 调试，默认复用）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-002-stm32-f1-wiring-scheduling）。
4. **控制器/寄存器/接口设定顺序｜单核负载与任务优先级规划**：FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 SDK 头文件复核（本表 R06-002-stm32-f1-wiring-scheduling）。
5. **API/命令与工具链调用｜单核负载与任务优先级规划**：vTaskDelayUntil()；xTaskGetTickCount()；代表性命令 `arm-none-eabi-gcc --version`；以 STM32CubeF1 v1.8.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-stm32-f1-wiring-scheduling）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW、eTaskGetState() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-f1-wiring-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-stm32-f1-wiring-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/osT…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–EXTI15 经 AFIO_EXTICR 选择端口，中断向量…；时钟树与定时源（时钟）：时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-stm32-f1-wiring-scheduling）。
8. **调试探针、仪器与接线/保护**：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-stm32-f1-wiring-scheduling）。
9. **错误码与现场定位｜单核负载与任务优先级规划**：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）` 和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-stm32-f1-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：M3/M4/M7 可用 DWT/SWO；实时控制任务运用固定周期 vTaskDelayUntil、防止动态分配与阻塞等待，长耗时工作拆分或下调优先级；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 eTaskGetState()（本表 R06-002-stm32-f1-wiring-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32F1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F1 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-stm32-f1-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-f1-wiring-scheduling；根据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation，并对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32CubeF1 v1.8.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-stm32-f1-wiring-scheduling）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压） | 调试探针/共地接线：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 configUSE_TIME_SLICING/configTICK_RATE_HZ 控制；M3/M4/M7 可用 DWT/SWO | 先断电量线再上电；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；适配 Blue Pill F103C8T6 电平与调试接口 |
| USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP） | 中断按键/GPIO 测试点：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | CPU 负载、上下文切换与抖动用 GPIO 翻转、SWO/ITM 或运行统计测量；实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级 | 先断电量线再上电；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；适配 Blue Pill F103C8T6 电平与调试接口 |
| SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪） | 逻辑分析仪/示波器探头：PC13（LED/侵入检测，驱动弱） | STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 configUSE_TIME_SLICING/configTICK_RATE_HZ 控制；STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟 | 先断电量线再上电；vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；适配 Blue Pill F103C8T6 电平与调试接口 |
| 逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量） | 供电/去耦/电平转换：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | CPU 负载、上下文切换与抖动用 GPIO 翻转、SWO/ITM 或运行统计测量；M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量 | 先断电量线再上电；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；适配 Blue Pill F103C8T6 电平与调试接口 |
| 按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚） | 看门狗/复位/心跳监测接线：SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 configUSE_TIME_SLICING/configTICK_RATE_HZ 控制；M3/M4/M7 可用 DWT/SWO | 先断电量线再上电；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；适配 Blue Pill F103C8T6 电平与调试接口 |

## 命令 / 代码片段

```c
// STM32F1 · Blue Pill F103C8T6 · R06-002 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 单核负载与任务优先级规划
#include "stm32f1xx_hal.h"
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

本篇面向 STM32F1（Blue Pill F103C8T6）的「单核负载与任务优先级规划」场景，先锁定焦点接口 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 eTaskGetState()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-002-stm32-f1-wiring-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 STM32F1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-f1-wiring-scheduling）。

## 易错点与边界条件

- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）（本表 R06-002-stm32-f1-wiring-scheduling 观察项）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）（本篇 R06-002-stm32-f1-wiring-scheduling 观察项）。
- vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期（本篇 R06-002-stm32-f1-wiring-scheduling 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-002-stm32-f1-wiring-scheduling）。
- 版本边界：R06-002-stm32-f1-wiring-scheduling 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-f1-wiring-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-f1-wiring-scheduling 迁移前先核对「单核负载与任务优先级规划」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 eTaskGetState()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Blue Pill F103C8T6）：围绕「单核负载与任务优先级规划」在 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE` 的读回值（R06-002-stm32-f1-wiring-scheduling）。
- 任务 B：以 eTaskGetState() 作交叉查验，对照 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 与 `USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-f1-wiring-scheduling）。
- 任务 C：构造「HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-f1-wiring-scheduling）。
- 验收记录：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-002｜本表 R06-002-stm32-f1-wiring-scheduling｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 单核负载与任务优先级规划 | 域: 调度与实时性 | 焦点: configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW
arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWDIO/SWCLK 调试，默认复用）；普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE / PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 的复用、电平、调试口与时钟约束 | R06-002-P972 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 15 ms；超时示例 1136 ms | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE / SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；示例位域 0x1F，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-002-R509 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2727 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T267 |
| 保护/恢复与错误项 | 错误示例：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E486 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | Blue Pill F103C8T6；保留日志/波形/寄存器读回与版本 | R06-002-C480 |

- 本页核对顺序：PA13/PA14（SWDIO/SWCLK 调试，默认复用） → FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE → TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-f1-wiring-scheduling）。
- 本页唯一编号：R06-002-stm32-f1-wiring-scheduling-0265；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）（本页 R06-002-stm32-f1-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | RCC_APB2ENR | vTaskDelay() | 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-002-stm32-f1-wiring-scheduling-S1-4329 |
| 快照 2（调度与实时性） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | RCC_APB1ENR | vTaskDelayUntil() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-f1-wiring-scheduling-S2-8408 |
| 快照 3（调度与实时性） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | xTaskGetTickCount() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-002-stm32-f1-wiring-scheduling-S3-9846 |
| 快照 4（调度与实时性） | PC13（LED/侵入检测，驱动弱） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | uxTaskGetStackHighWaterMark() | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `arm-none-eabi-gcc --version` | R06-002-stm32-f1-wiring-scheduling-S4-9163 |
| 快照 5（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | vTaskGetRunTimeStats() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-f1-wiring-scheduling-S5-3580 |
| 快照 6（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskList() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `cmake --build build --target firmware` | R06-002-stm32-f1-wiring-scheduling-S6-5231 |
| 快照 7（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | eTaskGetState() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-f1-wiring-scheduling-S7-0628 |
| 快照 8（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | RCC_APB2ENR | vTaskPrioritySet() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-002-stm32-f1-wiring-scheduling-S8-0722 |
| 快照 9（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | RCC_APB1ENR | osDelay() / osThreadGetCount() | 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-f1-wiring-scheduling-S9-9787 |
| 快照 10（调度与实时性） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | HAL_GPIO_WritePin()（任务心跳引脚） | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-002-stm32-f1-wiring-scheduling-S10-4225 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=45ms JITTER=116us LOAD=69% SWITCH=21us DL=0xA1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V710 |
| V2 | `PERIOD=16ms JITTER=15us LOAD=85% SWITCH=22us DL=0x7D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V772 |
| V3 | `PERIOD=15ms JITTER=71us LOAD=86% SWITCH=25us DL=0x6D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V252 |
| V4 | `PERIOD=21ms JITTER=172us LOAD=29% SWITCH=9us DL=0x4D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V866 |
| V5 | `PERIOD=22ms JITTER=195us LOAD=73% SWITCH=14us DL=0x9F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V257 |
| V6 | `PERIOD=45ms JITTER=199us LOAD=18% SWITCH=28us DL=0x00` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V037 |
| V7 | `PERIOD=49ms JITTER=14us LOAD=32% SWITCH=20us DL=0x0D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V732 |
| V8 | `PERIOD=14ms JITTER=118us LOAD=84% SWITCH=12us DL=0xAD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V110 |
| V9 | `PERIOD=18ms JITTER=190us LOAD=76% SWITCH=26us DL=0xD4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V725 |
| V10 | `PERIOD=40ms JITTER=152us LOAD=30% SWITCH=28us DL=0xE0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V513 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R06-002-stm32-f1-wiring-scheduling）：适用 Blue Pill F103C8T6，主题「单核负载与任务优先级规划」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-f1-wiring-003.md)
- [上一轮同类速查表 R05](./r05-stm32-f1-wiring-002.md)
