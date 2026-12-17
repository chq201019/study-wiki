---
title: "跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：优先级反转与继承（STM32F1 ↔ RP2040 · R06-007）"
description: "STM32F1 ↔ RP2040 API 对照速查表：优先级反转与继承；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：优先级反转与继承（STM32F1 ↔ RP2040 · R06-007）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-error-api-scheduling

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040（本页 R06-007-cross-error-api-scheduling）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-007-cross-error-api-scheduling）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-007-cross-error-api-scheduling）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-007-cross-error-api-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级反转与继承（本页 R06-007-cross-error-api-scheduling）
- 能力口径 A：STM32F1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-007-cross-error-api-scheduling）
- 能力口径 B：RP2040 的 调度与实时性 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-007-cross-error-api-scheduling）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R06-007-cross-error-api-scheduling）
- 核验日期：2026-12-17（本页 R06-007-cross-error-api-scheduling）
- 本页编号：R06-007-cross-error-api-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F1 ↔ RP2040**：本页比较 STM32F1 与 RP2040 在「优先级反转与继承」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-007-cross-error-api-scheduling；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-007-cross-error-api-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） 与 get_core_num()（SDK 查询当前核） 分别来自两侧，不能混用外设实例名（本篇 R06-007-cross-error-api-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PC13（LED/侵入检测，驱动弱）；普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；RP2040：GPIO6–GPIO9（SPI0 常用）；GPIO10–GPIO13（SPI1）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-007-cross-error-api-scheduling）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；RP2040：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-007-cross-error-api-scheduling）。
5. **API/命令与工具链对照**：STM32F1：vTaskPrioritySet()；osDelay() / osThreadGetCount()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；RP2040：vTaskDelayUntil()；xTaskGetTickCount()；命令 `picotool load -x build/blink.uf2`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-007-cross-error-api-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「优先级反转与继承」维度并列出 STM32F1 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F1 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R06-007-cross-error-api-scheduling 定位码；联调前复核 USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） 与 get_core_num()（SDK 查询当前核） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-007-cross-error-api-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-007-cross-error-api-scheduling）。
8. **模块接线、探针与保护对照**：STM32F1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-007-cross-error-api-scheduling）。
9. **错误码/现象与定位方法对照**：STM32F1：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；RP2040：alarm_pool 资源耗尽导致 add_alarm_in_ms 失败；栈水位不足在中断嵌套/打印时溢出；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 与 RP2040 的 `picotool reboot -u` 留证（本表 R06-007-cross-error-api-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M3/M4/M7 可用 DWT/SWO；RP2040：RP2040 的双核调度须并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-error-api-scheduling）。
11. **从 STM32F1 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-007-cross-error-api-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-cross-error-api-scheduling；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-007-cross-error-api-scheduling）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：vTaskPrioritySet() | RP2040：vTaskDelayUntil() | STM32F1 与 RP2040 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；RP2040 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级反转与继承）。 |
| 同步/队列 API | STM32F1：osDelay() / osThreadGetCount() | RP2040：xTaskGetTickCount() | STM32F1 与 RP2040 的差异：M3/M4/M7 可用 DWT/SWO；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级反转与继承）。 |
| 定时/时钟 API | STM32F1：HAL_GPIO_WritePin()（任务心跳引脚） | RP2040：uxTaskGetStackHighWaterMark() | STM32F1 与 RP2040 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；alarm_pool 的 4 个 alarm 资源有限，与 FreeRTOS 定时器/软件定时器需统一规划；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级反转与继承）。 |
| 中断/看门狗 API | STM32F1：中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | RP2040：panic: ...（assert/内存越界） | STM32F1 与 RP2040 的差异：STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；RP2040 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级反转与继承）。 |
| 错误处理/验证 | STM32F1：arm-none-eabi-gcc --version | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | STM32F1 与 RP2040 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级反转与继承）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（优先级反转与继承） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 STM32F1 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-007 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 优先级反转与继承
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-007
// 主题: 优先级反转与继承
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

阅读本表后可按 STM32F1 ↔ RP2040 的「优先级反转与继承」排查清单比对 GPIO4/GPIO5（I2C0 SDA/SCL） 与 get_core_num()（SDK 查询当前核），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-007-cross-error-api-scheduling）。 本页为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-cross-error-api-scheduling）。

## 易错点与边界条件

