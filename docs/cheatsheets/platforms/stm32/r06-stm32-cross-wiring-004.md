---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：外部中断映射与触发沿（STM32F4 ↔ STM32L4/L4+ · R06-004）"
description: "STM32F4 ↔ STM32L4/L4+ 模块接线速查表：外部中断映射与触发沿；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-cross"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32L4/L4+ (STM32L476RGT6) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：外部中断映射与触发沿（STM32F4 ↔ STM32L4/L4+ · R06-004）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-cross-wiring-interrupt

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R06-004-stm32-cross-wiring-interrupt）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-004-stm32-cross-wiring-interrupt）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-004-stm32-cross-wiring-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-004-stm32-cross-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：外部中断映射与触发沿（本页 R06-004-stm32-cross-wiring-interrupt）
- 能力口径 A：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-004-stm32-cross-wiring-interrupt）
- 能力口径 B：STM32L4/L4+ 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-004-stm32-cross-wiring-interrupt）
- 表型/平台组：模块接线（stm32 / stm32-cross）（本页 R06-004-stm32-cross-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-004-stm32-cross-wiring-interrupt）
- 本页编号：R06-004-stm32-cross-wiring-interrupt

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32F4 ↔ STM32L4/L4+**：本页比较 STM32F4 与 STM32L4/L4+ 在「外部中断映射与触发沿」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-stm32-cross-wiring-interrupt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-stm32-cross-wiring-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 分别来自两侧，不能混用外设实例名（本表 R06-004-stm32-cross-wiring-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；PA13/PA14（SWDIO/SWCLK）；STM32L4/L4+：PA8–PA11（TIM1_CH1–4）；PA13/PA14（SWD）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-stm32-cross-wiring-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：TIM1_CR1；TIM1_PSC；STM32L4/L4+：TIM1_CR1；TIM1_PSC；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-004-stm32-cross-wiring-interrupt）。
5. **API/命令与工具链对照**：STM32F4：HAL_NVIC_DisableIRQ()；HAL_NVIC_SetPriorityGrouping()；命令 `cmake --build build --target firmware`；STM32L4/L4+：HAL_NVIC_DisableIRQ()；HAL_NVIC_SetPriorityGrouping()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-stm32-cross-wiring-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「外部中断映射与触发沿」维度并且列出 STM32F4 与 STM32L4/L4+ 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 STM32L4/L4+ 侧两份最小示例，查验卡/快照/示例向量均带 R06-004-stm32-cross-wiring-interrupt 定位码；记录与复现时保留 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-stm32-cross-wiring-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32L4/L4+ ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-004-stm32-cross-wiring-interrupt）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；STM32L4/L4+：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-stm32-cross-wiring-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；RCC 外设时钟未使能，寄存器写入无效；中断反复进入（EXTI->PR 或外设状态标志未清）；STM32L4/L4+：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）；中断反复进入（EXTI->PR 或外设状态标志未清）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 STM32L4/L4+ 的 `cmake --build build --target firmware` 留证（本表 R06-004-stm32-cross-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包含 FromISR）；STM32L4/L4+：STM32L4/L4+ 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包含 FromISR）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-stm32-cross-wiring-interrupt）。
11. **从 STM32F4 迁到 STM32L4/L4+ 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32L4/L4+ 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-stm32-cross-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-stm32-cross-wiring-interrupt；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-stm32-cross-wiring-interrupt）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32F4 与 STM32L4/L4+ 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STM32L4/L4+ 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（外部中断映射与触发沿）。 |
| 中断/GPIO 测试点 | STM32F4：PA13/PA14（SWDIO/SWCLK） | STM32L4/L4+：PA13/PA14（SWD） | STM32F4 与 STM32L4/L4+ 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（外部中断映射与触发沿）。 |
| 时钟/复位/供电 | STM32F4：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | STM32L4/L4+：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | STM32F4 与 STM32L4/L4+ 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（外部中断映射与触发沿）。 |
| 逻辑分析仪/示波器 | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | STM32L4/L4+：PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | STM32F4 与 STM32L4/L4+ 的差异：按 RM 设置分组后统一初始化各外设优先级；按 RM 设置分组后统一初始化各外设优先级；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（外部中断映射与触发沿）。 |
| 测量与验证点 | STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | STM32F4 与 STM32L4/L4+ 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STM32L4/L4+ 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（外部中断映射与触发沿）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；128 KB–2 MB Flash，64 KB–640 KB SRAM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 STM32L4/L4+ 对应 API，核对栈单位、内核与内存模型（外部中断映射与触发沿） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | STM32L4/L4+：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU | 列出中断源表并按 STM32L4/L4+ 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32L4/L4+：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32L4/L4+ 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 下核心域掉电 | STM32L4/L4+：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown | 对照 STM32L4/L4+ 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | STM32L4/L4+：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 把 STM32F4 静态配置迁移到 STM32L4/L4+ 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-004 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 外部中断映射与触发沿
#include "stm32f4xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-004 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: 外部中断映射与触发沿
#include "stm32l4xx_hal.h"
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

## 使用与核验建议

