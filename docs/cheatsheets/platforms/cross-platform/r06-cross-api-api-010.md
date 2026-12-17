---
title: "跨平台 API 对照｜STM32F1 ↔ nRF54L15 API 对照速查表：调度延迟与抖动测量方法（STM32F1 ↔ nRF54L15 · R06-010）"
description: "STM32F1 ↔ nRF54L15 API 对照速查表：调度延迟与抖动测量方法；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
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
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF54L15 (nRF54L15 DK) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# 跨平台 API 对照｜STM32F1 ↔ nRF54L15 API 对照速查表：调度延迟与抖动测量方法（STM32F1 ↔ nRF54L15 · R06-010）

> **适用型号/版本**：STM32F1 ↔ nRF54L15（代表：STM32F1 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-cross-api-api-scheduling

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54L15（本页 R06-010-cross-api-api-scheduling）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-010-cross-api-api-scheduling）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 1.5 MB NVM + 256 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-010-cross-api-api-scheduling）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-010-cross-api-api-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：调度延迟与抖动测量方法（本页 R06-010-cross-api-api-scheduling）
- 能力口径 A：STM32F1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-010-cross-api-api-scheduling）
- 能力口径 B：nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-010-cross-api-api-scheduling）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R06-010-cross-api-api-scheduling）
- 核验日期：2026-12-17（本页 R06-010-cross-api-api-scheduling）
- 本页编号：R06-010-cross-api-api-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F1 ↔ nRF54L15**：本页比较 STM32F1 与 nRF54L15 在「调度延迟与抖动测量方法」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-010-cross-api-api-scheduling；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-010-cross-api-api-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 比对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 比对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 k_thread_priority_set() 分别来自两侧，不能混用外设实例名（本篇 R06-010-cross-api-api-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；nRF54L15：GPIO 复位后默认输入高阻（按 PS）；GPIOTE 输入/输出通道引脚；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-010-cross-api-api-scheduling）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；nRF54L15：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件查验复位值与保留位（本表 R06-010-cross-api-api-scheduling）。
5. **API/命令与工具链对照**：STM32F1：vTaskGetRunTimeStats()；vTaskList()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；nRF54L15：k_thread_priority_set()；k_thread_abort()；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-010-cross-api-api-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「调度延迟与抖动测量方法」维度并且列出 STM32F1 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F1 侧与 nRF54L15 侧两份最小示例，比对卡/快照/示例向量均带 R06-010-cross-api-api-scheduling 定位码；设置前核对 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 k_thread_priority_set() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-010-cross-api-api-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RR…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-010-cross-api-api-scheduling）。
8. **模块接线、探针与保护对照**：STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；nRF54L15：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-010-cross-api-api-scheduling）。
9. **错误码/现象与定位方法对照**：STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；nRF54L15：线程优先级设置非法触发断言；抢占线程栈不足导致内核栈查验失败；k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `cmake --build build --target firmware` 与 nRF54L15 的 `nrfjprog --recover` 留证（本篇 R06-010-cross-api-api-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：M3/M4/M7 可用 DWT/SWO；实时控制任务使用固定周期 vTaskDelayUntil、防止动态分配与阻塞等待，长耗时工作拆分或下调优先级；nRF54L15：nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程防止动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-010-cross-api-api-scheduling）。
11. **从 STM32F1 迁到 nRF54L15 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-010-cross-api-api-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-010-cross-api-api-scheduling；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-010-cross-api-api-scheduling）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：vTaskGetRunTimeStats() | nRF54L15：k_thread_priority_set() | STM32F1 与 nRF54L15 的差异：M3/M4/M7 可用 DWT/SWO；nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 同步/队列 API | STM32F1：vTaskList() | nRF54L15：k_thread_abort() | STM32F1 与 nRF54L15 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 定时/时钟 API | STM32F1：eTaskGetState() | nRF54L15：k_thread_stack_space_get() | STM32F1 与 nRF54L15 的差异：STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；nRF54 的 GRTC 超时与低功耗状态需按 PS 配置；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 中断/看门狗 API | STM32F1：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | nRF54L15：低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | STM32F1 与 nRF54L15 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 错误处理/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | nRF54L15：west build -t menuconfig | STM32F1 与 nRF54L15 的差异：M3/M4/M7 可用 DWT/SWO；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（调度延迟与抖动测量方法） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗 | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 STM32F1 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-010 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 调度延迟与抖动测量方法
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-010
// 主题: 调度延迟与抖动测量方法
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }
}
void r06_sched_init(void) {
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}
```

## 使用与核验建议

处理 STM32F1 ↔ nRF54L15（STM32F1 ↔ nRF54L15）的「调度延迟与抖动测量方法」时，把 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 作为入口、k_thread_priority_set() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-010-cross-api-api-scheduling）。 本页为跨平台对照，涉及 STM32F1 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-cross-api-api-scheduling）。

## 易错点与边界条件

- 线程优先级设置非法触发断言（本篇 R06-010-cross-api-api-scheduling 观察项）。
- 抢占线程栈不足导致内核栈排查失败（本篇 R06-010-cross-api-api-scheduling 观察项）。
- k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差（本表 R06-010-cross-api-api-scheduling 观察项）。
- 电气与实时边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「调度延迟与抖动测量方法」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-010-cross-api-api-scheduling）。
- 版本边界：R06-010-cross-api-api-scheduling 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-cross-api-api-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-010-cross-api-api-scheduling 迁移前先核对「调度延迟与抖动测量方法」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 与 k_thread_priority_set()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 与 k_thread_priority_set() 的差异（R06-010-cross-api-api-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-010-cross-api-api-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 vTaskGetRunTimeStats() 改写为 nRF54L15 的 k_thread_priority_set()，迁移任务/队列/信号量/定时器与配置宏（R06-010-cross-api-api-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 HardFault_Handler（未对齐访问/非法内存访问/栈溢出） 与 线程优先级设置非法触发断言，用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `nrfjprog --ids` 留证并定位（R06-010-cross-api-api-scheduling）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-010-cross-api-api-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（STM32F1 ↔ nRF54L15）：围绕「调度延迟与抖动测量方法」在 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 上搭建最小复验，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并复核 `GRTC 超时与 tick 源` 的读回值（R06-010-cross-api-api-scheduling）。
- 任务 B：以 k_thread_priority_set() 作交叉排查，对照 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 与 `SWD 调试（J-Link）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-cross-api-api-scheduling）。
- 任务 C：构造「协作线程忙等阻塞所有低优先级线程」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-010-cross-api-api-scheduling）。
- 验收记录：型号 STM32F1 ↔ nRF54L15｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-010｜本篇 R06-010-cross-api-api-scheduling｜核验人/日期：______。

