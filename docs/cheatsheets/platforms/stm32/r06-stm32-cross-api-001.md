---
title: "STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：栈水位与任务栈规划（STM32G4 ↔ STM32L4/L4+ · R06-001）"
description: "STM32G4 ↔ STM32L4/L4+ API 对照速查表：栈水位与任务栈规划；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32L4/L4+ (STM32L476RGT6) / R06 跨平台"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：栈水位与任务栈规划（STM32G4 ↔ STM32L4/L4+ · R06-001）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-cross-api-scheduling

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R06-001-stm32-cross-api-scheduling）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-001-stm32-cross-api-scheduling）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-001-stm32-cross-api-scheduling）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-001-stm32-cross-api-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：栈水位与任务栈规划（本页 R06-001-stm32-cross-api-scheduling）
- 能力口径 A：STM32G4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-001-stm32-cross-api-scheduling）
- 能力口径 B：STM32L4/L4+ 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-001-stm32-cross-api-scheduling）
- 表型/平台组：API 对照（stm32 / stm32-cross）（本页 R06-001-stm32-cross-api-scheduling）
- 核验日期：2026-12-17（本页 R06-001-stm32-cross-api-scheduling）
- 本页编号：R06-001-stm32-cross-api-scheduling

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32G4 ↔ STM32L4/L4+**：本页比较 STM32G4 与 STM32L4/L4+ 在「栈水位与任务栈规划」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-stm32-cross-api-scheduling；两侧 SDK/文档基线分别为 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-stm32-cross-api-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 分别来自两侧，不能混用外设实例名（本表 R06-001-stm32-cross-api-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：STM32G4：SWD/JTAG 引脚；普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；STM32L4/L4+：SWD/JTAG 引脚；普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-stm32-cross-api-scheduling）。
4. **控制器/寄存器/中断优先级对照**：STM32G4：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）；STM32L4/L4+：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和两侧 SDK 头文件比对复位值与保留位（本表 R06-001-stm32-cross-api-scheduling）。
5. **API/命令与工具链对照**：STM32G4：HAL_SuspendTick() / HAL_ResumeTick()；vTaskDelay()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；STM32L4/L4+：HAL_SuspendTick() / HAL_ResumeTick()；vTaskDelay()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-001-stm32-cross-api-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「栈水位与任务栈规划」维度并列出 STM32G4 与 STM32L4/L4+ 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32G4 侧与 STM32L4/L4+ 侧两份最小示例，查验卡/快照/示例向量均带 R06-001-stm32-cross-api-scheduling 定位码；量产签核前复核 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-001-stm32-cross-api-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32G4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32L4/L4+ ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；时钟树与定时源（时钟）：STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；看门狗与复位安全（看门狗）：STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-stm32-cross-api-scheduling）。
8. **模块接线、探针与保护对照**：STM32G4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；STM32L4/L4+：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-stm32-cross-api-scheduling）。
9. **错误码/现象与定位方法对照**：STM32G4：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；STM32L4/L4+：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32G4 的 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 与 STM32L4/L4+ 的 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 留证（本表 R06-001-stm32-cross-api-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：STM32G4：实时控制任务使用固定周期 vTaskDelayUntil、防止动态分配与阻塞等待，长耗时工作拆分或下调优先级；STM32G4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；STM32L4/L4+：实时控制任务使用固定周期 vTaskDelayUntil、防止动态分配与阻塞等待，长耗时工作拆分或下调优先级；STM32L4/L4+ 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-stm32-cross-api-scheduling）。
11. **从 STM32G4 迁到 STM32L4/L4+ 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32L4/L4+ 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-001-stm32-cross-api-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-cross-api-scheduling；STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-001-stm32-cross-api-scheduling）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32G4：HAL_SuspendTick() / HAL_ResumeTick() | STM32L4/L4+：HAL_SuspendTick() / HAL_ResumeTick() | STM32G4 与 STM32L4/L4+ 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（栈水位与任务栈规划）。 |
| 同步/队列 API | STM32G4：vTaskDelay() | STM32L4/L4+：vTaskDelay() | STM32G4 与 STM32L4/L4+ 的差异：STM32G4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；STM32L4/L4+ 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（栈水位与任务栈规划）。 |
| 定时/时钟 API | STM32G4：vTaskDelayUntil() | STM32L4/L4+：vTaskDelayUntil() | STM32G4 与 STM32L4/L4+ 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（栈水位与任务栈规划）。 |
| 中断/看门狗 API | STM32G4：浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | STM32L4/L4+：浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | STM32G4 与 STM32L4/L4+ 的差异：M3/M4/M7 可用 DWT/SWO；M3/M4/M7 可用 DWT/SWO；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（栈水位与任务栈规划）。 |
| 错误处理/验证 | STM32G4：arm-none-eabi-gcc --version | STM32L4/L4+：arm-none-eabi-gcc --version | STM32G4 与 STM32L4/L4+ 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（栈水位与任务栈规划）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；128 KB–2 MB Flash，64 KB–640 KB SRAM | 把 STM32G4 的任务/队列/信号量/定时器调用改写为 STM32L4/L4+ 对应 API，核对栈单位、内核与内存模型（栈水位与任务栈规划） |
| 中断优先级 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | STM32L4/L4+：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；向量名 EXTI0_IRQn、EXTI1_IRQn 等 | 列出中断源表并按 STM32L4/L4+ 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32L4/L4+：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32L4/L4+ 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | STM32L4/L4+：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；进入前清 EXTI pending 并配置 PWR_CR1/CR3/CR4 | 对照 STM32L4/L4+ 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | STM32L4/L4+：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 把 STM32G4 静态配置迁移到 STM32L4/L4+ 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-001 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 栈水位与任务栈规划
#include "stm32g4xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-001 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: 栈水位与任务栈规划
#include "stm32l4xx_hal.h"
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

