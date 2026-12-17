---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外部中断映射与触发沿（R06-005）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：外部中断映射与触发沿；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外部中断映射与触发沿（R06-005）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-porting-porting-interrupt

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R06-005-cross-porting-porting-interrupt）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-005-cross-porting-porting-interrupt）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-005-cross-porting-porting-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-005-cross-porting-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：外部中断映射与触发沿（本页 R06-005-cross-porting-porting-interrupt）
- 能力口径 A：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-005-cross-porting-porting-interrupt）
- 能力口径 B：MSP430G2 LaunchPad 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-005-cross-porting-porting-interrupt）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R06-005-cross-porting-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-005-cross-porting-porting-interrupt）
- 本页编号：R06-005-cross-porting-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 STM32F1 与 MSP430G2 LaunchPad 在「外部中断映射与触发沿」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-cross-porting-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-cross-porting-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 运用） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-005-cross-porting-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；MSP430G2 LaunchPad：3.3V 电源与去耦；P1.0（LED1/TA0.0/A0/普通 IO）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-005-cross-porting-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 运用）；TIM1_CR1；MSP430G2 LaunchPad：USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本表 R06-005-cross-porting-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F1：HAL_NVIC_ClearPendingIRQ()；HAL_NVIC_SetPriority()；命令 `echo verify`；MSP430G2 LaunchPad：__interrupt void TIMER0_A0_ISR(void)；P1IFG &= ~BIT1;（手动清标志）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-005-cross-porting-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F1：按 RM 设置分组后统一初始化各外设优先级；MSP430G2 LaunchPad：MSP430G2 LaunchPad 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-005-cross-porting-porting-interrupt 定位码；先按 评审与测试时重点看 PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 运用） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-005-cross-porting-porting-interrupt）。
7. **五类主题跨平台迁移交叉查验**：除本域 中断优先级与响应（中断优先级）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-005-cross-porting-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；MSP430G2 LaunchPad：USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-cross-porting-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F1：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；MSP430G2 LaunchPad：端口中断触发沿/上下拉未设定导致抖动误触发；mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；SBW 接线错误（RST/NMI 与 TEST 接反或未接）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-005-cross-porting-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；MSP430G2 LaunchPad：P1/P2 端口共享向量，务必在 ISR 中按 P1IFG/P2IFG 判断并清除相应位（P1IV/P2IV 可自动优先级编码）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-005-cross-porting-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本表 R06-005-cross-porting-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-porting-porting-interrupt；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-005-cross-porting-porting-interrupt）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | MSP430G2 LaunchPad：3.3V 电源与去耦 | STM32F1 与 MSP430G2 LaunchPad 的差异：按 RM 设置分组后统一初始化各外设优先级；MSP430G2 LaunchPad 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（外部中断映射与触发沿）。 |
| 控制器/寄存器 | STM32F1：TIM1_CR1 | MSP430G2 LaunchPad：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | STM32F1 与 MSP430G2 LaunchPad 的差异：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（外部中断映射与触发沿）。 |
| API/命令 | STM32F1：HAL_NVIC_EnableIRQ() | MSP430G2 LaunchPad：TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | STM32F1 与 MSP430G2 LaunchPad 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（外部中断映射与触发沿）。 |
| 错误/日志 | STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | MSP430G2 LaunchPad：P1IFG 未清零导致中断反复进入 | STM32F1 与 MSP430G2 LaunchPad 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（外部中断映射与触发沿）。 |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | STM32F1 与 MSP430G2 LaunchPad 的差异：按 RM 设置分组后统一初始化各外设优先级；ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（外部中断映射与触发沿）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（外部中断映射与触发沿） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；中断优先级固定（高向量优先） | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时 | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 STM32F1 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-005 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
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

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-005
// 主题: 外部中断映射与触发沿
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

处理 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「外部中断映射与触发沿」时，把 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） 作为入口、mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-005-cross-porting-porting-interrupt）。 本页给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-porting-porting-interrupt）。

## 易错点与边界条件

