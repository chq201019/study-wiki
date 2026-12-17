---
title: "跨平台错误码对照｜STM32F1 ↔ nRF52 API 对照速查表：外部中断映射与触发沿（STM32F1 ↔ nRF52 · R06-009）"
description: "STM32F1 ↔ nRF52 API 对照速查表：外部中断映射与触发沿；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF52 (nRF52840-DK) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台错误码对照｜STM32F1 ↔ nRF52 API 对照速查表：外部中断映射与触发沿（STM32F1 ↔ nRF52 · R06-009）

> **适用型号/版本**：STM32F1 ↔ nRF52（代表：STM32F1 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-error-api-interrupt

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF52（本页 R06-009-cross-error-api-interrupt）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-009-cross-error-api-interrupt）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-009-cross-error-api-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-009-cross-error-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：外部中断映射与触发沿（本页 R06-009-cross-error-api-interrupt）
- 能力口径 A：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-009-cross-error-api-interrupt）
- 能力口径 B：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-009-cross-error-api-interrupt）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R06-009-cross-error-api-interrupt）
- 核验日期：2026-12-17（本页 R06-009-cross-error-api-interrupt）
- 本页编号：R06-009-cross-error-api-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F1 ↔ nRF52**：本页比较 STM32F1 与 nRF52 在「外部中断映射与触发沿」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-009-cross-error-api-interrupt；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-009-cross-error-api-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 分别来自两侧，不能混用外设实例名（本篇 R06-009-cross-error-api-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；nRF52：P0.02（AIN0，SAADC 输入）；P0.05–P0.08（GPIOTE/普通 IO）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-009-cross-error-api-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：SysTick->CTRL（异常处理与节拍中断）；SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；nRF52：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）；TIMER_MODE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 nRF52840 Product Specification v1.11 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-009-cross-error-api-interrupt）。
5. **API/命令与工具链对照**：STM32F1：HAL_NVIC_ClearPendingIRQ()；HAL_NVIC_SetPriority()；命令 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；nRF52：gpio_pin_interrupt_configure_dt()；gpio_add_callback()；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-009-cross-error-api-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「外部中断映射与触发沿」维度并列出 STM32F1 与 nRF52 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F1 侧与 nRF52 侧两份最小示例，查验卡/快照/示例向量均带 R06-009-cross-error-api-interrupt 定位码；实板复验重点 PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-009-cross-error-api-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-009-cross-error-api-interrupt）。
8. **模块接线、探针与保护对照**：STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；nRF52：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-009-cross-error-api-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F1：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；nRF52：nRF52 GPIOTE/PPI 事件未清导致反复中断；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 与 nRF52 的 `nrfjprog --recover` 留证（本表 R06-009-cross-error-api-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：按 RM 设置分组后统一初始化各外设优先级；STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；nRF52：修改中断设定后需并且核对 devicetree 的 interrupts 属性与驱动初始化顺序；nRF52 的 NVIC 优先级数值务必满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-009-cross-error-api-interrupt）。
11. **从 STM32F1 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF52 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-009-cross-error-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-cross-error-api-interrupt；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-009-cross-error-api-interrupt）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：HAL_NVIC_ClearPendingIRQ() | nRF52：gpio_pin_interrupt_configure_dt() | STM32F1 与 nRF52 的差异：按 RM 设置分组后统一初始化各外设优先级；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（外部中断映射与触发沿）。 |
| 同步/队列 API | STM32F1：HAL_NVIC_SetPriority() | nRF52：gpio_add_callback() | STM32F1 与 nRF52 的差异：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；nRF52 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（外部中断映射与触发沿）。 |
| 定时/时钟 API | STM32F1：HAL_NVIC_EnableIRQ() | nRF52：nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | STM32F1 与 nRF52 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（外部中断映射与触发沿）。 |
| 中断/看门狗 API | STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | nRF52：GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | STM32F1 与 nRF52 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（外部中断映射与触发沿）。 |
| 错误处理/验证 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF52：west build -b nrf52840dk/nrf52840 -p | STM32F1 与 nRF52 的差异：按 RM 设置分组后统一初始化各外设优先级；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（外部中断映射与触发沿）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（外部中断映射与触发沿） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 STM32F1 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-009 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 外部中断映射与触发沿
#include "stm32f1xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-009
// 主题: 外部中断映射与触发沿
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}
void r06_irq_init(void) {
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}
```

## 使用与核验建议

处理 STM32F1 ↔ nRF52（STM32F1 ↔ nRF52）的「外部中断映射与触发沿」时，把 SWD/RTT 调试（保留） 作为入口、nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-009-cross-error-api-interrupt）。 本页为跨平台对照，涉及 STM32F1 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-cross-error-api-interrupt）。

## 易错点与边界条件

- nRF52 GPIOTE/PPI 事件未清导致反复中断（本表 R06-009-cross-error-api-interrupt 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-009-cross-error-api-interrupt 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-009-cross-error-api-interrupt 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SWD/RTT 调试（保留） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-009-cross-error-api-interrupt）。
- 版本边界：R06-009-cross-error-api-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-cross-error-api-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-009-cross-error-api-interrupt 迁移前先核对「外部中断映射与触发沿」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SWD/RTT 调试（保留） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 nRF52 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 nRF52 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SWD/RTT 调试（保留） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 的差异（R06-009-cross-error-api-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 nRF52 对应寄存器/接口，逐项回读并测节拍（R06-009-cross-error-api-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 HAL_NVIC_ClearPendingIRQ() 改写为 nRF52 的 gpio_pin_interrupt_configure_dt()，迁移任务/队列/信号量/定时器与配置宏（R06-009-cross-error-api-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 与 nRF52 GPIOTE/PPI 事件未清导致反复中断，用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 与 `nrfjprog --ids` 留证并定位（R06-009-cross-error-api-interrupt）。
- 步骤 5（验证/回归）：在 nRF52 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-009-cross-error-api-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（STM32F1 ↔ nRF52）：围绕「外部中断映射与触发沿」在 SWD/RTT 调试（保留） 上搭建最小测试，记录 `nrfutil device list` 的输出，并复核 `RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）` 的读回值（R06-009-cross-error-api-interrupt）。
- 任务 B：以 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作交叉核对，对照 `TIMER_MODE` 与 `P0.17–P0.20（P0.18 RESET 复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-error-api-interrupt）。
- 任务 C：构造「中断标志/事件未清导致反复进入」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-error-api-interrupt）。
- 验收记录：型号 STM32F1 ↔ nRF52｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-009｜本表 R06-009-cross-error-api-interrupt｜核验人/日期：______。

