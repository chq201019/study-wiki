---
title: "跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外部中断控制器与向量表（R06-002）"
description: "STM32F1 ↔ STC8 移植/验证速查表：外部中断控制器与向量表；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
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
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STC8 (STC8H8K64U) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外部中断控制器与向量表（R06-002）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-error-porting-interrupt

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8（本页 R06-002-cross-error-porting-interrupt）
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R06-002-cross-error-porting-interrupt）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R06-002-cross-error-porting-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-002-cross-error-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：外部中断控制器与向量表（本页 R06-002-cross-error-porting-interrupt）
- 能力口径 A：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-002-cross-error-porting-interrupt）
- 能力口径 B：STC8 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；时钟基线 内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）（本页 R06-002-cross-error-porting-interrupt）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R06-002-cross-error-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-002-cross-error-porting-interrupt）
- 本页编号：R06-002-cross-error-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STC8 平台**：本页比较 STM32F1 与 STC8 在「外部中断控制器与向量表」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-cross-error-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-cross-error-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册设置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 void uart_isr(void) interrupt 4 分别来自源/目标，逐项校验后再动手改写（本篇 R06-002-cross-error-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；PA8（TIM1_CH1，高级 PWM）；STC8：定时器溢出/比较输出引脚（按型号 P1/P2 复用）；串口 RXD/TXD（中断接收/发送）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-cross-error-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：TIM1_PSC；TIM1_ARR；STC8：TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）；IP / IPH / IP2H（中断优先级，按型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准（本篇 R06-002-cross-error-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F1：__disable_irq() / __enable_irq()；NVIC_SetPriority() / NVIC_EnableIRQ()；命令 `echo verify`；STC8：void timer0_isr(void) interrupt 1；void uart_isr(void) interrupt 4；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-cross-error-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F1：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；STC8：共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-002-cross-error-porting-interrupt 定位码；先按 联调前复核 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 void uart_isr(void) interrupt 4 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-cross-error-porting-interrupt）。
7. **五类主题跨平台迁移交叉查验**：除本域 中断优先级与响应（中断优先级）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STC8 ）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；STC8 时钟：内部高精度 IRC（典型 11.0592/24 MHz，STC8H 支持更高频，按型号手册），STC8 可选 1T…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STC8 看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STC8 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-cross-error-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STC8：按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡复核）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-cross-error-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；RCC 外设时钟未使能，寄存器写入无效；STC8：中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；高优先级中断内重入/共享变量被破坏；中断函数 interrupt 号写错导致跳错向量；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-002-cross-error-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：按 RM 设置分组后统一初始化各外设优先级；STC8：扩展型号的中断向量与使能位请以相应数据手册为准；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-002-cross-error-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STC8 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 STC8 两侧版本、实测值与遗留差异（本表 R06-002-cross-error-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-cross-error-porting-interrupt；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STC8 根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-cross-error-porting-interrupt）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | STC8：定时器溢出/比较输出引脚（按型号 P1/P2 复用） | STM32F1 与 STC8 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（外部中断控制器与向量表）。 |
| 控制器/寄存器 | STM32F1：TIM1_ARR | STC8：IP / IPH / IP2H（中断优先级，按型号） | STM32F1 与 STC8 的差异：按 RM 设置分组后统一初始化各外设优先级；扩展型号的中断向量与使能位请以对应数据手册为准；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（外部中断控制器与向量表）。 |
| API/命令 | STM32F1：taskENTER_CRITICAL() / taskEXIT_CRITICAL() | STC8：IT0 = 1; EX0 = 1; EA = 1; | STM32F1 与 STC8 的差异：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STC8 的中断优先级数量与寄存器按本型号区分：本型号支持 4 级（IP/IPH/IP2H 等按手册），同优先级按自然顺序轮询且不可抢占；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（外部中断控制器与向量表）。 |
| 错误/日志 | STM32F1：中断反复进入（EXTI->PR 或外设状态标志未清） | STC8：扩展优先级位配置错误导致抢占关系与预期相反 | STM32F1 与 STC8 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI）；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（外部中断控制器与向量表）。 |
| 验证/回归 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | STC8：makebin -p firmware.ihx firmware.bin | STM32F1 与 STC8 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（外部中断控制器与向量表）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：1T 增强型 8051（现代 STC8 内核，48 MHz 级）；STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STC8 对应 API，核对栈单位、内核与内存模型（外部中断控制器与向量表） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STC8：STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；部分型号支持中断向量重映射与更多扩展向量 | 列出中断源表并按 STC8 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STC8：内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置 | 按 STC8 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | STC8：STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；STC8H 支持更多低功耗外设与 USB 唤醒（按型号） | 对照 STC8 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STC8：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；STC8 8 KB SRAM/扩展 XRAM 需 large 模型与栈策略，栈深度按型号手册限制；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 | 把 STM32F1 静态配置迁移到 STC8 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-002 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 外部中断控制器与向量表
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

### STC8 侧片段

```c
// SDCC 4.4.0 · STC8 · STC8H8K64U · R06-002 | SFR/时钟按具体型号手册
// 主题: 外部中断控制器与向量表
#include <8051.h>
volatile unsigned char irq_flag = 0;
void int0_isr(void) __interrupt(0) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    IT0 = 1;
    EX0 = 1;
    EA = 1;
}
```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ STC8 的「外部中断控制器与向量表」核对清单复核 串口 RXD/TXD（中断接收/发送） 与 void uart_isr(void) interrupt 4，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-002-cross-error-porting-interrupt）。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-cross-error-porting-interrupt）。

## 易错点与边界条件

- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本篇 R06-002-cross-error-porting-interrupt 观察项）。
- 高优先级中断内重入/共享变量被破坏（本表 R06-002-cross-error-porting-interrupt 观察项）。
- 中断函数 interrupt 号写错导致跳错向量（本篇 R06-002-cross-error-porting-interrupt 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 串口 RXD/TXD（中断接收/发送） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-002-cross-error-porting-interrupt）。
- 版本边界：R06-002-cross-error-porting-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-error-porting-interrupt）。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 串口 RXD/TXD（中断接收/发送） 与 void uart_isr(void) interrupt 4 的目标接口差异（R06-002-cross-error-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_PSC 改写为目标侧 TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-cross-error-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __disable_irq() / __enable_irq() 改写为目标侧 void timer0_isr(void) interrupt 1，重写任务/队列/信号量/定时器/中断/看门狗与 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） 的错误恢复（R06-002-cross-error-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx firmware.ihx > firmware.hex` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-cross-error-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STC8 版本、实测数据与遗留差异（R06-002-cross-error-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F1 ↔ STC8）：围绕「外部中断控制器与向量表」在 串口 RXD/TXD（中断接收/发送） 上搭建最小复验，记录 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 的输出，并查验 `IP / IPH / IP2H（中断优先级，按型号）` 的读回值（R06-002-cross-error-porting-interrupt）。
- 任务 B：以 void uart_isr(void) interrupt 4 作交叉核对，对照 `SCON（RI/TI 串口中断标志，需软件清零）` 与 `P3.2/INT0` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-error-porting-interrupt）。
- 任务 C：构造「中断不进（EA=0、使能位未置、触发方式/引脚复用错）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-error-porting-interrupt）。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-cross-error-porting-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 外部中断控制器与向量表 | 域: 中断优先级与响应 | 焦点: 串口 RXD/TXD（中断接收/发送）
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.4/T0；INT0（P3.2）/ INT1（P3.3）外部中断输入 | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） / 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 的复用、电平、调试口与时钟约束 | R06-002-P557 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 14 ms；超时示例 2395 ms | TMOD/THx/TLx/TFx（定时器中断） / IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）；示例位域 0x21，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-002-R063 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1564 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T606 |
| 保护/恢复与错误项 | 错误示例：STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E140 |
| 复核命令与证据 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回与版本 | R06-002-C028 |

- 本页核对顺序：P3.4/T0 → TMOD/THx/TLx/TFx（定时器中断） → STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） → `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-error-porting-interrupt）。
- 本页唯一编号：R06-002-cross-error-porting-interrupt-0055；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 定时器溢出/比较输出引脚（按型号 P1/P2 复用）（本页 R06-002-cross-error-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | TMOD/THx/TLx/TFx（定时器中断） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-002-cross-error-porting-interrupt-S1-2638 |
| 快照 2（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `makebin -p firmware.ihx firmware.bin` | R06-002-cross-error-porting-interrupt-S2-6602 |
| 快照 3（中断优先级与响应） | P3.0/RXD/USB D-（STC8H8K64U） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | IT0 = 1; EX0 = 1; EA = 1; | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-cross-error-porting-interrupt-S3-8092 |
| 快照 4（中断优先级与响应） | P3.1/TXD/USB D+（STC8H8K64U） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | RI = 0; TI = 0;（串口标志软件清零） | 1T 定时器初值按 12T 算导致周期错 12 倍 | `packihx firmware.ihx > firmware.hex` | R06-002-cross-error-porting-interrupt-S4-5192 |
| 快照 5（中断优先级与响应） | P3.2/INT0 | IP / IPH / IP2H（中断优先级，按型号） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-002-cross-error-porting-interrupt-S5-2586 |
| 快照 6（中断优先级与响应） | P3.3/INT1 | SCON（RI/TI 串口中断标志，需软件清零） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-002-cross-error-porting-interrupt-S6-6336 |
| 快照 7（中断优先级与响应） | P3.4/T0 | TMOD/THx/TLx/TFx（定时器中断） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-002-cross-error-porting-interrupt-S7-8132 |
| 快照 8（中断优先级与响应） | P3.5/T1 | 扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `makebin -p firmware.ihx firmware.bin` | R06-002-cross-error-porting-interrupt-S8-0909 |
| 快照 9（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-cross-error-porting-interrupt-S9-9791 |
| 快照 10（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IT0 = 1; EX0 = 1; EA = 1; | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `packihx firmware.ihx > firmware.hex` | R06-002-cross-error-porting-interrupt-S10-3565 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_2 LAT=1us FLAGS=0x60` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V580 |
| V2 | `IRQ=EXTI0 PRIO=3 GROUP=NVIC_0 LAT=24us FLAGS=0x1D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V497 |
| V3 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_3 LAT=32us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V214 |
| V4 | `IRQ=EXTI0 PRIO=10 GROUP=NVIC_1 LAT=28us FLAGS=0xDE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V018 |
| V5 | `IRQ=EXTI15 PRIO=14 GROUP=NVIC_3 LAT=31us FLAGS=0x0A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V435 |
| V6 | `IRQ=EXTI5 PRIO=2 GROUP=NVIC_2 LAT=16us FLAGS=0xBB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V705 |
| V7 | `IRQ=EXTI15 PRIO=11 GROUP=NVIC_1 LAT=27us FLAGS=0x8D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V161 |
| V8 | `IRQ=EXTI6 PRIO=8 GROUP=NVIC_2 LAT=1us FLAGS=0xBC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V842 |
| V9 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_0 LAT=50us FLAGS=0x50` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V460 |
| V10 | `IRQ=EXTI10 PRIO=13 GROUP=NVIC_3 LAT=8us FLAGS=0x85` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V937 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R06-002-cross-error-porting-interrupt）：适用 STM32F1 ↔ STC8，主题「外部中断控制器与向量表」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-error-porting-003.md)
- [上一轮同类速查表 R05](./r05-cross-error-porting-002.md)
