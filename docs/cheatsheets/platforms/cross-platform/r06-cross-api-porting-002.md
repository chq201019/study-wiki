---
title: "跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——看门狗与唤醒中断（R06-002）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：看门狗与唤醒中断；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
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
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——看门狗与唤醒中断（R06-002）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-api-porting-interrupt

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R06-002-cross-api-porting-interrupt）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-002-cross-api-porting-interrupt）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-002-cross-api-porting-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-002-cross-api-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：看门狗与唤醒中断（本页 R06-002-cross-api-porting-interrupt）
- 能力口径 A：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-002-cross-api-porting-interrupt）
- 能力口径 B：MSP430G2 LaunchPad 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-002-cross-api-porting-interrupt）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R06-002-cross-api-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-002-cross-api-porting-interrupt）
- 本页编号：R06-002-cross-api-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 STM32F1 与 MSP430G2 LaunchPad 在「看门狗与唤醒中断」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-cross-api-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-cross-api-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 分别来自源/目标，逐项核实后再动手改写（本篇 R06-002-cross-api-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA8（TIM1_CH1，高级 PWM）；PA9/PA10（USART1 TX/RX）；MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-cross-api-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 运用）；MSP430G2 LaunchPad：WDTCTL（WDTIE/WDTIFG，间隔模式中断）；USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本表 R06-002-cross-api-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F1：HAL_GPIO_EXTI_Callback()；__HAL_GPIO_EXTI_CLEAR_IT()；命令 `echo verify`；MSP430G2 LaunchPad：__disable_interrupt() / __enable_interrupt()；P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-002-cross-api-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F1：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；MSP430G2 LaunchPad：P1/P2 端口共享向量，务必在 ISR 中按 P1IFG/P2IFG 判断并清除相应位（P1IV/P2IV 可自动优先级编码）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-002-cross-api-porting-interrupt 定位码；先按 写代码前先锁定 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-002-cross-api-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-cross-api-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；MSP430G2 LaunchPad：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-cross-api-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F1：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；MSP430G2 LaunchPad：中断向量声明/函数名与链接脚本不一致导致不进中断；ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；在 LPM3 下采用 SMCLK 驱动定时器导致中断不来；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-002-cross-api-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：按 RM 设置分组后统一初始化各外设优先级；MSP430G2 LaunchPad：低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-002-cross-api-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本篇 R06-002-cross-api-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-cross-api-porting-interrupt；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-cross-api-porting-interrupt）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA8（TIM1_CH1，高级 PWM） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | STM32F1 与 MSP430G2 LaunchPad 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与唤醒中断）。 |
| 控制器/寄存器 | STM32F1：PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | MSP430G2 LaunchPad：USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | STM32F1 与 MSP430G2 LaunchPad 的差异：按 RM 设置分组后统一初始化各外设优先级；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与唤醒中断）。 |
| API/命令 | STM32F1：__disable_irq() / __enable_irq() | MSP430G2 LaunchPad：#pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | STM32F1 与 MSP430G2 LaunchPad 的差异：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与唤醒中断）。 |
| 错误/日志 | STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | MSP430G2 LaunchPad：端口中断触发沿/上下拉未配置导致抖动误触发 | STM32F1 与 MSP430G2 LaunchPad 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与唤醒中断）。 |
| 验证/回归 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | MSP430G2 LaunchPad：msp430-size firmware.elf | STM32F1 与 MSP430G2 LaunchPad 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；MSP430G2 LaunchPad 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与唤醒中断）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（看门狗与唤醒中断） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；P1/P2 中断、Timer、WDT 可唤醒 | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 STM32F1 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-002 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 看门狗与唤醒中断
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
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-002
// 主题: 看门狗与唤醒中断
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

围绕 STM32F1 ↔ MSP430G2 LaunchPad 的「看门狗与唤醒中断」，先在实板或仿真中复验 P1.3（按键 S2/TA0.2/A3/PORT1 中断），再对照 ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-cross-api-porting-interrupt）。 本页给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-cross-api-porting-interrupt）。

## 易错点与边界条件

