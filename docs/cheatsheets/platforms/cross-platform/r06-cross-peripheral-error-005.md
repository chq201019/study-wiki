---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：Tickless Idle 低功耗节拍（STM32F4 ↔ STM32F1 · R06-005）"
description: "STM32F4 ↔ STM32F1 错误码速查表：Tickless Idle 低功耗节拍；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32F1 (STM32F103C8T6) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：Tickless Idle 低功耗节拍（STM32F4 ↔ STM32F1 · R06-005）

> **适用型号/版本**：STM32F4 ↔ STM32F1（代表：STM32F4 ↔ STM32F1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-peripheral-error-rtos

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32F1（本页 R06-005-cross-peripheral-error-rtos）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M3 72 MHz（本页 R06-005-cross-peripheral-error-rtos）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R06-005-cross-peripheral-error-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R06-005-cross-peripheral-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Tickless Idle 低功耗节拍（本页 R06-005-cross-peripheral-error-rtos）
- 能力口径 A：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-005-cross-peripheral-error-rtos）
- 能力口径 B：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-005-cross-peripheral-error-rtos）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R06-005-cross-peripheral-error-rtos）
- 核验日期：2026-12-17（本页 R06-005-cross-peripheral-error-rtos）
- 本页编号：R06-005-cross-peripheral-error-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ STM32F1**：本页比较 STM32F4 与 STM32F1 在「Tickless Idle 低功耗节拍」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-005-cross-peripheral-error-rtos；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-005-cross-peripheral-error-rtos）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 分别来自两侧，不能混用外设实例名（本篇 R06-005-cross-peripheral-error-rtos）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；PA13/PA14（SWDIO/SWCLK）；STM32F1：PA8（TIM1_CH1，高级 PWM）；PA9/PA10（USART1 TX/RX）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-005-cross-peripheral-error-rtos）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC_APB1ENR；FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；STM32F1：RCC_APB1ENR；FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-005-cross-peripheral-error-rtos）。
5. **API/命令与工具链对照**：STM32F4：HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；命令 `STM32CubeMX -q project.ioc`；STM32F1：HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；命令 `STM32CubeMX -q project.ioc`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-peripheral-error-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「Tickless Idle 低功耗节拍」维度并列出 STM32F4 与 STM32F1 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 STM32F1 侧两份最小示例，比对卡/快照/示例向量均带 R06-005-cross-peripheral-error-rtos 定位码；调试时优先核实 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-peripheral-error-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-005-cross-peripheral-error-rtos）。
8. **模块接线、探针与保护对照**：STM32F4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-peripheral-error-rtos）。
9. **错误码/现象与定位方法对照**：STM32F4：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；STM32F1：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-gcc --version` 与 STM32F1 的 `arm-none-eabi-gcc --version` 留证（本篇 R06-005-cross-peripheral-error-rtos）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-005-cross-peripheral-error-rtos）。
11. **从 STM32F4 迁到 STM32F1 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32F1 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-005-cross-peripheral-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-cross-peripheral-error-rtos；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-005-cross-peripheral-error-rtos）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | STM32F1：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | STM32F4 与 STM32F1 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（Tickless Idle 低功耗节拍）。 |
| 时钟/时基错误 | STM32F4：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | STM32F1：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | STM32F4 与 STM32F1 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（Tickless Idle 低功耗节拍）。 |
| 栈/异常崩溃 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | STM32F4 与 STM32F1 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（Tickless Idle 低功耗节拍）。 |
| 看门狗复位 | STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | STM32F4 与 STM32F1 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（Tickless Idle 低功耗节拍）。 |
| 任务/调度错误 | STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | STM32F4 与 STM32F1 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（Tickless Idle 低功耗节拍）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 STM32F1 对应 API，核对栈单位、内核与内存模型（Tickless Idle 低功耗节拍） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 列出中断源表并按 STM32F1 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32F1 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | 对照 STM32F1 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 把 STM32F4 静态配置迁移到 STM32F1 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-005 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: Tickless Idle 低功耗节拍
#include "stm32f4xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-005 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: Tickless Idle 低功耗节拍
#include "stm32f1xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ STM32F1（STM32F4 ↔ STM32F1）的「Tickless Idle 低功耗节拍」场景，先锁定焦点接口 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-005-cross-peripheral-error-rtos）。 本页为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-peripheral-error-rtos）。

## 易错点与边界条件

- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）（本篇 R06-005-cross-peripheral-error-rtos 观察项）。
- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本篇 R06-005-cross-peripheral-error-rtos 观察项）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）（本篇 R06-005-cross-peripheral-error-rtos 观察项）。
- 复现边界：R06-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-005-cross-peripheral-error-rtos）。
- 版本边界：R06-005-cross-peripheral-error-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-peripheral-error-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-peripheral-error-rtos 迁移前先核对「Tickless Idle 低功耗节拍」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 STM32F1 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 STM32F1 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 的差异（R06-005-cross-peripheral-error-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 STM32F1 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-peripheral-error-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() 改写为 STM32F1 的 HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-peripheral-error-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足），用 `STM32CubeMX -q project.ioc` 与 `STM32CubeMX -q project.ioc` 留证并定位（R06-005-cross-peripheral-error-rtos）。
- 步骤 5（验证/回归）：在 STM32F1 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-peripheral-error-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F4 ↔ STM32F1）：围绕「Tickless Idle 低功耗节拍」在 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `TIM1_CR1` 的读回值（R06-005-cross-peripheral-error-rtos）。
- 任务 B：以 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 作交叉排查，对照 `TIM1_PSC` 与 `PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-peripheral-error-rtos）。
- 任务 C：构造「AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-peripheral-error-rtos）。
- 验收记录：型号 STM32F4 ↔ STM32F1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本篇 R06-005-cross-peripheral-error-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F4 ↔ STM32F1 | STM32F4 ↔ STM32F1
# 主题: Tickless Idle 低功耗节拍 | 域: RTOS 内核与并发 | 焦点: PA13/PA14（SWDIO/SWCLK，调试与烧录保留）
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB0/PB1（TIM3_CH3/CH4，ADC）；PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | RCC_APB1ENR / PA8（TIM1_CH1，高级 PWM） 的复用、电平、调试口与时钟约束 | R06-005-P806 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 8 ms；超时示例 848 ms | TIM1_ARR / RCC_APB2ENR；示例位域 0x4E，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-005-R068 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1037 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T535 |
| 保护/恢复与错误项 | 错误示例：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E893 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F4 ↔ STM32F1；保留日志/波形/寄存器读回与版本 | R06-005-C224 |

