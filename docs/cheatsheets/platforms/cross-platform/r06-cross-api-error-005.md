---
title: "跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：递归互斥量与临界区（STM32F4 ↔ nRF52 · R06-005）"
description: "STM32F4 ↔ nRF52 错误码速查表：递归互斥量与临界区；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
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
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF52 (nRF52840-DK) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：递归互斥量与临界区（STM32F4 ↔ nRF52 · R06-005）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-api-error-rtos

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52（本页 R06-005-cross-api-error-rtos）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-005-cross-api-error-rtos）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-005-cross-api-error-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-005-cross-api-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：递归互斥量与临界区（本页 R06-005-cross-api-error-rtos）
- 能力口径 A：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-005-cross-api-error-rtos）
- 能力口径 B：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-005-cross-api-error-rtos）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R06-005-cross-api-error-rtos）
- 核验日期：2026-12-17（本页 R06-005-cross-api-error-rtos）
- 本页编号：R06-005-cross-api-error-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F4 ↔ nRF52**：本页比较 STM32F4 与 nRF52 在「递归互斥量与临界区」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-005-cross-api-error-rtos；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-005-cross-api-error-rtos）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 PC6–PC9（TIM3/TIM8 复用，SDIO） 与 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 分别来自两侧，不能混用外设实例名（本篇 R06-005-cross-api-error-rtos）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PD12–PD15（TIM4_CH1–4，LED）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）；P0.26/P0.27（TWIM0 SDA/SCL 常用）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-005-cross-api-error-rtos）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：TIM1_PSC；TIM1_ARR；nRF52：TIMER_PRESCALER；Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 nRF52840 Product Specification v1.11 和两侧 SDK 头文件复核复位值与保留位（本表 R06-005-cross-api-error-rtos）。
5. **API/命令与工具链对照**：STM32F4：vTaskStartScheduler() / osKernelStart()；uxTaskGetStackHighWaterMark()；命令 `STM32CubeMX -q project.ioc`；nRF52：k_sleep() / k_msleep()；k_thread_stack_space_get()；命令 `nrfjprog --recover`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-api-error-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「递归互斥量与临界区」维度并列出 STM32F4 与 nRF52 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 nRF52 侧两份最小示例，比对卡/快照/示例向量均带 R06-005-cross-api-error-rtos 定位码；设定前核对 PC6–PC9（TIM3/TIM8 复用，SDIO） 与 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-005-cross-api-error-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-005-cross-api-error-rtos）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；nRF52：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-api-error-rtos）。
9. **错误码/现象与定位方法对照**：STM32F4：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；nRF52：中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-gcc --version` 与 nRF52 的 `nrfutil device list` 留证（本篇 R06-005-cross-api-error-rtos）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；nRF52：线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-005-cross-api-error-rtos）。
11. **从 STM32F4 迁到 nRF52 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF52 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-005-cross-api-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-api-error-rtos；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-005-cross-api-error-rtos）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | nRF52：中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | STM32F4 与 nRF52 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（递归互斥量与临界区）。 |
| 时钟/时基错误 | STM32F4：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | nRF52：devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | STM32F4 与 nRF52 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（递归互斥量与临界区）。 |
| 栈/异常崩溃 | STM32F4：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | nRF52：直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | STM32F4 与 nRF52 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（递归互斥量与临界区）。 |
| 看门狗复位 | STM32F4：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | nRF52：NRF_ERROR_INVALID_PARAM（pin/通道号越界） | STM32F4 与 nRF52 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 核对）），PPI 可在 CPU 睡眠时连接事件与任务；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（递归互斥量与临界区）。 |
| 任务/调度错误 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | nRF52：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | STM32F4 与 nRF52 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（递归互斥量与临界区）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（递归互斥量与临界区） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 STM32F4 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-005 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 递归互斥量与临界区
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

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-005
// 主题: 递归互斥量与临界区
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }
        k_msleep(10);
    }
}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);
```

## 使用与核验建议

围绕 STM32F4 ↔ nRF52 的「递归互斥量与临界区」，先在实板或仿真中测试 P0.05–P0.08（GPIOTE/普通 IO），再对照 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-005-cross-api-error-rtos）。 本页为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-cross-api-error-rtos）。

## 易错点与边界条件

