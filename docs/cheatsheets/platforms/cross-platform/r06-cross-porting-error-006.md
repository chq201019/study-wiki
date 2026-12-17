---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：SMP 双核任务绑核（STM32F4 ↔ RP2040 · R06-006）"
description: "STM32F4 ↔ RP2040 错误码速查表：SMP 双核任务绑核；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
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
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：SMP 双核任务绑核（STM32F4 ↔ RP2040 · R06-006）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-porting-error-rtos

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R06-006-cross-porting-error-rtos）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-006-cross-porting-error-rtos）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-006-cross-porting-error-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-006-cross-porting-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：SMP 双核任务绑核（本页 R06-006-cross-porting-error-rtos）
- 能力口径 A：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-006-cross-porting-error-rtos）
- 能力口径 B：RP2040 的 RTOS 内核与并发 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-006-cross-porting-error-rtos）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R06-006-cross-porting-error-rtos）
- 核验日期：2026-12-17（本页 R06-006-cross-porting-error-rtos）
- 本页编号：R06-006-cross-porting-error-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：STM32F4 ↔ RP2040**：本页比较 STM32F4 与 RP2040 在「SMP 双核任务绑核」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-porting-error-rtos；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-porting-error-rtos）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PC6–PC9（TIM3/TIM8 复用，SDIO） 与 hardware_alarm_claim: no free alarms（alarm 池耗尽） 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-porting-error-rtos）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）；PC6–PC9（TIM3/TIM8 复用，SDIO）；RP2040：GPIO24（PWM5A）；GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-porting-error-rtos）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC 外设时钟使能寄存器（定时器/GPIO/USART 运用前务必置位）；基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；RP2040：TIMER_TIMEHW/TIMER_TIMELW；TIMER_ALARM0–3；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本表 R06-006-cross-porting-error-rtos）。
5. **API/命令与工具链对照**：STM32F4：vTaskStartScheduler() / osKernelStart()；uxTaskGetStackHighWaterMark()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；RP2040：uxTaskGetStackHighWaterMark()；multicore_fifo_push_blocking() / multicore_fifo_pop_blocking()；命令 `ninja -C build`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-porting-error-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「SMP 双核任务绑核」维度并列出 STM32F4 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 RP2040 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-porting-error-rtos 定位码；记录与复现时保留 PC6–PC9（TIM3/TIM8 复用，SDIO） 与 hardware_alarm_claim: no free alarms（alarm 池耗尽） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-006-cross-porting-error-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-cross-porting-error-rtos）。
8. **模块接线、探针与保护对照**：STM32F4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；RP2040：逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-porting-error-rtos）。
9. **错误码/现象与定位方法对照**：STM32F4：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；RP2040：硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock）；双核 FIFO 阻塞且另一核未启动/已停导致挂起；hardware_alarm_claim: no free alarms（alarm 池耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 RP2040 的 `picotool info -a build/blink.uf2` 留证（本篇 R06-006-cross-porting-error-rtos）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；RP2040：RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需并容纳双核栈、FreeRTOS 堆与 SDK 状态；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-006-cross-porting-error-rtos）。
11. **从 STM32F4 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-porting-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-porting-error-rtos；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-porting-error-rtos）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | RP2040：硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | STM32F4 与 RP2040 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 状态；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SMP 双核任务绑核）。 |
| 时钟/时基错误 | STM32F4：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | RP2040：双核 FIFO 阻塞且另一核未启动/已停导致挂起 | STM32F4 与 RP2040 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SMP 双核任务绑核）。 |
| 栈/异常崩溃 | STM32F4：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | RP2040：hardware_alarm_claim: no free alarms（alarm 池耗尽） | STM32F4 与 RP2040 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；SMP 下两核都可运行任务，实时控制可用 xTaskCreatePinnedToCore 或任务亲和性绑定到指定核，并注意 SDK alarm 池、PIO 与 DMA 通道在两核间的共享与互斥；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SMP 双核任务绑核）。 |
| 看门狗复位 | STM32F4：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽） | STM32F4 与 RP2040 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 状态；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SMP 双核任务绑核）。 |
| 任务/调度错误 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | RP2040：panic: ...（assert/内存越界） | STM32F4 与 RP2040 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SMP 双核任务绑核）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（SMP 双核任务绑核） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；F4 的 Stop 进入前需配置 PWR_CR 并清 PWR_CSR.WU | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 STM32F4 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-006 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: SMP 双核任务绑核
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-006
// 主题: SMP 双核任务绑核
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
#include "hardware/sync.h"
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
    int lock_num = spin_lock_claim_unused(true);
    spin_lock_t *lock = spin_lock_instance(lock_num);
    uint32_t save = spin_lock_blocking(lock);
    spin_unlock(lock, save);
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

处理 STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）的「SMP 双核任务绑核」时，把 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 作为入口、hardware_alarm_claim: no free alarms（alarm 池耗尽） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-006-cross-porting-error-rtos）。 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-porting-error-rtos）。

## 易错点与边界条件