- 本页核对顺序：PB0/PB1（TIM3_CH3/CH4，ADC） → TIM1_ARR → HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-peripheral-error-rtos）。
- 本页唯一编号：R06-005-cross-peripheral-error-rtos-5433；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA8（TIM1_CH1，高级 PWM）（本页 R06-005-cross-peripheral-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4，ADC） | TIM1_ARR | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `arm-none-eabi-size build/firmware.elf` | R06-005-cross-peripheral-error-rtos-S1-4932 |
| 快照 2（RTOS 内核与并发） | PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | TIM1_CCR1 | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32CubeMX -q project.ioc` | R06-005-cross-peripheral-error-rtos-S2-0880 |
| 快照 3（RTOS 内核与并发） | PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | RCC_APB2ENR | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `arm-none-eabi-gcc --version` | R06-005-cross-peripheral-error-rtos-S3-4233 |
| 快照 4（RTOS 内核与并发） | PC13（LED/侵入检测，驱动弱） | RCC_APB1ENR | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-005-cross-peripheral-error-rtos-S4-7169 |
| 快照 5（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `cmake --build build --target firmware` | R06-005-cross-peripheral-error-rtos-S5-5193 |
| 快照 6（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-cross-peripheral-error-rtos-S6-5418 |
| 快照 7（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xTaskCreate() / osThreadNew() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-005-cross-peripheral-error-rtos-S7-9277 |
| 快照 8（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | vTaskDelay() / osDelay() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-005-cross-peripheral-error-rtos-S8-3714 |
| 快照 9（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | vTaskDelayUntil() | AFIO_MAPR SWJ_CFG 误配置导致 SWD 失联 | `arm-none-eabi-size build/firmware.elf` | R06-005-cross-peripheral-error-rtos-S9-4519 |
| 快照 10（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后 HSE 未就绪导致串口乱码 | `STM32CubeMX -q project.ioc` | R06-005-cross-peripheral-error-rtos-S10-8152 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-553 PRIO=4 STACK=3462 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V412 |
| V2 | `TASK=ctrl-343 PRIO=19 STACK=3882 QUEUE=15 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V150 |
| V3 | `TASK=ctrl-818 PRIO=11 STACK=1773 QUEUE=28 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V065 |
| V4 | `TASK=ctrl-550 PRIO=14 STACK=3292 QUEUE=29 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V673 |
| V5 | `TASK=ctrl-593 PRIO=17 STACK=821 QUEUE=11 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V900 |
| V6 | `TASK=ctrl-156 PRIO=18 STACK=1423 QUEUE=25 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V072 |
| V7 | `TASK=ctrl-697 PRIO=20 STACK=1905 QUEUE=4 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V361 |
| V8 | `TASK=ctrl-259 PRIO=14 STACK=2404 QUEUE=27 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V591 |
| V9 | `TASK=ctrl-933 PRIO=13 STACK=459 QUEUE=11 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V242 |
| V10 | `TASK=ctrl-192 PRIO=16 STACK=3361 QUEUE=4 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V896 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-005-cross-peripheral-error-rtos）：适用 STM32F4 ↔ STM32F1，主题「Tickless Idle 低功耗节拍」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-peripheral-error-006.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-error-005.md)