- alarm_pool 资源耗尽导致 add_alarm_in_ms 失败（本表 R06-007-cross-error-api-scheduling 观察项）。
- 栈水位不足在中断嵌套/打印时溢出（本表 R06-007-cross-error-api-scheduling 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表 R06-007-cross-error-api-scheduling 观察项）。
- 复现边界：R06-007 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-007-cross-error-api-scheduling）。
- 版本边界：R06-007-cross-error-api-scheduling 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-cross-error-api-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-error-api-scheduling 迁移前先核对「优先级反转与继承」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO4/GPIO5（I2C0 SDA/SCL） 与 get_core_num()（SDK 查询当前核）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO4/GPIO5（I2C0 SDA/SCL） 与 get_core_num()（SDK 查询当前核） 的差异（R06-007-cross-error-api-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-error-api-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 vTaskPrioritySet() 改写为 RP2040 的 vTaskDelayUntil()，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-error-api-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 与 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败，用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 `picotool load -x build/blink.uf2` 留证并定位（R06-007-cross-error-api-scheduling）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-error-api-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32F1 ↔ RP2040）：围绕「优先级反转与继承」在 GPIO4/GPIO5（I2C0 SDA/SCL） 上搭建最小复验，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）` 的读回值（R06-007-cross-error-api-scheduling）。
- 任务 B：以 get_core_num()（SDK 查询当前核） 作交叉排查，对照 `TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）` 与 `GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-error-api-scheduling）。
- 任务 C：构造「SMP 下未运用锁保护共享全局变量/外设导致竞态」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-error-api-scheduling）。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-007｜本篇 R06-007-cross-error-api-scheduling｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: 优先级反转与继承 | 域: 调度与实时性 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO10–GPIO13（SPI1）；普通 GPIO 心跳/切换测试点（两核各一个测试点） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW / GPIO6–GPIO9（SPI0 常用） 的复用、电平、调试口与时钟约束 | R06-007-P795 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 19 ms；超时示例 2952 ms | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） / FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；示例位域 0x5E，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-007-R497 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1701 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T839 |
| 保护/恢复与错误项 | 错误示例：双核负载不均或共享资源竞争导致周期性抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E593 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | STM32F1 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-007-C283 |

- 本页核对顺序：GPIO10–GPIO13（SPI1） → SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） → 双核负载不均或共享资源竞争导致周期性抖动 → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-error-api-scheduling）。
- 本页唯一编号：R06-007-cross-error-api-scheduling-9279；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO6–GPIO9（SPI0 常用）（本页 R06-007-cross-error-api-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | uxTaskGetStackHighWaterMark() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-007-cross-error-api-scheduling-S1-0649 |
| 快照 2（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | WATCHDOG->CTRL（调度卡死时的最后防线） | vTaskGetRunTimeStats() | panic: ...（assert/内存越界） | `ninja -C build` | R06-007-cross-error-api-scheduling-S2-4321 |
| 快照 3（调度与实时性） | GPIO10–GPIO13（SPI1） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | vTaskList() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-007-cross-error-api-scheduling-S3-5163 |
| 快照 4（调度与实时性） | GPIO14/GPIO15（UART1/I2C1） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | xTaskCreatePinnedToCore() | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-007-cross-error-api-scheduling-S4-1178 |
| 快照 5（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | taskYIELD() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-007-cross-error-api-scheduling-S5-0422 |
| 快照 6（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | get_core_num()（SDK 查询当前核） | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-007-cross-error-api-scheduling-S6-0923 |
| 快照 7（调度与实时性） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | time_us_64()（TIMER 微秒时间戳） | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-007-cross-error-api-scheduling-S7-4909 |
| 快照 8（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | WATCHDOG->CTRL（调度卡死时的最后防线） | multicore_fifo_push_blocking() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-007-cross-error-api-scheduling-S8-3875 |
| 快照 9（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | vTaskDelay() | panic: ...（assert/内存越界） | `ninja -C build` | R06-007-cross-error-api-scheduling-S9-5574 |
| 快照 10（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskDelayUntil() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-007-cross-error-api-scheduling-S10-8699 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=13ms JITTER=36us LOAD=53% SWITCH=4us DL=0x03` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V171 |
| V2 | `PERIOD=36ms JITTER=169us LOAD=38% SWITCH=18us DL=0xC8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V377 |
| V3 | `PERIOD=19ms JITTER=154us LOAD=52% SWITCH=14us DL=0xA3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V038 |
| V4 | `PERIOD=4ms JITTER=58us LOAD=48% SWITCH=13us DL=0x24` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V560 |
| V5 | `PERIOD=8ms JITTER=114us LOAD=17% SWITCH=2us DL=0xDE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V063 |
| V6 | `PERIOD=14ms JITTER=93us LOAD=66% SWITCH=27us DL=0xCA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V072 |
| V7 | `PERIOD=43ms JITTER=62us LOAD=31% SWITCH=15us DL=0x23` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V353 |
| V8 | `PERIOD=12ms JITTER=187us LOAD=19% SWITCH=7us DL=0x14` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V952 |
| V9 | `PERIOD=37ms JITTER=95us LOAD=41% SWITCH=6us DL=0xB1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V610 |
| V10 | `PERIOD=45ms JITTER=107us LOAD=40% SWITCH=12us DL=0x51` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V260 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-007-cross-error-api-scheduling）：适用 STM32F1 ↔ RP2040，主题「优先级反转与继承」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-error-api-008.md)
- [上一轮同类速查表 R05](./r05-cross-error-api-007.md)