```bash
# R06-010 复核命令单 | STM32F1 ↔ nRF54L15 | STM32F1 ↔ nRF54L15
# 主题: 调度延迟与抖动测量方法 | 域: 调度与实时性 | 焦点: SWDIO/SWCLK 调试与 RESET 引脚（按 DK）
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 线程心跳/切换测试点（DK 排针）；SWD 调试（J-Link） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / GPIO 复位后默认输入高阻（按 PS） 的复用、电平、调试口与时钟约束 | R06-010-P703 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 16 ms；超时示例 2117 ms | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） / POWER/CLOCK（System ON Idle/System OFF 与唤醒）；示例位域 0x6C，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-010-R879 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1770 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T199 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E537 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | STM32F1 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-010-C760 |

- 本页核对顺序：普通 GPIO 线程心跳/切换测试点（DK 排针） → k_thread 优先级与状态（k_thread_priority_set/k_thread_state） → NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-cross-api-api-scheduling）。
- 本页唯一编号：R06-010-cross-api-api-scheduling-6488；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 复位后默认输入高阻（按 PS）（本页 R06-010-cross-api-api-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_sleep() / k_msleep() / k_usleep() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-010-cross-api-api-scheduling-S1-8275 |
| 快照 2（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_priority_set() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -t menuconfig` | R06-010-cross-api-api-scheduling-S2-6308 |
| 快照 3（调度与实时性） | SWD 调试（J-Link） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_abort() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west flash --runner nrfjprog` | R06-010-cross-api-api-scheduling-S3-5789 |
| 快照 4（调度与实时性） | P0/P1/P2 端口（nRF54L15 按封装可用） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_stack_space_get() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `nrfjprog --ids` | R06-010-cross-api-api-scheduling-S4-9747 |
| 快照 5（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | GRTC 超时与 tick 源 | k_thread_runtime_stats_get() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --recover` | R06-010-cross-api-api-scheduling-S5-9670 |
| 快照 6（调度与实时性） | GPIOTE 输入/输出通道引脚 | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_timer_start() / k_timer_status_sync() | 线程优先级设置非法触发断言 | `west --version` | R06-010-cross-api-api-scheduling-S6-9564 |
| 快照 7（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_work_submit() | 抢占线程栈不足导致内核栈检查失败 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-010-cross-api-api-scheduling-S7-1297 |
| 快照 8（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_sched_lock() / k_sched_unlock() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -t menuconfig` | R06-010-cross-api-api-scheduling-S8-4443 |
| 快照 9（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west flash --runner nrfjprog` | R06-010-cross-api-api-scheduling-S9-4932 |
| 快照 10（调度与实时性） | SWD 调试（J-Link） | GRTC 超时与 tick 源 | k_sleep() / k_msleep() / k_usleep() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --ids` | R06-010-cross-api-api-scheduling-S10-8376 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=33ms JITTER=76us LOAD=77% SWITCH=28us DL=0xC4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V122 |
| V2 | `PERIOD=26ms JITTER=143us LOAD=62% SWITCH=6us DL=0xDE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V126 |
| V3 | `PERIOD=43ms JITTER=88us LOAD=10% SWITCH=22us DL=0x06` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V713 |
| V4 | `PERIOD=38ms JITTER=186us LOAD=26% SWITCH=22us DL=0x7F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V106 |
| V5 | `PERIOD=36ms JITTER=2us LOAD=56% SWITCH=22us DL=0xA8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V092 |
| V6 | `PERIOD=2ms JITTER=132us LOAD=56% SWITCH=26us DL=0xE0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V860 |
| V7 | `PERIOD=32ms JITTER=82us LOAD=30% SWITCH=12us DL=0xA8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V851 |
| V8 | `PERIOD=32ms JITTER=136us LOAD=46% SWITCH=27us DL=0x61` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V875 |
| V9 | `PERIOD=36ms JITTER=62us LOAD=91% SWITCH=28us DL=0xFA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V997 |
| V10 | `PERIOD=12ms JITTER=167us LOAD=32% SWITCH=27us DL=0xFE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V721 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-010-cross-api-api-scheduling）：适用 STM32F1 ↔ nRF54L15，主题「调度延迟与抖动测量方法」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-cross-api-api-011.md)
- [上一轮同类速查表 R05](./r05-cross-api-api-010.md)