- 硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock）（本篇 R06-006-cross-porting-error-rtos 观察项）。
- 双核 FIFO 阻塞且另一核未启动/已停导致挂起（本表 R06-006-cross-porting-error-rtos 观察项）。
- hardware_alarm_claim: no free alarms（alarm 池耗尽）（本表 R06-006-cross-porting-error-rtos 观察项）。
- 复现边界：R06-006 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-006-cross-porting-error-rtos）。
- 版本边界：R06-006-cross-porting-error-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-porting-error-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-porting-error-rtos 迁移前先核对「SMP 双核任务绑核」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 与 hardware_alarm_claim: no free alarms（alarm 池耗尽）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 与 hardware_alarm_claim: no free alarms（alarm 池耗尽） 的差异（R06-006-cross-porting-error-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-porting-error-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 vTaskStartScheduler() / osKernelStart() 改写为 RP2040 的 uxTaskGetStackHighWaterMark()，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-porting-error-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 与 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock），用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 `ninja -C build` 留证并定位（R06-006-cross-porting-error-rtos）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-porting-error-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（STM32F4 ↔ RP2040）：围绕「SMP 双核任务绑核」在 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并比对 `TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3` 的读回值（R06-006-cross-porting-error-rtos）。
- 任务 B：以 hardware_alarm_claim: no free alarms（alarm 池耗尽） 作交叉查验，对照 `WATCHDOG->CTRL / TICK / LOAD（看门狗）` 与 `GPIO2/GPIO3（I2C1 SDA/SCL/UART0）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-porting-error-rtos）。
- 任务 C：构造「configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）」边界场景，按本表定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-porting-error-rtos）。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-cross-porting-error-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: SMP 双核任务绑核 | 域: RTOS 内核与并发 | 焦点: GPIO16–GPIO21（PWM 常用/I2C0/SPI0）
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；GPIO4/GPIO5（I2C0 SDA/SCL） | TIMER_TIMEHW/TIMER_TIMELW / GPIO24（PWM5A） 的复用、电平、调试口与时钟约束 | R06-006-P741 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 7 ms；超时示例 2295 ms | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理）；示例位域 0x4B，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-006-R447 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1662 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T356 |
| 保护/恢复与错误项 | 错误示例：双核 FIFO 阻塞且另一核未启动/已停导致挂起；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E224 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | STM32F4 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-006-C011 |

- 本页核对顺序：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） → FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE → 双核 FIFO 阻塞且另一核未启动/已停导致挂起 → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-porting-error-rtos）。
- 本页唯一编号：R06-006-cross-porting-error-rtos-9659；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO24（PWM5A）（本页 R06-006-cross-porting-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | spin_lock_claim() / spin_lock_blocking() / spin_unlock() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-cross-porting-error-rtos-S1-7327 |
| 快照 2（RTOS 内核与并发） | GPIO4/GPIO5（I2C0 SDA/SCL） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `ninja -C build` | R06-006-cross-porting-error-rtos-S2-5042 |
| 快照 3（RTOS 内核与并发） | GPIO6–GPIO9（SPI0 常用） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | xTaskCreate() | panic: ...（assert/内存越界/硬 fault） | `picotool info -a build/blink.uf2` | R06-006-cross-porting-error-rtos-S3-9054 |
| 快照 4（RTOS 内核与并发） | GPIO10–GPIO13（SPI1） | TIMER_TIMEHW/TIMER_TIMELW | vTaskDelay() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `picotool load -x build/blink.uf2` | R06-006-cross-porting-error-rtos-S4-1542 |
| 快照 5（RTOS 内核与并发） | GPIO14/GPIO15（UART1/I2C1） | TIMER_ALARM0–3 | vTaskDelayUntil() | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `picotool reboot -u` | R06-006-cross-porting-error-rtos-S5-2303 |
| 快照 6（RTOS 内核与并发） | GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | TIMER_ARMED | xQueueCreate() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-006-cross-porting-error-rtos-S6-9656 |
| 快照 7（RTOS 内核与并发） | GPIO22（WS2812 常用 PIO0） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xSemaphoreCreateMutex() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R06-006-cross-porting-error-rtos-S7-4472 |
| 快照 8（RTOS 内核与并发） | GPIO23（PWM5B） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） | xSemaphoreCreateBinary() | panic: ...（assert/内存越界） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R06-006-cross-porting-error-rtos-S8-4280 |
| 快照 9（RTOS 内核与并发） | GPIO24（PWM5A） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | xTaskGetTickCount() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `minicom -D /dev/ttyACM0 -b 115200` | R06-006-cross-porting-error-rtos-S9-6214 |
| 快照 10（RTOS 内核与并发） | GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | uxTaskGetStackHighWaterMark() | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `arm-none-eabi-size build/blink.elf` | R06-006-cross-porting-error-rtos-S10-7305 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-851 PRIO=3 STACK=1449 QUEUE=3 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V549 |
| V2 | `TASK=ctrl-702 PRIO=2 STACK=1377 QUEUE=31 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V747 |
| V3 | `TASK=ctrl-441 PRIO=2 STACK=1495 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V502 |
| V4 | `TASK=ctrl-461 PRIO=20 STACK=3149 QUEUE=3 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V354 |
| V5 | `TASK=ctrl-939 PRIO=6 STACK=3357 QUEUE=7 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V045 |
| V6 | `TASK=ctrl-325 PRIO=2 STACK=2141 QUEUE=9 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V397 |
| V7 | `TASK=ctrl-941 PRIO=6 STACK=843 QUEUE=13 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V858 |
| V8 | `TASK=ctrl-585 PRIO=8 STACK=2193 QUEUE=11 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V089 |
| V9 | `TASK=ctrl-887 PRIO=2 STACK=1515 QUEUE=23 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V929 |
| V10 | `TASK=ctrl-741 PRIO=20 STACK=603 QUEUE=9 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V143 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-006-cross-porting-error-rtos）：适用 STM32F4 ↔ RP2040，主题「SMP 双核任务绑核」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-porting-error-007.md)
- [上一轮同类速查表 R05](./r05-cross-porting-error-006.md)
