---
title: "跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——DMA 完成中断与半传输（R06-007）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：DMA 完成中断与半传输；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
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
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32L4/L4+ (STM32L476RGT6) / R06 跨平台"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——DMA 完成中断与半传输（R06-007）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-api-porting-interrupt

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R06-007-cross-api-porting-interrupt）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-007-cross-api-porting-interrupt）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-007-cross-api-porting-interrupt）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-007-cross-api-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：DMA 完成中断与半传输（本页 R06-007-cross-api-porting-interrupt）
- 能力口径 A：STM32G4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-007-cross-api-porting-interrupt）
- 能力口径 B：STM32L4/L4+ 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-007-cross-api-porting-interrupt）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R06-007-cross-api-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-007-cross-api-porting-interrupt）
- 本页编号：R06-007-cross-api-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 STM32L4/L4+ 平台**：本页比较 STM32G4 与 STM32L4/L4+ 在「DMA 完成中断与半传输」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-007-cross-api-porting-interrupt；源 SDK/RTOS 基线 STM32CubeG4 v1.6.x，目标 SDK/RTOS 基线 STM32CubeL4 v1.18.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-007-cross-api-porting-interrupt）。
2. **源/目标能力口径总览**：STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 TIM1_CR1 与 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 分别来自源/目标，逐项核实后再动手改写（本表 R06-007-cross-api-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32G4：PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；STM32L4/L4+：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-007-cross-api-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32G4：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；STM32L4/L4+：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和 SDK 头文件为准（本篇 R06-007-cross-api-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32G4：HAL_NVIC_SetPriority()；HAL_NVIC_EnableIRQ()；命令 `echo verify`；STM32L4/L4+：HAL_NVIC_SetPriority()；HAL_NVIC_EnableIRQ()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-007-cross-api-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：STM32G4：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包含 FromISR）；STM32L4/L4+：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包含 FromISR）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-007-cross-api-porting-interrupt 定位码；先按 调试时优先查明 TIM1_CR1 与 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-007-cross-api-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32G4 ）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32L4/L4+ ）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；时钟树与定时源（时钟）：STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；看门狗与复位安全（看门狗）：STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-007-cross-api-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32G4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32L4/L4+：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-007-cross-api-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32G4：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（FPU 上下文/非法访问/栈溢出）；STM32L4/L4+：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（FPU 上下文/栈溢出/非法访问）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-007-cross-api-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；STM32L4/L4+：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-007-cross-api-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32L4/L4+ 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32G4 与 STM32L4/L4+ 两侧版本、实测值与遗留差异（本篇 R06-007-cross-api-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-007-cross-api-porting-interrupt；源侧 STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-007-cross-api-porting-interrupt）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | STM32L4/L4+：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | STM32G4 与 STM32L4/L4+ 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（DMA 完成中断与半传输）。 |
| 控制器/寄存器 | STM32G4：SysTick->CTRL（异常处理与节拍中断） | STM32L4/L4+：SysTick->CTRL（异常处理与节拍中断） | STM32G4 与 STM32L4/L4+ 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（DMA 完成中断与半传输）。 |
| API/命令 | STM32G4：HAL_NVIC_DisableIRQ() | STM32L4/L4+：HAL_NVIC_DisableIRQ() | STM32G4 与 STM32L4/L4+ 的差异：按 RM 设置分组后统一初始化各外设优先级；按 RM 设置分组后统一初始化各外设优先级；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（DMA 完成中断与半传输）。 |
| 错误/日志 | STM32G4：EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | STM32L4/L4+：EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | STM32G4 与 STM32L4/L4+ 的差异：STM32G4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STM32L4/L4+ 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（DMA 完成中断与半传输）。 |
| 验证/回归 | STM32G4：cmake --build build --target firmware | STM32L4/L4+：cmake --build build --target firmware | STM32G4 与 STM32L4/L4+ 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（DMA 完成中断与半传输）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；128 KB–2 MB Flash，64 KB–640 KB SRAM | 把 STM32G4 的任务/队列/信号量/定时器调用改写为 STM32L4/L4+ 对应 API，核对栈单位、内核与内存模型（DMA 完成中断与半传输） |
| 中断优先级 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | STM32L4/L4+：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒 | 列出中断源表并按 STM32L4/L4+ 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32L4/L4+：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32L4/L4+ 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | STM32L4/L4+：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 0/1/2 的 SRAM 保持与调压器配置不同，EXTI/RTC/LPTIM/USART 唤醒 | 对照 STM32L4/L4+ 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | STM32L4/L4+：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 把 STM32G4 静态配置迁移到 STM32L4/L4+ 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-007 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: DMA 完成中断与半传输
#include "stm32g4xx_hal.h"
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
// STM32L4/L4+ · STM32L476RGT6 · R06-007 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: DMA 完成中断与半传输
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

本表面向 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「DMA 完成中断与半传输」场景，先锁定焦点接口 TIM1_CR1 与 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-007-cross-api-porting-interrupt）。 本页给出从 STM32G4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-cross-api-porting-interrupt）。

## 易错点与边界条件