- 端口中断触发沿/上下拉未设定导致抖动误触发（本篇 R06-005-cross-porting-porting-interrupt 观察项）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）（本表 R06-005-cross-porting-porting-interrupt 观察项）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-005-cross-porting-porting-interrupt 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-005-cross-porting-porting-interrupt）。
- 版本边界：R06-005-cross-porting-porting-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-porting-porting-interrupt）。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 的目标接口差异（R06-005-cross-porting-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） 改写为目标侧 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-cross-porting-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_NVIC_ClearPendingIRQ() 改写为目标侧 __interrupt void TIMER0_A0_ISR(void)，重写任务/队列/信号量/定时器/中断/看门狗与 端口中断触发沿/上下拉未配置导致抖动误触发 的错误恢复（R06-005-cross-porting-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-cross-porting-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-005-cross-porting-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「外部中断映射与触发沿」在 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并比对 `P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）` 的读回值（R06-005-cross-porting-porting-interrupt）。
- 任务 B：以 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 作交叉排查，对照 `SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）` 与 `P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-porting-porting-interrupt）。
- 任务 C：构造「在 LPM3 下运用 SMCLK 驱动定时器导致中断不来」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-porting-porting-interrupt）。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-005｜本篇 R06-005-cross-porting-porting-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 外部中断映射与触发沿 | 域: 中断优先级与响应 | 焦点: USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） / 3.3V 电源与去耦 的复用、电平、调试口与时钟约束 | R06-005-P456 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 10 ms；超时示例 503 ms | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV / WDTCTL（WDTIE/WDTIFG，间隔模式中断）；示例位域 0x17，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-005-R741 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1129 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T723 |
| 保护/恢复与错误项 | 错误示例：中断向量声明/函数名与链接脚本不一致导致不进中断；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E133 |
| 复核命令与证据 | `msp430-size firmware.elf` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-005-C773 |

- 本页核对顺序：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） → TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV → 中断向量声明/函数名与链接脚本不一致导致不进中断 → `msp430-size firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-porting-porting-interrupt）。
- 本页唯一编号：R06-005-cross-porting-porting-interrupt-8406；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3.3V 电源与去耦（本页 R06-005-cross-porting-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __interrupt void TIMER0_A0_ISR(void) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-size firmware.elf` | R06-005-cross-porting-porting-interrupt-S1-4037 |
| 快照 2（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | TA0CTL（TAIE/TAIFG） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `mspdebug rf2500 'prog firmware.elf'` | R06-005-cross-porting-porting-interrupt-S2-4912 |
| 快照 3（中断优先级与响应） | 3.3V 电源与去耦 | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `mspdebug rf2500 'erase'` | R06-005-cross-porting-porting-interrupt-S3-8793 |
| 快照 4（中断优先级与响应） | P1.0（LED1/TA0.0/A0/普通 IO） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-005-cross-porting-porting-interrupt-S4-5299 |
| 快照 5（中断优先级与响应） | P1.1（TA0.1/UCA0RXD/A1） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-005-cross-porting-porting-interrupt-S5-6000 |
| 快照 6（中断优先级与响应） | P1.2（TA0.1/UCA0TXD/A2） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-cross-porting-porting-interrupt-S6-2809 |
| 快照 7（中断优先级与响应） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-size firmware.elf` | R06-005-cross-porting-porting-interrupt-S7-6033 |
| 快照 8（中断优先级与响应） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | TA0CTL（TAIE/TAIFG） | __interrupt void TIMER0_A0_ISR(void) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug rf2500 'prog firmware.elf'` | R06-005-cross-porting-porting-interrupt-S8-9880 |
| 快照 9（中断优先级与响应） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `mspdebug rf2500 'erase'` | R06-005-cross-porting-porting-interrupt-S9-0301 |
| 快照 10（中断优先级与响应） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-005-cross-porting-porting-interrupt-S10-3873 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=11 GROUP=NVIC_3 LAT=29us FLAGS=0xFC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V380 |
| V2 | `IRQ=EXTI12 PRIO=14 GROUP=NVIC_0 LAT=10us FLAGS=0x72` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V791 |
| V3 | `IRQ=EXTI7 PRIO=7 GROUP=NVIC_1 LAT=21us FLAGS=0x66` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V994 |
| V4 | `IRQ=EXTI8 PRIO=10 GROUP=NVIC_2 LAT=14us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V965 |
| V5 | `IRQ=EXTI13 PRIO=5 GROUP=NVIC_1 LAT=39us FLAGS=0x1C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V336 |
| V6 | `IRQ=EXTI14 PRIO=10 GROUP=NVIC_0 LAT=17us FLAGS=0xE6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V589 |
| V7 | `IRQ=EXTI9 PRIO=5 GROUP=NVIC_2 LAT=47us FLAGS=0xC6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V384 |
| V8 | `IRQ=EXTI8 PRIO=3 GROUP=NVIC_0 LAT=24us FLAGS=0xAA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V501 |
| V9 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_1 LAT=40us FLAGS=0xA2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V572 |
| V10 | `IRQ=EXTI12 PRIO=14 GROUP=NVIC_1 LAT=31us FLAGS=0x7D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V719 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-005-cross-porting-porting-interrupt）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「外部中断映射与触发沿」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-porting-porting-006.md)
- [上一轮同类速查表 R05](./r05-cross-porting-porting-005.md)
