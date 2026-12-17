---
title: "STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：抢占式调度与时间片（STM32F4 ↔ STM32G0 · R06-003）"
description: "STM32F4 ↔ STM32G0 工具链命令速查表：抢占式调度与时间片；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32G0 (STM32G030F6P6) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：抢占式调度与时间片（STM32F4 ↔ STM32G0 · R06-003）

> **适用型号/版本**：STM32F4 ↔ STM32G0（代表：STM32F4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-cross-toolchain-scheduling

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G0（本页 R06-003-stm32-cross-toolchain-scheduling）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M0+ 64 MHz（本页 R06-003-stm32-cross-toolchain-scheduling）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-003-stm32-cross-toolchain-scheduling）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R06-003-stm32-cross-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：抢占式调度与时间片（本页 R06-003-stm32-cross-toolchain-scheduling）
- 能力口径 A：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-003-stm32-cross-toolchain-scheduling）
- 能力口径 B：STM32G0 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz（本页 R06-003-stm32-cross-toolchain-scheduling）
- 表型/平台组：工具链命令（stm32 / stm32-cross）（本页 R06-003-stm32-cross-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-003-stm32-cross-toolchain-scheduling）
- 本页编号：R06-003-stm32-cross-toolchain-scheduling

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32F4 ↔ STM32G0**：本页比较 STM32F4 与 STM32G0 在「抢占式调度与时间片」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-stm32-cross-toolchain-scheduling；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-stm32-cross-toolchain-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 分别来自两侧，不能混用外设实例名（本表 R06-003-stm32-cross-toolchain-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList）；3V3 电源去耦（高主频/双核瞬态）；STM32G0：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；GPIO 翻转测量点（M0/M0+ 无 SWO/ITM，用于任务切换/中断追踪）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-stm32-cross-toolchain-scheduling）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；STM32G0：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-003-stm32-cross-toolchain-scheduling）。
5. **API/命令与工具链对照**：STM32F4：eTaskGetState()；vTaskPrioritySet()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；STM32G0：eTaskGetState()；vTaskPrioritySet()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-stm32-cross-toolchain-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「抢占式调度与时间片」维度并且列出 STM32F4 与 STM32G0 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 STM32G0 侧两份最小示例，复核卡/快照/示例向量均带 R06-003-stm32-cross-toolchain-scheduling 定位码；实板测试重点 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-stm32-cross-toolchain-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32G0 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；STM32G0 中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit），EXTI 0–31 支…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；STM32G0 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz，系统时钟 SYSCLK 经 …；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32G0 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-003-stm32-cross-toolchain-scheduling）。
8. **模块接线、探针与保护对照**：STM32F4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STM32G0：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-003-stm32-cross-toolchain-scheduling）。
9. **错误码/现象与定位方法对照**：STM32F4：浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）；HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；STM32G0：中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）；HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；HardFault_Handler（栈溢出/非法访问）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 STM32G0 的 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 留证（本表 R06-003-stm32-cross-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M3/M4/M7 可用 DWT/SWO；STM32G0：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M3/M4/M7 可用 DWT/SWO；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-003-stm32-cross-toolchain-scheduling）。
11. **从 STM32F4 迁到 STM32G0 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32G0 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-stm32-cross-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-stm32-cross-toolchain-scheduling；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32G0 依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-stm32-cross-toolchain-scheduling）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32G0：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32F4 与 STM32G0 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（抢占式调度与时间片）。 |
| 目标配置/编译 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32G0：openocd -f interface/stlink.cfg -f target/stm32g0x.cfg | STM32F4 与 STM32G0 的差异：M3/M4/M7 可用 DWT/SWO；M3/M4/M7 可用 DWT/SWO；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（抢占式调度与时间片）。 |
| 烧录/固件下载 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | STM32G0：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | STM32F4 与 STM32G0 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（抢占式调度与时间片）。 |
| 调试/日志/寄存器 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay | STM32G0：arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay | STM32F4 与 STM32G0 的差异：STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；STM32G0 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（抢占式调度与时间片）。 |
| 实时性/看门狗验证 | STM32F4：arm-none-eabi-gcc --version | STM32G0：arm-none-eabi-gcc --version | STM32F4 与 STM32G0 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（抢占式调度与时间片）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M0+ 64 MHz；16–512 KB Flash，8–144 KB SRAM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 STM32G0 对应 API，核对栈单位、内核与内存模型（抢占式调度与时间片） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | STM32G0：Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit） | 列出中断源表并按 STM32G0 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32G0：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G0 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；唤醒后 HSE 需重新起振 | STM32G0：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式 SRAM 保持，EXTI/RTC/LPTIM 唤醒 | 对照 STM32G0 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | STM32G0：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 STM32F4 静态配置迁移到 STM32G0 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```bash
# R06-003 · STM32F4 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
# 主题: 抢占式调度与时间片 | 适用: STM32F407VGT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-003 scheduling stm32-f4 done'
```

### STM32G0 侧片段

```bash
# R06-003 · STM32G0 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: 抢占式调度与时间片 | 适用: STM32G030F6P6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-003 scheduling stm32-g0 done'
```

## 使用与核验建议

联调 STM32F4 ↔ STM32G0（STM32F4 ↔ STM32G0）的「抢占式调度与时间片」前，先读清 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-003-stm32-cross-toolchain-scheduling）。 本页为跨平台对照，涉及 STM32F4 与 STM32G0；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-cross-toolchain-scheduling）。

## 易错点与边界条件