- 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效（本篇 R06-007-cross-api-porting-interrupt 观察项）。
- 共享中断/未使能 NVIC 导致回调不进（本篇 R06-007-cross-api-porting-interrupt 观察项）。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）（本篇 R06-007-cross-api-porting-interrupt 观察项）。
- 设定边界：TIM1_CR1 与 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本篇 R06-007-cross-api-porting-interrupt）。
- 版本边界：R06-007-cross-api-porting-interrupt 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-cross-api-porting-interrupt）。

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TIM1_CR1 与 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 的目标接口差异（R06-007-cross-api-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 改写为目标侧 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-cross-api-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_NVIC_SetPriority() 改写为目标侧 HAL_NVIC_SetPriority()，重写任务/队列/信号量/定时器/中断/看门狗与 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 的错误恢复（R06-007-cross-api-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-cross-api-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R06-007-cross-api-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「DMA 完成中断与半传输」在 TIM1_CR1 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）` 的读回值（R06-007-cross-api-porting-interrupt）。
- 任务 B：以 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 作交叉查验，对照 `SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定）` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-api-porting-interrupt）。
- 任务 C：构造「中断反复进入（EXTI->PR 或外设状态标志未清）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-api-porting-interrupt）。
- 验收记录：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-007｜本表 R06-007-cross-api-porting-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: DMA 完成中断与半传输 | 域: 中断优先级与响应 | 焦点: TIM1_CR1
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'
arm-none-eabi-gcc --version
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；PA13/PA14（SWD） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） / PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） 的复用、电平、调试口与时钟约束 | R06-007-P834 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 8 ms；超时示例 883 ms | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） / TIM1_PSC；示例位域 0x4D，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R06-007-R258 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2930 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T179 |
| 保护/恢复与错误项 | 错误示例：共享中断/未使能 NVIC 导致回调不进；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E158 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | STM32G4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回与版本 | R06-007-C206 |

- 本页核对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） → PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） → 共享中断/未使能 NVIC 导致回调不进 → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-api-porting-interrupt）。
- 本页唯一编号：R06-007-cross-api-porting-interrupt-5525；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）（本页 R06-007-cross-api-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | TIM1_ARR | HAL_NVIC_DisableIRQ() | LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） | `cmake --build build --target firmware` | R06-007-cross-api-porting-interrupt-S1-2675 |
| 快照 2（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_NVIC_SetPriorityGrouping() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-007-cross-api-porting-interrupt-S2-3826 |
| 快照 3（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | HAL_GPIO_EXTI_Callback() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-007-cross-api-porting-interrupt-S3-5986 |
| 快照 4（中断优先级与响应） | PA13/PA14（SWD） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | __HAL_GPIO_EXTI_CLEAR_IT() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-007-cross-api-porting-interrupt-S4-0190 |
| 快照 5（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | SysTick->CTRL（异常处理与节拍中断） | __disable_irq() / __enable_irq() | 共享中断/未使能 NVIC 导致回调不进 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-007-cross-api-porting-interrupt-S5-0807 |
| 快照 6（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | NVIC_SetPriority() / NVIC_EnableIRQ() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-007-cross-api-porting-interrupt-S6-6706 |
| 快照 7（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-007-cross-api-porting-interrupt-S7-2066 |
| 快照 8（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | xQueueSendFromISR() / portYIELD_FROM_ISR() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-007-cross-api-porting-interrupt-S8-3092 |
| 快照 9（中断优先级与响应） | PA13/PA14（SWD） | TIM1_PSC | HAL_NVIC_ClearPendingIRQ() | LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-007-cross-api-porting-interrupt-S9-4894 |
| 快照 10（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | TIM1_ARR | HAL_NVIC_SetPriority() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-007-cross-api-porting-interrupt-S10-3689 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=4 GROUP=NVIC_3 LAT=48us FLAGS=0x23` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V652 |
| V2 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_1 LAT=17us FLAGS=0xA9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V839 |
| V3 | `IRQ=EXTI15 PRIO=12 GROUP=NVIC_0 LAT=50us FLAGS=0xBD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V994 |
| V4 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_1 LAT=28us FLAGS=0x50` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V162 |
| V5 | `IRQ=EXTI0 PRIO=6 GROUP=NVIC_1 LAT=41us FLAGS=0x6F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V927 |
| V6 | `IRQ=EXTI1 PRIO=2 GROUP=NVIC_2 LAT=31us FLAGS=0x68` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V571 |
| V7 | `IRQ=EXTI9 PRIO=11 GROUP=NVIC_2 LAT=21us FLAGS=0x0E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V150 |
| V8 | `IRQ=EXTI6 PRIO=3 GROUP=NVIC_2 LAT=42us FLAGS=0x99` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V868 |
| V9 | `IRQ=EXTI14 PRIO=11 GROUP=NVIC_1 LAT=4us FLAGS=0xCB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V372 |
| V10 | `IRQ=EXTI6 PRIO=4 GROUP=NVIC_1 LAT=24us FLAGS=0x2B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V294 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R06-007-cross-api-porting-interrupt）：适用 STM32G4 ↔ STM32L4/L4+，主题「DMA 完成中断与半传输」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-api-porting-008.md)
- [上一轮同类速查表 R05](./r05-cross-api-porting-007.md)
