---
title: "跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：优先级与亲和性实验方法（STM32F4 ↔ RP2040 · R06-006）"
description: "STM32F4 ↔ RP2040 错误码速查表：优先级与亲和性实验方法；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：优先级与亲和性实验方法（STM32F4 ↔ RP2040 · R06-006）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-toolchain-error-scheduling

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R06-006-cross-toolchain-error-scheduling）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-006-cross-toolchain-error-scheduling）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-006-cross-toolchain-error-scheduling）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-006-cross-toolchain-error-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级与亲和性实验方法（本页 R06-006-cross-toolchain-error-scheduling）
- 能力口径 A：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-006-cross-toolchain-error-scheduling）
- 能力口径 B：RP2040 的 调度与实时性 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-006-cross-toolchain-error-scheduling）
- 表型/平台组：错误码（cross-platform / cross-toolchain）（本页 R06-006-cross-toolchain-error-scheduling）
- 核验日期：2026-12-17（本页 R06-006-cross-toolchain-error-scheduling）
- 本页编号：R06-006-cross-toolchain-error-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：STM32F4 ↔ RP2040**：本页比较 STM32F4 与 RP2040 在「优先级与亲和性实验方法」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-006-cross-toolchain-error-scheduling；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-006-cross-toolchain-error-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-toolchain-error-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList）；RP2040：GPIO14/GPIO15（UART1/I2C1）；普通 GPIO 心跳/切换测试点（两核各一个测试点）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-toolchain-error-scheduling）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；RP2040：TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）；SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-006-cross-toolchain-error-scheduling）。
5. **API/命令与工具链对照**：STM32F4：HAL_GPIO_WritePin()（任务心跳引脚）；DWT->CYCCNT（周期计数，按内核支持）；命令 `cmake --build build --target firmware`；RP2040：time_us_64()（TIMER 微秒时间戳）；multicore_fifo_push_blocking()；命令 `picotool info -a build/blink.uf2`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-006-cross-toolchain-error-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「优先级与亲和性实验方法」维度并且列出 STM32F4 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 RP2040 侧两份最小示例，比对卡/快照/示例向量均带 R06-006-cross-toolchain-error-scheduling 定位码；记录与复现时保留 SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-toolchain-error-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-006-cross-toolchain-error-scheduling）。
8. **模块接线、探针与保护对照**：STM32F4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；RP2040：逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-toolchain-error-scheduling）。
9. **错误码/现象与定位方法对照**：STM32F4：栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）；HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；RP2040：SMP 下未采用锁保护共享全局变量/外设导致竞态；alarm_pool 资源耗尽导致 add_alarm_in_ms 失败；栈水位不足在中断嵌套/打印时溢出；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 RP2040 的 `picotool load -x build/blink.uf2` 留证（本表 R06-006-cross-toolchain-error-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：M3/M4/M7 可用 DWT/SWO；实时控制任务使用固定周期 vTaskDelayUntil、防止动态分配与阻塞等待，长耗时工作拆分或下调优先级；RP2040：RP2040 的双核调度须并关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-006-cross-toolchain-error-scheduling）。
11. **从 STM32F4 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-006-cross-toolchain-error-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-cross-toolchain-error-scheduling；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-006-cross-toolchain-error-scheduling）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | RP2040：SMP 下未使用锁保护共享全局变量/外设导致竞态 | STM32F4 与 RP2040 的差异：M3/M4/M7 可用 DWT/SWO；RP2040 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级与亲和性实验方法）。 |
| 时钟/时基错误 | STM32F4：浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | RP2040：alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | STM32F4 与 RP2040 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级与亲和性实验方法）。 |
| 栈/异常崩溃 | STM32F4：HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | RP2040：栈水位不足在中断嵌套/打印时溢出 | STM32F4 与 RP2040 的差异：STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；alarm_pool 的 4 个 alarm 资源有限，与 FreeRTOS 定时器/软件定时器需统一规划；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级与亲和性实验方法）。 |
| 看门狗复位 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽） | STM32F4 与 RP2040 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；RP2040 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级与亲和性实验方法）。 |
| 任务/调度错误 | STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | RP2040：panic: ...（assert/内存越界） | STM32F4 与 RP2040 的差异：M3/M4/M7 可用 DWT/SWO；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（优先级与亲和性实验方法）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（优先级与亲和性实验方法） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；F4 的 Stop 进入前需配置 PWR_CR 并清 PWR_CSR.WU | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 STM32F4 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-006 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 优先级与亲和性实验方法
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
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-006
// 主题: 优先级与亲和性实验方法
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

处理 STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）的「优先级与亲和性实验方法」时，把 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING 作为入口、hardware_alarm_claim: no free alarms（alarm_pool 用尽） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-006-cross-toolchain-error-scheduling）。 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-toolchain-error-scheduling）。

## 易错点与边界条件