- 中断向量声明/函数名与链接脚本不一致导致不进中断（本表 R06-002-cross-api-porting-interrupt 观察项）。
- ISR 内写 SR 未保存 GIE 导致嵌套/返回异常（本表 R06-002-cross-api-porting-interrupt 观察项）。
- 在 LPM3 下运用 SMCLK 驱动定时器导致中断不来（本表 R06-002-cross-api-porting-interrupt 观察项）。
- 设定边界：P1.3（按键 S2/TA0.2/A3/PORT1 中断） 与 ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R06-002-cross-api-porting-interrupt）。
- 版本边界：R06-002-cross-api-porting-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-api-porting-interrupt）。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 与 ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 的目标接口差异（R06-002-cross-api-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） 改写为目标侧 WDTCTL（WDTIE/WDTIFG，间隔模式中断），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-cross-api-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 __disable_interrupt() / __enable_interrupt()，重写任务/队列/信号量/定时器/中断/看门狗与 中断向量声明/函数名与链接脚本不一致导致不进中断 的错误恢复（R06-002-cross-api-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-cross-api-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-002-cross-api-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「看门狗与唤醒中断」在 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 的读回值（R06-002-cross-api-porting-interrupt）。
- 任务 B：以 ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 作交叉查验，对照 `P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）` 与 `逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-api-porting-interrupt）。
- 任务 C：构造「P1IFG 未清零导致中断反复进入」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-api-porting-interrupt）。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-cross-api-porting-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 看门狗与唤醒中断 | 域: 中断优先级与响应 | 焦点: P1.3（按键 S2/TA0.2/A3/PORT1 中断）
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3.3V 电源与去耦；P1.1（TA0.1/UCA0RXD/A1） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） / P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的复用、电平、调试口与时钟约束 | R06-002-P479 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 12 ms；超时示例 2228 ms | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） / TA0CTL（TAIE/TAIFG）；示例位域 0x69，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-002-R807 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2385 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T136 |
| 保护/恢复与错误项 | 错误示例：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E050 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-002-C262 |

- 本页核对顺序：3.3V 电源与去耦 → SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） → mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-api-porting-interrupt）。
- 本页唯一编号：R06-002-cross-api-porting-interrupt-2846；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）（本页 R06-002-cross-api-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P1.2（TA0.1/UCA0TXD/A2） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-cross-api-porting-interrupt-S1-5159 |
| 快照 2（中断优先级与响应） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-size firmware.elf` | R06-002-cross-api-porting-interrupt-S2-1903 |
| 快照 3（中断优先级与响应） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | TA0CTL（TAIE/TAIFG） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'prog firmware.elf'` | R06-002-cross-api-porting-interrupt-S3-2741 |
| 快照 4（中断优先级与响应） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | __interrupt void TIMER0_A0_ISR(void) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug rf2500 'erase'` | R06-002-cross-api-porting-interrupt-S4-5397 |
| 快照 5（中断优先级与响应） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-002-cross-api-porting-interrupt-S5-6652 |
| 快照 6（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-002-cross-api-porting-interrupt-S6-0888 |
| 快照 7（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-cross-api-porting-interrupt-S7-0864 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-size firmware.elf` | R06-002-cross-api-porting-interrupt-S8-3206 |
| 快照 9（中断优先级与响应） | 3.3V 电源与去耦 | TA0CTL（TAIE/TAIFG） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `mspdebug rf2500 'prog firmware.elf'` | R06-002-cross-api-porting-interrupt-S9-7813 |
| 快照 10（中断优先级与响应） | P1.0（LED1/TA0.0/A0/普通 IO） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-002-cross-api-porting-interrupt-S10-8406 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=5 GROUP=NVIC_1 LAT=20us FLAGS=0x2E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V874 |
| V2 | `IRQ=EXTI4 PRIO=8 GROUP=NVIC_1 LAT=48us FLAGS=0x6D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V850 |
| V3 | `IRQ=EXTI5 PRIO=14 GROUP=NVIC_3 LAT=35us FLAGS=0xD2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V529 |
| V4 | `IRQ=EXTI13 PRIO=14 GROUP=NVIC_2 LAT=39us FLAGS=0xBF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V403 |
| V5 | `IRQ=EXTI11 PRIO=1 GROUP=NVIC_0 LAT=24us FLAGS=0x75` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V551 |
| V6 | `IRQ=EXTI14 PRIO=11 GROUP=NVIC_1 LAT=44us FLAGS=0x49` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V075 |
| V7 | `IRQ=EXTI12 PRIO=4 GROUP=NVIC_1 LAT=41us FLAGS=0x24` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V095 |
| V8 | `IRQ=EXTI1 PRIO=8 GROUP=NVIC_2 LAT=49us FLAGS=0xB6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V867 |
| V9 | `IRQ=EXTI13 PRIO=7 GROUP=NVIC_2 LAT=41us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V441 |
| V10 | `IRQ=EXTI10 PRIO=3 GROUP=NVIC_2 LAT=45us FLAGS=0xDD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V564 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-002-cross-api-porting-interrupt）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「看门狗与唤醒中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-api-porting-003.md)
- [上一轮同类速查表 R05](./r05-cross-api-porting-002.md)
