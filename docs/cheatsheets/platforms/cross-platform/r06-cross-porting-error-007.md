---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：多核中断分发与亲和（STM32F4 ↔ RP2350 · R06-007）"
description: "STM32F4 ↔ RP2350 错误码速查表：多核中断分发与亲和；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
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
sheet_type: "错误码"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2350 (Raspberry Pi Pico 2) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：多核中断分发与亲和（STM32F4 ↔ RP2350 · R06-007）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-porting-error-interrupt

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350（本页 R06-007-cross-porting-error-interrupt）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-007-cross-porting-error-interrupt）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-007-cross-porting-error-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-007-cross-porting-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：多核中断分发与亲和（本页 R06-007-cross-porting-error-interrupt）
- 能力口径 A：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-007-cross-porting-error-interrupt）
- 能力口径 B：RP2350 的 中断优先级与响应 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-007-cross-porting-error-interrupt）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R06-007-cross-porting-error-interrupt）
- 核验日期：2026-12-17（本页 R06-007-cross-porting-error-interrupt）
- 本页编号：R06-007-cross-porting-error-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：STM32F4 ↔ RP2350**：本页比较 STM32F4 与 RP2350 在「多核中断分发与亲和」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-007-cross-porting-error-interrupt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-007-cross-porting-error-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需查验相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 irq_set_exclusive_handler() 分别来自两侧，不能混用外设实例名（本表 R06-007-cross-porting-error-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；PA13/PA14（SWDIO/SWCLK）；RP2350：GPIO6–GPIO9（SPI0）；GPIO10–GPIO13（SPI1/HSTX 复用）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-007-cross-porting-error-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：SysTick->CTRL（异常处理与节拍中断）；SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；RP2350：TIMER->INTR / INTE / INTF（alarm 中断）；PWM->INTR（PWM 计数回绕中断）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-007-cross-porting-error-interrupt）。
5. **API/命令与工具链对照**：STM32F4：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；xQueueSendFromISR() / portYIELD_FROM_ISR()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；RP2350：irq_set_enabled() / irq_set_priority()；irq_set_exclusive_handler()；命令 `picotool load -x build/blink.uf2`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-007-cross-porting-error-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「多核中断分发与亲和」维度并列出 STM32F4 与 RP2350 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 RP2350 侧两份最小示例，复核卡/快照/示例向量均带 R06-007-cross-porting-error-interrupt 定位码；实板复验重点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 irq_set_exclusive_handler() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-007-cross-porting-error-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-007-cross-porting-error-interrupt）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；RP2350：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-007-cross-porting-error-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F4：RCC 外设时钟未使能，寄存器写入无效；中断反复进入（EXTI->PR 或外设状态标志未清）；ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；RP2350：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突；GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效；RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 RP2350 的 `picotool reboot -u` 留证（本篇 R06-007-cross-porting-error-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包含 FromISR）；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；RP2350：GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；FreeRTOS 下 ISR 务必采用 FromISR API，GPIO 中断在回调内清状态；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-porting-error-interrupt）。
11. **从 STM32F4 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2350 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-007-cross-porting-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-cross-porting-error-interrupt；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-007-cross-porting-error-interrupt）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：RCC 外设时钟未使能，寄存器写入无效 | RP2350：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | STM32F4 与 RP2350 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多核中断分发与亲和）。 |
| 时钟/时基错误 | STM32F4：中断反复进入（EXTI->PR 或外设状态标志未清） | RP2350：GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | STM32F4 与 RP2350 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；FreeRTOS 下 ISR 必须使用 FromISR API，GPIO 中断在回调内清状态；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多核中断分发与亲和）。 |
| 栈/异常崩溃 | STM32F4：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | RP2350：RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | STM32F4 与 RP2350 的差异：按 RM 设置分组后统一初始化各外设优先级；SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多核中断分发与亲和）。 |
| 看门狗复位 | STM32F4：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | RP2350：hardware_alarm_claim: no free alarms（alarm_pool 用尽） | STM32F4 与 RP2350 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；RP2350 的 Arm Cortex-M33 构建按 NVIC 实现配置优先级，RISC-V 构建使用 PLIC/CLINT 语义；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多核中断分发与亲和）。 |
| 任务/调度错误 | STM32F4：共享中断/未使能 NVIC 导致回调不进 | RP2350：中断反复进入（未清 IO_BANK0 INTRx 状态） | STM32F4 与 RP2350 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多核中断分发与亲和）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（多核中断分发与亲和） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒 | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 STM32F4 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-007 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 多核中断分发与亲和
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-007
// 主题: 多核中断分发与亲和
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {
    (void)events;
    if (gpio == 15) {
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }
}
void r06_irq_init(void) {
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}
```

## 使用与核验建议

围绕 STM32F4 ↔ RP2350 的「多核中断分发与亲和」，先在实板或仿真中测试 GPIO4/GPIO5（I2C0），再对照 irq_set_exclusive_handler() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-007-cross-porting-error-interrupt）。 本页为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-cross-porting-error-interrupt）。

## 易错点与边界条件

- 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突（本篇 R06-007-cross-porting-error-interrupt 观察项）。
- GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效（本表 R06-007-cross-porting-error-interrupt 观察项）。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本篇 R06-007-cross-porting-error-interrupt 观察项）。
- 复现边界：R06-007 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-007-cross-porting-error-interrupt）。
- 版本边界：R06-007-cross-porting-error-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-007-cross-porting-error-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-porting-error-interrupt 迁移前先核对「多核中断分发与亲和」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO4/GPIO5（I2C0） 与 irq_set_exclusive_handler()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 RP2350 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 RP2350 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO4/GPIO5（I2C0） 与 irq_set_exclusive_handler() 的差异（R06-007-cross-porting-error-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 RP2350 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-porting-error-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 改写为 RP2350 的 irq_set_enabled() / irq_set_priority()，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-porting-error-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 RCC 外设时钟未使能，寄存器写入无效 与 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突，用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 `picotool load -x build/blink.uf2` 留证并定位（R06-007-cross-porting-error-interrupt）。
- 步骤 5（验证/回归）：在 RP2350 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-porting-error-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32F4 ↔ RP2350）：围绕「多核中断分发与亲和」在 GPIO4/GPIO5（I2C0） 上搭建最小复验，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并复核 `NVIC->ISER / IPR（使能与优先级）` 的读回值（R06-007-cross-porting-error-interrupt）。
- 任务 B：以 irq_set_exclusive_handler() 作交叉核对，对照 `TIMER->INTR / INTE / INTF（alarm 中断）` 与 `调试测试点：ISR 入口/出口翻转 GPIO 测延迟` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-porting-error-interrupt）。
- 任务 C：构造「ISR 中调用非 FromISR API 触发 configASSERT」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-porting-error-interrupt）。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-007｜本篇 R06-007-cross-porting-error-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: 多核中断分发与亲和 | 域: 中断优先级与响应 | 焦点: GPIO4/GPIO5（I2C0）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0/GPIO1（UART0/I2C0 复用）；GPIO4/GPIO5（I2C0） | TIMER->INTR / INTE / INTF（alarm 中断） / GPIO6–GPIO9（SPI0） 的复用、电平、调试口与时钟约束 | R06-007-P300 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 13 ms；超时示例 2079 ms | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS / NVIC->ISER / IPR（使能与优先级）；示例位域 0x26，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-007-R022 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 398 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T490 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（未清 IO_BANK0 INTRx 状态）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E112 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | STM32F4 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-007-C628 |

- 本页核对顺序：GPIO0/GPIO1（UART0/I2C0 复用） → IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS → 中断反复进入（未清 IO_BANK0 INTRx 状态） → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-porting-error-interrupt）。
- 本页唯一编号：R06-007-cross-porting-error-interrupt-0198；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO6–GPIO9（SPI0）（本页 R06-007-cross-porting-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO10–GPIO13（SPI1/HSTX 复用） | PWM->INTR（PWM 计数回绕中断） | portYIELD_FROM_ISR() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-007-cross-porting-error-interrupt-S1-6610 |
| 快照 2（中断优先级与响应） | GPIO14/GPIO15（UART1/I2C1/PWM） | PIO->IRQ（PIO 中断，按 PIO 实例） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-007-cross-porting-error-interrupt-S2-0853 |
| 快照 3（中断优先级与响应） | GPIO16–GPIO21（PWM/I2C/SPI 常用） | IO_IRQ_BANK0 | gpio_set_irq_enabled_with_callback() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-007-cross-porting-error-interrupt-S3-5390 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（普通 GPIO，边沿/电平触发） | IO_IRQ_BANK0_NS | gpio_set_irq_enabled() | GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调） | `picotool load -x build/blink.uf2` | R06-007-cross-porting-error-interrupt-S4-1176 |
| 快照 5（中断优先级与响应） | 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-007-cross-porting-error-interrupt-S5-3806 |
| 快照 6（中断优先级与响应） | SWD/USB 调试与日志（保留） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） | irq_set_enabled() / irq_set_priority() | 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-007-cross-porting-error-interrupt-S6-9953 |
| 快照 7（中断优先级与响应） | GPIO0/GPIO1（UART0/I2C0 复用） | NVIC->ISER / IPR（使能与优先级） | irq_set_exclusive_handler() | GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | R06-007-cross-porting-error-interrupt-S7-8382 |
| 快照 8（中断优先级与响应） | GPIO2/GPIO3（I2C1/UART0） | TIMER->INTR / INTE / INTF（alarm 中断） | xQueueSendFromISR() / vTaskNotifyGiveFromISR() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-007-cross-porting-error-interrupt-S8-1797 |
| 快照 9（中断优先级与响应） | GPIO4/GPIO5（I2C0） | PWM->INTR（PWM 计数回绕中断） | portYIELD_FROM_ISR() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-007-cross-porting-error-interrupt-S9-4237 |
| 快照 10（中断优先级与响应） | GPIO6–GPIO9（SPI0） | PIO->IRQ（PIO 中断，按 PIO 实例） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-007-cross-porting-error-interrupt-S10-2874 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI0 PRIO=4 GROUP=NVIC_3 LAT=11us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V693 |
| V2 | `IRQ=EXTI5 PRIO=10 GROUP=NVIC_0 LAT=44us FLAGS=0x9A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V217 |
| V3 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_1 LAT=23us FLAGS=0x02` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V613 |
| V4 | `IRQ=EXTI0 PRIO=6 GROUP=NVIC_0 LAT=39us FLAGS=0x38` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V936 |
| V5 | `IRQ=EXTI13 PRIO=11 GROUP=NVIC_0 LAT=15us FLAGS=0xBE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V334 |
| V6 | `IRQ=EXTI8 PRIO=13 GROUP=NVIC_0 LAT=16us FLAGS=0xCD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V311 |
| V7 | `IRQ=EXTI12 PRIO=7 GROUP=NVIC_1 LAT=18us FLAGS=0x44` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V648 |
| V8 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_3 LAT=46us FLAGS=0x60` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V241 |
| V9 | `IRQ=EXTI13 PRIO=12 GROUP=NVIC_3 LAT=11us FLAGS=0xDF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V456 |
| V10 | `IRQ=EXTI15 PRIO=14 GROUP=NVIC_0 LAT=11us FLAGS=0x54` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V823 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-007-cross-porting-error-interrupt）：适用 STM32F4 ↔ RP2350，主题「多核中断分发与亲和」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-porting-error-008.md)
- [上一轮同类速查表 R05](./r05-cross-porting-error-007.md)