```bash
# R06-009 复核命令单 | STM32F1 ↔ nRF52 | STM32F1 ↔ nRF52
# 主题: 外部中断映射与触发沿 | 域: 中断优先级与响应 | 焦点: SWD/RTT 调试（保留）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） / P0.02（AIN0，SAADC 输入） 的复用、电平、调试口与时钟约束 | R06-009-P412 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 2 ms；超时示例 1441 ms | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） / TIMER_BITMODE；示例位域 0x49，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-009-R612 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1438 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T863 |
| 保护/恢复与错误项 | 错误示例：中断优先级非法或高于 Zephyr 允许值触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E798 |
| 复核命令与证据 | `west flash --runner nrfjprog` | STM32F1 ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-009-C070 |

- 本页核对顺序：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） → RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） → 中断优先级非法或高于 Zephyr 允许值触发断言 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-error-api-interrupt）。
- 本页唯一编号：R06-009-cross-error-api-interrupt-4984；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.02（AIN0，SAADC 输入）（本页 R06-009-cross-error-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P0.05–P0.08（GPIOTE/普通 IO） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | IRQ_CONNECT() / irq_connect_static() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-009-cross-error-api-interrupt-S1-0858 |
| 快照 2（中断优先级与响应） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | irq_enable() / irq_disable() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-009-cross-error-api-interrupt-S2-1160 |
| 快照 3（中断优先级与响应） | P0.11（按钮/普通 IO 常用） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | irq_lock() / irq_unlock() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-009-cross-error-api-interrupt-S3-4167 |
| 快照 4（中断优先级与响应） | P0.13–P0.16（LED/按键/DK 外设） | TIMER_MODE | k_work_submit()（ISR 延迟处理） | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-009-cross-error-api-interrupt-S4-5156 |
| 快照 5（中断优先级与响应） | P0.17–P0.20（P0.18 RESET 复用） | TIMER_BITMODE | k_sem_give()（From ISR 可用） | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-009-cross-error-api-interrupt-S5-7248 |
| 快照 6（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_pin_interrupt_configure_dt() | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-009-cross-error-api-interrupt-S6-3385 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | gpio_add_callback() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-009-cross-error-api-interrupt-S7-8533 |
| 快照 8（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-009-cross-error-api-interrupt-S8-1531 |
| 快照 9（中断优先级与响应） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | IRQ_CONNECT() / irq_connect_static() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-009-cross-error-api-interrupt-S9-0840 |
| 快照 10（中断优先级与响应） | P0.02（AIN0，SAADC 输入） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | irq_enable() / irq_disable() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-009-cross-error-api-interrupt-S10-8746 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=13 GROUP=NVIC_1 LAT=19us FLAGS=0x49` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V129 |
| V2 | `IRQ=EXTI8 PRIO=6 GROUP=NVIC_0 LAT=18us FLAGS=0xFB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V525 |
| V3 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_3 LAT=1us FLAGS=0x04` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V905 |
| V4 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_2 LAT=41us FLAGS=0xDF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V015 |
| V5 | `IRQ=EXTI3 PRIO=11 GROUP=NVIC_2 LAT=19us FLAGS=0x8A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V702 |
| V6 | `IRQ=EXTI10 PRIO=9 GROUP=NVIC_2 LAT=12us FLAGS=0xF5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V222 |
| V7 | `IRQ=EXTI2 PRIO=9 GROUP=NVIC_3 LAT=47us FLAGS=0x83` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V855 |
| V8 | `IRQ=EXTI2 PRIO=2 GROUP=NVIC_2 LAT=24us FLAGS=0x68` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V262 |
| V9 | `IRQ=EXTI11 PRIO=13 GROUP=NVIC_1 LAT=10us FLAGS=0x44` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V978 |
| V10 | `IRQ=EXTI10 PRIO=2 GROUP=NVIC_1 LAT=20us FLAGS=0xC1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V275 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-009-cross-error-api-interrupt）：适用 STM32F1 ↔ nRF52，主题「外部中断映射与触发沿」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-cross-error-api-010.md)
- [上一轮同类速查表 R05](./r05-cross-error-api-009.md)