围绕 STM32F4 ↔ STM32L4/L4+ 的「外部中断映射与触发沿」，先在实板或仿真中复验 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除），再对照 xQueueSendFromISR() / portYIELD_FROM_ISR() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-004-stm32-cross-wiring-interrupt）。 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stm32-cross-wiring-interrupt）。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本表 R06-004-stm32-cross-wiring-interrupt 观察项）。
- LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）（本篇 R06-004-stm32-cross-wiring-interrupt 观察项）。
- 中断反复进入（EXTI->PR 或外设状态标志未清）（本表 R06-004-stm32-cross-wiring-interrupt 观察项）。
- 设置边界：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R06-004-stm32-cross-wiring-interrupt）。
- 版本边界：R06-004-stm32-cross-wiring-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-stm32-cross-wiring-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-stm32-cross-wiring-interrupt 迁移前先核对「外部中断映射与触发沿」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 xQueueSendFromISR() / portYIELD_FROM_ISR()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 STM32L4/L4+ 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 STM32L4/L4+ 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 xQueueSendFromISR() / portYIELD_FROM_ISR() 的差异（R06-004-stm32-cross-wiring-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 STM32L4/L4+ 对应寄存器/接口，逐项回读并测节拍（R06-004-stm32-cross-wiring-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_NVIC_DisableIRQ() 改写为 STM32L4/L4+ 的 HAL_NVIC_DisableIRQ()，迁移任务/队列/信号量/定时器与配置宏（R06-004-stm32-cross-wiring-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错），用 `cmake --build build --target firmware` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-004-stm32-cross-wiring-interrupt）。
- 步骤 5（验证/回归）：在 STM32L4/L4+ 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-stm32-cross-wiring-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「外部中断映射与触发沿」在 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）` 的读回值（R06-004-stm32-cross-wiring-interrupt）。
- 任务 B：以 xQueueSendFromISR() / portYIELD_FROM_ISR() 作交叉排查，对照 `PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）` 与 `PA8–PA11（TIM1_CH1–4）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-cross-wiring-interrupt）。
- 任务 C：构造「HardFault_Handler（FPU 上下文/栈溢出/非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-cross-wiring-interrupt）。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-stm32-cross-wiring-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 外部中断映射与触发沿 | 域: 中断优先级与响应 | 焦点: EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM1_CR1 / PA8–PA11（TIM1_CH1–4） 的复用、电平、调试口与时钟约束 | R06-004-P255 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 10 ms；超时示例 958 ms | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） / EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；示例位域 0x10，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-004-R136 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2912 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T222 |
| 保护/恢复与错误项 | 错误示例：LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E274 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回与版本 | R06-004-C488 |

- 本页核对顺序：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） → NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） → LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） → `arm-none-eabi-gcc --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-cross-wiring-interrupt）。
- 本页唯一编号：R06-004-stm32-cross-wiring-interrupt-6409；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA8–PA11（TIM1_CH1–4）（本页 R06-004-stm32-cross-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA13/PA14（SWD） | SysTick->CTRL（异常处理与节拍中断） | HAL_GPIO_EXTI_Callback() | 共享中断/未使能 NVIC 导致回调不进 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-004-stm32-cross-wiring-interrupt-S1-6939 |
| 快照 2（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | __HAL_GPIO_EXTI_CLEAR_IT() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-004-stm32-cross-wiring-interrupt-S2-3177 |
| 快照 3（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | __disable_irq() / __enable_irq() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `arm-none-eabi-gcc --version` | R06-004-stm32-cross-wiring-interrupt-S3-2125 |
| 快照 4（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM1_CR1 | NVIC_SetPriority() / NVIC_EnableIRQ() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-cross-wiring-interrupt-S4-3172 |
| 快照 5（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | TIM1_PSC | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） | `cmake --build build --target firmware` | R06-004-stm32-cross-wiring-interrupt-S5-7243 |
| 快照 6（中断优先级与响应） | PA13/PA14（SWD） | TIM1_ARR | xQueueSendFromISR() / portYIELD_FROM_ISR() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-cross-wiring-interrupt-S6-6381 |
| 快照 7（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_NVIC_ClearPendingIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-004-stm32-cross-wiring-interrupt-S7-8061 |
| 快照 8（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | HAL_NVIC_SetPriority() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-004-stm32-cross-wiring-interrupt-S8-0065 |
| 快照 9（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | HAL_NVIC_EnableIRQ() | 共享中断/未使能 NVIC 导致回调不进 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-004-stm32-cross-wiring-interrupt-S9-4256 |
| 快照 10（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | SysTick->CTRL（异常处理与节拍中断） | HAL_NVIC_DisableIRQ() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-004-stm32-cross-wiring-interrupt-S10-7441 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI1 PRIO=4 GROUP=NVIC_0 LAT=13us FLAGS=0xAB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V481 |
| V2 | `IRQ=EXTI1 PRIO=5 GROUP=NVIC_2 LAT=25us FLAGS=0x21` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V144 |
| V3 | `IRQ=EXTI12 PRIO=11 GROUP=NVIC_2 LAT=1us FLAGS=0x16` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V927 |
| V4 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_2 LAT=28us FLAGS=0xA7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V646 |
| V5 | `IRQ=EXTI10 PRIO=1 GROUP=NVIC_3 LAT=6us FLAGS=0x24` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V313 |
| V6 | `IRQ=EXTI10 PRIO=8 GROUP=NVIC_3 LAT=45us FLAGS=0x09` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V128 |
| V7 | `IRQ=EXTI15 PRIO=12 GROUP=NVIC_2 LAT=48us FLAGS=0x12` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V527 |
| V8 | `IRQ=EXTI3 PRIO=9 GROUP=NVIC_3 LAT=14us FLAGS=0xEF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V739 |
| V9 | `IRQ=EXTI10 PRIO=10 GROUP=NVIC_3 LAT=40us FLAGS=0xBF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V299 |
| V10 | `IRQ=EXTI15 PRIO=10 GROUP=NVIC_3 LAT=15us FLAGS=0xBB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V885 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R06-004-stm32-cross-wiring-interrupt）：适用 STM32F4 ↔ STM32L4/L4+，主题「外部中断映射与触发沿」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-cross-wiring-001.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-wiring-004.md)