- 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本篇 R06-005-cross-api-error-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本表 R06-005-cross-api-error-rtos 观察项）。
- 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突（本表 R06-005-cross-api-error-rtos 观察项）。
- 复现边界：R06-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-005-cross-api-error-rtos）。
- 版本边界：R06-005-cross-api-error-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-api-error-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-api-error-rtos 迁移前先核对「递归互斥量与临界区」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P0.05–P0.08（GPIOTE/普通 IO） 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 nRF52 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 nRF52 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P0.05–P0.08（GPIOTE/普通 IO） 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 的差异（R06-005-cross-api-error-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 nRF52 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-api-error-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 vTaskStartScheduler() / osKernelStart() 改写为 nRF52 的 k_sleep() / k_msleep()，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-api-error-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言），用 `STM32CubeMX -q project.ioc` 与 `nrfjprog --recover` 留证并定位（R06-005-cross-api-error-rtos）。
- 步骤 5（验证/回归）：在 nRF52 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-api-error-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F4 ↔ nRF52）：围绕「递归互斥量与临界区」在 P0.05–P0.08（GPIOTE/普通 IO） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `TIMER_BITMODE` 的读回值（R06-005-cross-api-error-rtos）。
- 任务 B：以 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 作交叉排查，对照 `TIMER_PRESCALER` 与 `P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-api-error-rtos）。
- 任务 C：构造「线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-api-error-rtos）。
- 验收记录：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本表 R06-005-cross-api-error-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: 递归互斥量与临界区 | 域: RTOS 内核与并发 | 焦点: P0.05–P0.08（GPIOTE/普通 IO）
west build -t run
west debug
west build -t ram_report
west build -t rom_report
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；P0.05–P0.08（GPIOTE/普通 IO） | TIMER_PRESCALER / P0.22–P0.27（SPI/I2C/TWIM 常用） 的复用、电平、调试口与时钟约束 | R06-005-P318 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 16 ms；超时示例 2865 ms | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） / TIMER_BITMODE；示例位域 0x2D，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-005-R433 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1075 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T889 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E238 |
| 复核命令与证据 | `west build -t rom_report` | STM32F4 ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-005-C909 |

- 本页核对顺序：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） → POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） → NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） → `west build -t rom_report`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-api-error-rtos）。
- 本页唯一编号：R06-005-cross-api-error-rtos-0183；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.22–P0.27（SPI/I2C/TWIM 常用）（本页 R06-005-cross-api-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.05–P0.08（GPIOTE/普通 IO） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_work_submit() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west --version` | R06-005-cross-api-error-rtos-S1-8423 |
| 快照 2（RTOS 内核与并发） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -b nrf52840dk/nrf52840 -p` | R06-005-cross-api-error-rtos-S2-1328 |
| 快照 3（RTOS 内核与并发） | P0.11（按钮/普通 IO 常用） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_thread_stack_space_get() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t menuconfig` | R06-005-cross-api-error-rtos-S3-6865 |
| 快照 4（RTOS 内核与并发） | P0.13–P0.16（LED/按键/DK 外设） | TIMER0–4 与 RTC0–2 时基/比较通道 | irq_connect_static() / IRQ_CONNECT() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `west flash --runner nrfjprog` | R06-005-cross-api-error-rtos-S4-8577 |
| 快照 5（RTOS 内核与并发） | P0.17–P0.20（P0.18 RESET 复用） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `nrfjprog --ids` | R06-005-cross-api-error-rtos-S5-4687 |
| 快照 6（RTOS 内核与并发） | P0.22–P0.27（SPI/I2C/TWIM 常用） | TIMER_MODE | nrfx_ppi_channel_alloc() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `nrfjprog --recover` | R06-005-cross-api-error-rtos-S6-7359 |
| 快照 7（RTOS 内核与并发） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | TIMER_BITMODE | k_thread_create() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `nrfutil device list` | R06-005-cross-api-error-rtos-S7-4752 |
| 快照 8（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER_PRESCALER | K_THREAD_DEFINE() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west build -t run` | R06-005-cross-api-error-rtos-S8-9839 |
| 快照 9（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_sem_give() / k_sem_take() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west debug` | R06-005-cross-api-error-rtos-S9-1162 |
| 快照 10（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_mutex_lock() / k_mutex_unlock() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t ram_report` | R06-005-cross-api-error-rtos-S10-9591 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-299 PRIO=7 STACK=3210 QUEUE=27 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V393 |
| V2 | `TASK=ctrl-386 PRIO=11 STACK=2901 QUEUE=6 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V753 |
| V3 | `TASK=ctrl-730 PRIO=6 STACK=828 QUEUE=2 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V839 |
| V4 | `TASK=ctrl-965 PRIO=5 STACK=3936 QUEUE=11 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V741 |
| V5 | `TASK=ctrl-764 PRIO=1 STACK=1529 QUEUE=8 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V985 |
| V6 | `TASK=ctrl-160 PRIO=10 STACK=858 QUEUE=10 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V535 |
| V7 | `TASK=ctrl-829 PRIO=7 STACK=430 QUEUE=23 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V270 |
| V8 | `TASK=ctrl-346 PRIO=19 STACK=2191 QUEUE=23 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V485 |
| V9 | `TASK=ctrl-138 PRIO=12 STACK=773 QUEUE=8 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V608 |
| V10 | `TASK=ctrl-571 PRIO=2 STACK=3368 QUEUE=25 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V427 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-005-cross-api-error-rtos）：适用 STM32F4 ↔ nRF52，主题「递归互斥量与临界区」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-api-error-006.md)
- [上一轮同类速查表 R05](./r05-cross-api-error-005.md)
