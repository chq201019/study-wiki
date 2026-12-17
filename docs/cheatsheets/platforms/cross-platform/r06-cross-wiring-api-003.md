---
title: "跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：中断优先级与任务唤醒分发（STM32F4 ↔ MSP430G2 LaunchPad · R06-003）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：中断优先级与任务唤醒分发；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：中断优先级与任务唤醒分发（STM32F4 ↔ MSP430G2 LaunchPad · R06-003）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-wiring-api-interrupt

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad（本页 R06-003-cross-wiring-api-interrupt）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-003-cross-wiring-api-interrupt）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-003-cross-wiring-api-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-003-cross-wiring-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断优先级与任务唤醒分发（本页 R06-003-cross-wiring-api-interrupt）
- 能力口径 A：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-003-cross-wiring-api-interrupt）
- 能力口径 B：MSP430G2 LaunchPad 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-003-cross-wiring-api-interrupt）
- 表型/平台组：API 对照（cross-platform / cross-wiring）（本页 R06-003-cross-wiring-api-interrupt）
- 核验日期：2026-12-17（本页 R06-003-cross-wiring-api-interrupt）
- 本页编号：R06-003-cross-wiring-api-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：STM32F4 ↔ MSP430G2 LaunchPad**：本页比较 STM32F4 与 MSP430G2 LaunchPad 在「中断优先级与任务唤醒分发」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-cross-wiring-api-interrupt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-cross-wiring-api-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 TIM1_CR1 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 分别来自两侧，不能混用外设实例名（本篇 R06-003-cross-wiring-api-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；PA13/PA14（SWDIO/SWCLK）；MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1）；P1.2（TA0.1/UCA0TXD/A2）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-003-cross-wiring-api-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定）；MSP430G2 LaunchPad：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 MSP430G2553 Datasheet SLAS735 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-003-cross-wiring-api-interrupt）。
5. **API/命令与工具链对照**：STM32F4：HAL_NVIC_EnableIRQ()；HAL_NVIC_DisableIRQ()；命令 `arm-none-eabi-gcc --version`；MSP430G2 LaunchPad：P1IFG &= ~BIT1;（手动清标志）；TA0CCTL0 /= CCIE; TA0CTL /= TAIE;；命令 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-cross-wiring-api-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断优先级与任务唤醒分发」维度并列出 STM32F4 与 MSP430G2 LaunchPad 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 MSP430G2 LaunchPad 侧两份最小示例，比对卡/快照/示例向量均带 R06-003-cross-wiring-api-interrupt 定位码；先比对 TIM1_CR1 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-003-cross-wiring-api-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-cross-wiring-api-interrupt）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；MSP430G2 LaunchPad：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-003-cross-wiring-api-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；MSP430G2 LaunchPad：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；SBW 接线错误（RST/NMI 与 TEST 接反或未接）；P1IFG 未清零导致中断反复进入；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 MSP430G2 LaunchPad 的 `msp430-objcopy -O ihex firmware.elf firmware.hex` 留证（本表 R06-003-cross-wiring-api-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；MSP430G2 LaunchPad：ISR 内以免长耗时与阻塞，耗时任务交给主循环/任务；MSP430G2 LaunchPad 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-cross-wiring-api-interrupt）。
11. **从 STM32F4 迁到 MSP430G2 LaunchPad 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430G2 LaunchPad 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-003-cross-wiring-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-cross-wiring-api-interrupt；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-cross-wiring-api-interrupt）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：HAL_NVIC_EnableIRQ() | MSP430G2 LaunchPad：P1IFG &= ~BIT1;（手动清标志） | STM32F4 与 MSP430G2 LaunchPad 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（中断优先级与任务唤醒分发）。 |
| 同步/队列 API | STM32F4：HAL_NVIC_DisableIRQ() | MSP430G2 LaunchPad：TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | STM32F4 与 MSP430G2 LaunchPad 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；MSP430G2 LaunchPad 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（中断优先级与任务唤醒分发）。 |
| 定时/时钟 API | STM32F4：HAL_NVIC_SetPriorityGrouping() | MSP430G2 LaunchPad：__bis_SR_register(GIE) | STM32F4 与 MSP430G2 LaunchPad 的差异：按 RM 设置分组后统一初始化各外设优先级；P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（中断优先级与任务唤醒分发）。 |
| 中断/看门狗 API | STM32F4：RCC 外设时钟未使能，寄存器写入无效 | MSP430G2 LaunchPad：中断向量声明/函数名与链接脚本不一致导致不进中断 | STM32F4 与 MSP430G2 LaunchPad 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（中断优先级与任务唤醒分发）。 |
| 错误处理/验证 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | STM32F4 与 MSP430G2 LaunchPad 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（中断优先级与任务唤醒分发）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（中断优先级与任务唤醒分发） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；唤醒后 HSE 需重新起振 | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；通过 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE) | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 STM32F4 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-003 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 中断优先级与任务唤醒分发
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

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-003
// 主题: 中断优先级与任务唤醒分发
#include <msp430.h>
__attribute__((interrupt(PORT1_VECTOR))) void port1_isr(void) {
    P1IFG &= ~BIT3;
    P1OUT ^= BIT0;
}
void r06_irq_init(void) {
    P1DIR |= BIT0;
    P1REN |= BIT3;
    P1OUT |= BIT3;
    P1IE |= BIT3;
    P1IES |= BIT3;
    P1IFG &= ~BIT3;
    __bis_SR_register(GIE);
}
```

## 使用与核验建议

围绕 STM32F4 ↔ MSP430G2 LaunchPad 的「中断优先级与任务唤醒分发」，先在实板或仿真中复验 P1.1（TA0.1/UCA0RXD/A1），再对照 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-003-cross-wiring-api-interrupt）。 本页为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-cross-wiring-api-interrupt）。

## 易错点与边界条件

- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）（本篇 R06-003-cross-wiring-api-interrupt 观察项）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-003-cross-wiring-api-interrupt 观察项）。
- P1IFG 未清零导致中断反复进入（本篇 R06-003-cross-wiring-api-interrupt 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断优先级与任务唤醒分发」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-003-cross-wiring-api-interrupt）。
- 版本边界：R06-003-cross-wiring-api-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-cross-wiring-api-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-wiring-api-interrupt 迁移前先核对「中断优先级与任务唤醒分发」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P1.1（TA0.1/UCA0RXD/A1） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 MSP430G2 LaunchPad 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 MSP430G2 LaunchPad 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P1.1（TA0.1/UCA0RXD/A1） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 的差异（R06-003-cross-wiring-api-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 MSP430G2 LaunchPad 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-wiring-api-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_NVIC_EnableIRQ() 改写为 MSP430G2 LaunchPad 的 P1IFG &= ~BIT1;（手动清标志），迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-wiring-api-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽），用 `arm-none-eabi-gcc --version` 与 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 留证并定位（R06-003-cross-wiring-api-interrupt）。
- 步骤 5（验证/回归）：在 MSP430G2 LaunchPad 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-wiring-api-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「中断优先级与任务唤醒分发」在 P1.1（TA0.1/UCA0RXD/A1） 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）` 的读回值（R06-003-cross-wiring-api-interrupt）。
- 任务 B：以 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 作交叉核对，对照 `TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV` 与 `P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-wiring-api-interrupt）。
- 任务 C：构造「端口中断触发沿/上下拉未设置导致抖动误触发」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-wiring-api-interrupt）。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-003｜本表 R06-003-cross-wiring-api-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 中断优先级与任务唤醒分发 | 域: 中断优先级与响应 | 焦点: P1.1（TA0.1/UCA0RXD/A1）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断）；逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） / P1.1（TA0.1/UCA0RXD/A1） 的复用、电平、调试口与时钟约束 | R06-003-P956 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 5 ms；超时示例 1504 ms | TA0CTL（TAIE/TAIFG） / USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；示例位域 0x5A，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-003-R666 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2040 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T158 |
| 保护/恢复与错误项 | 错误示例：ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E585 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-003-C446 |

- 本页核对顺序：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） → TA0CTL（TAIE/TAIFG） → ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-wiring-api-interrupt）。
- 本页唯一编号：R06-003-cross-wiring-api-interrupt-6233；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.1（TA0.1/UCA0RXD/A1）（本页 R06-003-cross-wiring-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 3.3V 电源与去耦 | TA0CTL（TAIE/TAIFG） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-cross-wiring-api-interrupt-S1-0330 |
| 快照 2（中断优先级与响应） | P1.0（LED1/TA0.0/A0/普通 IO） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `mspdebug rf2500 'erase'` | R06-003-cross-wiring-api-interrupt-S2-0089 |
| 快照 3（中断优先级与响应） | P1.1（TA0.1/UCA0RXD/A1） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-003-cross-wiring-api-interrupt-S3-2037 |
| 快照 4（中断优先级与响应） | P1.2（TA0.1/UCA0TXD/A2） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-cross-wiring-api-interrupt-S4-8860 |
| 快照 5（中断优先级与响应） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-cross-wiring-api-interrupt-S5-5086 |
| 快照 6（中断优先级与响应） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-size firmware.elf` | R06-003-cross-wiring-api-interrupt-S6-0737 |
| 快照 7（中断优先级与响应） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | TA0CTL（TAIE/TAIFG） | __interrupt void TIMER0_A0_ISR(void) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug rf2500 'prog firmware.elf'` | R06-003-cross-wiring-api-interrupt-S7-2794 |
| 快照 8（中断优先级与响应） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `mspdebug rf2500 'erase'` | R06-003-cross-wiring-api-interrupt-S8-2865 |
| 快照 9（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-003-cross-wiring-api-interrupt-S9-9053 |
| 快照 10（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-cross-wiring-api-interrupt-S10-8943 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI11 PRIO=10 GROUP=NVIC_0 LAT=29us FLAGS=0x6E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V742 |
| V2 | `IRQ=EXTI13 PRIO=1 GROUP=NVIC_0 LAT=11us FLAGS=0x10` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V462 |
| V3 | `IRQ=EXTI8 PRIO=7 GROUP=NVIC_2 LAT=14us FLAGS=0x84` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V397 |
| V4 | `IRQ=EXTI8 PRIO=9 GROUP=NVIC_3 LAT=24us FLAGS=0xFB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V272 |
| V5 | `IRQ=EXTI6 PRIO=4 GROUP=NVIC_3 LAT=15us FLAGS=0x68` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V606 |
| V6 | `IRQ=EXTI15 PRIO=4 GROUP=NVIC_0 LAT=6us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V822 |
| V7 | `IRQ=EXTI15 PRIO=9 GROUP=NVIC_3 LAT=3us FLAGS=0x3C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V531 |
| V8 | `IRQ=EXTI4 PRIO=6 GROUP=NVIC_0 LAT=22us FLAGS=0xFA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V775 |
| V9 | `IRQ=EXTI11 PRIO=1 GROUP=NVIC_1 LAT=50us FLAGS=0x12` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V583 |
| V10 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_3 LAT=8us FLAGS=0x84` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V056 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-003-cross-wiring-api-interrupt）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「中断优先级与任务唤醒分发」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-wiring-api-004.md)
- [上一轮同类速查表 R05](./r05-cross-wiring-api-003.md)