- SMP 下未运用锁保护共享全局变量/外设导致竞态（本篇 R06-006-cross-toolchain-error-scheduling 观察项）。
- alarm_pool 资源耗尽导致 add_alarm_in_ms 失败（本篇 R06-006-cross-toolchain-error-scheduling 观察项）。
- 栈水位不足在中断嵌套/打印时溢出（本表 R06-006-cross-toolchain-error-scheduling 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-006-cross-toolchain-error-scheduling）。
- 版本边界：R06-006-cross-toolchain-error-scheduling 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-toolchain-error-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-toolchain-error-scheduling 迁移前先核对「优先级与亲和性实验方法」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 的差异（R06-006-cross-toolchain-error-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-toolchain-error-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_GPIO_WritePin()（任务心跳引脚） 改写为 RP2040 的 time_us_64()（TIMER 微秒时间戳），迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-toolchain-error-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） 与 SMP 下未使用锁保护共享全局变量/外设导致竞态，用 `cmake --build build --target firmware` 与 `picotool info -a build/blink.uf2` 留证并定位（R06-006-cross-toolchain-error-scheduling）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-toolchain-error-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（STM32F4 ↔ RP2040）：围绕「优先级与亲和性实验方法」在 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING 上搭建最小测试，记录 `picotool reboot -u` 的输出，并比对 `SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3）` 的读回值（R06-006-cross-toolchain-error-scheduling）。
- 任务 B：以 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 作交叉查验，对照 `WATCHDOG->CTRL（调度卡死时的最后防线）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-toolchain-error-scheduling）。
- 任务 C：构造「任务绑核后目标核被高优先级任务占满」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-toolchain-error-scheduling）。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-006｜本表 R06-006-cross-toolchain-error-scheduling｜核验人/日期：______。

```bash
# R06-006 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: 优先级与亲和性实验方法 | 域: 调度与实时性 | 焦点: FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 心跳/切换测试点（两核各一个测试点）；GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） / GPIO14/GPIO15（UART1/I2C1） 的复用、电平、调试口与时钟约束 | R06-006-P098 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 15 ms；超时示例 1369 ms | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；示例位域 0x5A，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-006-R048 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 942 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T857 |
| 保护/恢复与错误项 | 错误示例：panic: ...（assert/内存越界）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E544 |
| 复核命令与证据 | `ninja -C build` | STM32F4 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-006-C432 |

- 本页核对顺序：普通 GPIO 心跳/切换测试点（两核各一个测试点） → FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING → panic: ...（assert/内存越界） → `ninja -C build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-toolchain-error-scheduling）。
- 本页唯一编号：R06-006-cross-toolchain-error-scheduling-2945；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO14/GPIO15（UART1/I2C1）（本页 R06-006-cross-toolchain-error-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO10–GPIO13（SPI1） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | vTaskDelay() | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-006-cross-toolchain-error-scheduling-S1-1054 |
| 快照 2（调度与实时性） | GPIO14/GPIO15（UART1/I2C1） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskDelayUntil() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-cross-toolchain-error-scheduling-S2-5150 |
| 快照 3（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | xTaskGetTickCount() | panic: ...（assert/内存越界） | `ninja -C build` | R06-006-cross-toolchain-error-scheduling-S3-6932 |
| 快照 4（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | uxTaskGetStackHighWaterMark() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-006-cross-toolchain-error-scheduling-S4-5125 |
| 快照 5（调度与实时性） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | vTaskGetRunTimeStats() | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-006-cross-toolchain-error-scheduling-S5-8978 |
| 快照 6（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | WATCHDOG->CTRL（调度卡死时的最后防线） | vTaskList() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-006-cross-toolchain-error-scheduling-S6-2922 |
| 快照 7（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | xTaskCreatePinnedToCore() | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-006-cross-toolchain-error-scheduling-S7-6132 |
| 快照 8（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | taskYIELD() | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-006-cross-toolchain-error-scheduling-S8-8651 |
| 快照 9（调度与实时性） | GPIO10–GPIO13（SPI1） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | get_core_num()（SDK 查询当前核） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-cross-toolchain-error-scheduling-S9-6526 |
| 快照 10（调度与实时性） | GPIO14/GPIO15（UART1/I2C1） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | time_us_64()（TIMER 微秒时间戳） | panic: ...（assert/内存越界） | `ninja -C build` | R06-006-cross-toolchain-error-scheduling-S10-0152 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=45ms JITTER=114us LOAD=35% SWITCH=28us DL=0x86` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V908 |
| V2 | `PERIOD=14ms JITTER=131us LOAD=62% SWITCH=7us DL=0xD4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V757 |
| V3 | `PERIOD=31ms JITTER=138us LOAD=71% SWITCH=30us DL=0x5A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V761 |
| V4 | `PERIOD=38ms JITTER=157us LOAD=34% SWITCH=7us DL=0x4B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V933 |
| V5 | `PERIOD=7ms JITTER=110us LOAD=11% SWITCH=18us DL=0xA0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V729 |
| V6 | `PERIOD=10ms JITTER=47us LOAD=22% SWITCH=24us DL=0x23` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V148 |
| V7 | `PERIOD=47ms JITTER=28us LOAD=28% SWITCH=16us DL=0x25` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V835 |
| V8 | `PERIOD=28ms JITTER=114us LOAD=20% SWITCH=21us DL=0x42` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V077 |
| V9 | `PERIOD=14ms JITTER=46us LOAD=85% SWITCH=2us DL=0x4A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V634 |
| V10 | `PERIOD=46ms JITTER=11us LOAD=6% SWITCH=30us DL=0x23` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V534 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-006-cross-toolchain-error-scheduling）：适用 STM32F4 ↔ RP2040，主题「优先级与亲和性实验方法」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-toolchain-error-007.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-error-006.md)