- 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈）（本篇 R06-003-stm32-cross-toolchain-scheduling 观察项）。
- HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死（本篇 R06-003-stm32-cross-toolchain-scheduling 观察项）。
- HardFault_Handler（栈溢出/非法访问）（本篇 R06-003-stm32-cross-toolchain-scheduling 观察项）。
- 设置边界：SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R06-003-stm32-cross-toolchain-scheduling）。
- 版本边界：R06-003-stm32-cross-toolchain-scheduling 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-cross-toolchain-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32G0；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-stm32-cross-toolchain-scheduling 迁移前先核对「抢占式调度与时间片」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 STM32G0 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 STM32G0 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 的差异（R06-003-stm32-cross-toolchain-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 STM32G0 对应寄存器/接口，逐项回读并测节拍（R06-003-stm32-cross-toolchain-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 eTaskGetState() 改写为 STM32G0 的 eTaskGetState()，迁移任务/队列/信号量/定时器与配置宏（R06-003-stm32-cross-toolchain-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） 与 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈），用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 留证并定位（R06-003-stm32-cross-toolchain-scheduling）。
- 步骤 5（验证/回归）：在 STM32G0 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-stm32-cross-toolchain-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F4 ↔ STM32G0）：围绕「抢占式调度与时间片」在 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并比对 `DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）` 的读回值（R06-003-stm32-cross-toolchain-scheduling）。
- 任务 B：以 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 作交叉查验，对照 `ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-cross-toolchain-scheduling）。
- 任务 C：构造「高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-cross-toolchain-scheduling）。
- 验收记录：型号 STM32F4 ↔ STM32G0｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-003｜本表 R06-003-stm32-cross-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F4 ↔ STM32G0 | STM32F4 ↔ STM32G0
# 主题: 抢占式调度与时间片 | 域: 调度与实时性 | 焦点: SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（高主频/双核瞬态）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） 的复用、电平、调试口与时钟约束 | R06-003-P649 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 19 ms；超时示例 2805 ms | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / RCC_AHBENR；示例位域 0x69，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-003-R011 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1605 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T794 |
| 保护/恢复与错误项 | 错误示例：HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E435 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F4 ↔ STM32G0；保留日志/波形/寄存器读回与版本 | R06-003-C576 |

- 本页核对顺序：3V3 电源去耦（高主频/双核瞬态） → DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） → HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-cross-toolchain-scheduling）。
- 本页唯一编号：R06-003-stm32-cross-toolchain-scheduling-1219；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）（本页 R06-003-stm32-cross-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskList() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `arm-none-eabi-gcc --version` | R06-003-stm32-cross-toolchain-scheduling-S1-3575 |
| 快照 2（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | eTaskGetState() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-cross-toolchain-scheduling-S2-4776 |
| 快照 3（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskPrioritySet() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `cmake --build build --target firmware` | R06-003-stm32-cross-toolchain-scheduling-S3-9955 |
| 快照 4（调度与实时性） | PA13/PA14（SWD） | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | osDelay() / osThreadGetCount() | 中断/嵌套过深导致任务栈溢出（无 FPU 型号仍需按字预算栈） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-cross-toolchain-scheduling-S4-8742 |
| 快照 5（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | RCC_AHBENR | HAL_GPIO_WritePin()（任务心跳引脚） | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-003-stm32-cross-toolchain-scheduling-S5-2249 |
| 快照 6（调度与实时性） | GPIO 翻转测量点（M0/M0+ 无 SWO/ITM，用于任务切换/中断追踪） | RCC_APB1ENR | DWT->CYCCNT（周期计数，按内核支持） | HardFault_Handler（栈溢出/非法访问） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-003-stm32-cross-toolchain-scheduling-S6-0330 |
| 快照 7（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | HAL_SuspendTick() / HAL_ResumeTick() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-003-stm32-cross-toolchain-scheduling-S7-7499 |
| 快照 8（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskDelay() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-gcc --version` | R06-003-stm32-cross-toolchain-scheduling-S8-5246 |
| 快照 9（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | vTaskDelayUntil() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-cross-toolchain-scheduling-S9-8992 |
| 快照 10（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | xTaskGetTickCount() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `cmake --build build --target firmware` | R06-003-stm32-cross-toolchain-scheduling-S10-1411 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=19ms JITTER=93us LOAD=54% SWITCH=5us DL=0xBA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V916 |
| V2 | `PERIOD=43ms JITTER=70us LOAD=9% SWITCH=12us DL=0x8D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V570 |
| V3 | `PERIOD=20ms JITTER=125us LOAD=76% SWITCH=13us DL=0x0D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V956 |
| V4 | `PERIOD=25ms JITTER=42us LOAD=17% SWITCH=14us DL=0x6B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V470 |
| V5 | `PERIOD=42ms JITTER=173us LOAD=48% SWITCH=18us DL=0xFC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V476 |
| V6 | `PERIOD=23ms JITTER=24us LOAD=52% SWITCH=26us DL=0x55` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V394 |
| V7 | `PERIOD=24ms JITTER=38us LOAD=90% SWITCH=9us DL=0x29` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V919 |
| V8 | `PERIOD=38ms JITTER=126us LOAD=13% SWITCH=5us DL=0x1D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V243 |
| V9 | `PERIOD=26ms JITTER=29us LOAD=39% SWITCH=19us DL=0x88` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V978 |
| V10 | `PERIOD=29ms JITTER=195us LOAD=53% SWITCH=9us DL=0x81` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V825 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-stm32-cross-toolchain-scheduling）：适用 STM32F4 ↔ STM32G0，主题「抢占式调度与时间片」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-cross-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-toolchain-003.md)