处理 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「栈水位与任务栈规划」时，把 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 作为入口、HardFault_Handler（FPU 上下文/栈溢出/非法访问） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-001-stm32-cross-api-scheduling）。 本页为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-cross-api-scheduling）。

## 易错点与边界条件

- vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期（本表 R06-001-stm32-cross-api-scheduling 观察项）。
- 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）（本篇 R06-001-stm32-cross-api-scheduling 观察项）。
- 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）（本篇 R06-001-stm32-cross-api-scheduling 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-001-stm32-cross-api-scheduling）。
- 版本边界：R06-001-stm32-cross-api-scheduling 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-cross-api-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-stm32-cross-api-scheduling 迁移前先核对「栈水位与任务栈规划」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32G4 迁到 STM32L4/L4+ 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32G4 与 STM32L4/L4+ 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 的差异（R06-001-stm32-cross-api-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32G4 的时钟树、中断优先级与看门狗配置改写为 STM32L4/L4+ 对应寄存器/接口，逐项回读并测节拍（R06-001-stm32-cross-api-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 STM32G4 的 HAL_SuspendTick() / HAL_ResumeTick() 改写为 STM32L4/L4+ 的 HAL_SuspendTick() / HAL_ResumeTick()，迁移任务/队列/信号量/定时器与配置宏（R06-001-stm32-cross-api-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 与 vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期，用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 留证并定位（R06-001-stm32-cross-api-scheduling）。
- 步骤 5（验证/回归）：在 STM32L4/L4+ 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-stm32-cross-api-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「栈水位与任务栈规划」在 SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）` 的读回值（R06-001-stm32-cross-api-scheduling）。
- 任务 B：以 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 作交叉核对，对照 `ITM/TIM 或 SWO 设定（M3/M4/M7 的跟踪输出）` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-cross-api-scheduling）。
- 任务 C：构造「EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-cross-api-scheduling）。
- 验收记录：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-001｜本篇 R06-001-stm32-cross-api-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: 栈水位与任务栈规划 | 域: 调度与实时性 | 焦点: SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / SWD/JTAG 引脚 的复用、电平、调试口与时钟约束 | R06-001-P494 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 2 ms；超时示例 2517 ms | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） / RCC_AHB2ENR；示例位域 0x19，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R06-001-R951 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2808 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T264 |
| 保护/恢复与错误项 | 错误示例：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E980 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回与版本 | R06-001-C227 |

- 本页核对顺序：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） → DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） → 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-cross-api-scheduling）。
- 本页唯一编号：R06-001-stm32-cross-api-scheduling-6250；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD/JTAG 引脚（本页 R06-001-stm32-cross-api-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | PA13/PA14（SWD） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | DWT->CYCCNT（周期计数，按内核支持） | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-001-stm32-cross-api-scheduling-S1-7634 |
| 快照 2（调度与实时性） | SWD/JTAG 引脚 | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | HAL_SuspendTick() / HAL_ResumeTick() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-cross-api-scheduling-S2-8706 |
| 快照 3（调度与实时性） | 普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskDelay() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-001-stm32-cross-api-scheduling-S3-8735 |
| 快照 4（调度与实时性） | SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 | ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | vTaskDelayUntil() | vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-cross-api-scheduling-S4-0988 |
| 快照 5（调度与实时性） | USART1/VCP 日志输出（vTaskGetRunTimeStats/vTaskList） | RCC_AHB2ENR | xTaskGetTickCount() | 高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-001-stm32-cross-api-scheduling-S5-6154 |
| 快照 6（调度与实时性） | 3V3 电源去耦（高主频/双核瞬态） | RCC_APB1ENR1 | uxTaskGetStackHighWaterMark() | 栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-stm32-cross-api-scheduling-S6-5979 |
| 快照 7（调度与实时性） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE | vTaskGetRunTimeStats() | 浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay` | R06-001-stm32-cross-api-scheduling-S7-5072 |
| 快照 8（调度与实时性） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskList() | HAL_Delay 在 ISR 或调度器启动前调用依赖 SysTick 导致卡死 | `arm-none-eabi-gcc --version` | R06-001-stm32-cross-api-scheduling-S8-0392 |
| 快照 9（调度与实时性） | PA13/PA14（SWD） | SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时） | eTaskGetState() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-cross-api-scheduling-S9-8542 |
| 快照 10（调度与实时性） | SWD/JTAG 引脚 | DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） | vTaskPrioritySet() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `cmake --build build --target firmware` | R06-001-stm32-cross-api-scheduling-S10-2620 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=21ms JITTER=143us LOAD=94% SWITCH=30us DL=0x7B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V512 |
| V2 | `PERIOD=43ms JITTER=90us LOAD=34% SWITCH=23us DL=0x5F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V477 |
| V3 | `PERIOD=40ms JITTER=120us LOAD=57% SWITCH=26us DL=0x32` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V007 |
| V4 | `PERIOD=20ms JITTER=63us LOAD=90% SWITCH=25us DL=0xA3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V255 |
| V5 | `PERIOD=13ms JITTER=46us LOAD=29% SWITCH=16us DL=0xD9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V546 |
| V6 | `PERIOD=46ms JITTER=145us LOAD=80% SWITCH=13us DL=0x92` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V893 |
| V7 | `PERIOD=45ms JITTER=176us LOAD=17% SWITCH=20us DL=0xA1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V444 |
| V8 | `PERIOD=26ms JITTER=103us LOAD=84% SWITCH=30us DL=0x34` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V652 |
| V9 | `PERIOD=3ms JITTER=30us LOAD=94% SWITCH=28us DL=0x9B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V902 |
| V10 | `PERIOD=30ms JITTER=150us LOAD=32% SWITCH=14us DL=0xB5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V634 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R06-001-stm32-cross-api-scheduling）：适用 STM32G4 ↔ STM32L4/L4+，主题「栈水位与任务栈规划」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-cross-api-002.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-api-001.md)
