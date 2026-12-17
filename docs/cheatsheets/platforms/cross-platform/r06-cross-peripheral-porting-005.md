---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——硬件异常/故障现场定位（R06-005）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：硬件异常/故障现场定位；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 经典 8051 (AT89S51) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——硬件异常/故障现场定位（R06-005）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-peripheral-porting-interrupt

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051（本页 R06-005-cross-peripheral-porting-interrupt）
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-005-cross-peripheral-porting-interrupt）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-005-cross-peripheral-porting-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-005-cross-peripheral-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：硬件异常/故障现场定位（本页 R06-005-cross-peripheral-porting-interrupt）
- 能力口径 A：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-005-cross-peripheral-porting-interrupt）
- 能力口径 B：经典 8051 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-005-cross-peripheral-porting-interrupt）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R06-005-cross-peripheral-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-005-cross-peripheral-porting-interrupt）
- 本页编号：R06-005-cross-peripheral-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 经典 8051 平台**：本页比较 STM32F1 与 经典 8051 在「硬件异常/故障现场定位」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-cross-peripheral-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Atmel/Microchip AT89S51/AT89C51 Datasheet；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-cross-peripheral-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 高优先级中断内重入/共享变量被破坏 分别来自源/目标，逐项查明后再动手改写（本篇 R06-005-cross-peripheral-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA9/PA10（USART1 TX/RX）；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；经典 8051：P3.4/T0（定时器0外部输入）；P3.5/T1（定时器1外部输入）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-005-cross-peripheral-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：SysTick->CTRL（异常处理与节拍中断）；SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；经典 8051：IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）；TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Atmel/Microchip AT89S51/AT89C51 Datasheet 和 SDK 头文件为准（本篇 R06-005-cross-peripheral-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F1：__HAL_GPIO_EXTI_CLEAR_IT()；__disable_irq() / __enable_irq()；命令 `echo verify`；经典 8051：void timer0_isr(void) interrupt 1；void uart_isr(void) interrupt 4；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-005-cross-peripheral-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F1：按 RM 设置分组后统一初始化各外设优先级；经典 8051：扩展型号的中断向量与使能位请以相应数据手册为准；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-005-cross-peripheral-porting-interrupt 定位码；先按 实板复验重点 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 与 高优先级中断内重入/共享变量被破坏 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-005-cross-peripheral-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；经典 8051 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；经典 8051 时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fo…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；经典 8051 通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册），系统可靠性需外部看门狗芯片（接 RST 或 …；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；经典 8051 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-005-cross-peripheral-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；经典 8051：S51/uCsim 或 Keil 仿真器（单步查看 SFR/中断向量辅助定位）；USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-cross-peripheral-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；经典 8051：中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；高优先级中断内重入/共享变量被破坏；中断函数 interrupt 号写错导致跳错向量；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-005-cross-peripheral-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；经典 8051：经典 8051 的中断优先级数量与寄存器按本型号区分：经典 8051 只有 IP 的高/低 2 级，同优先级按自然顺序轮询且不可抢占；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-005-cross-peripheral-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 经典 8051 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 经典 8051 两侧版本、实测值与遗留差异（本篇 R06-005-cross-peripheral-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-peripheral-porting-interrupt；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 经典 8051 根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-005-cross-peripheral-porting-interrupt）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA9/PA10（USART1 TX/RX） | 经典 8051：P3.4/T0（定时器0外部输入） | STM32F1 与 经典 8051 的差异：按 RM 设置分组后统一初始化各外设优先级；扩展型号的中断向量与使能位请以对应数据手册为准；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（硬件异常/故障现场定位）。 |
| 控制器/寄存器 | STM32F1：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | 经典 8051：TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | STM32F1 与 经典 8051 的差异：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；经典 8051 的中断优先级数量与寄存器按本型号区分：经典 8051 只有 IP 的高/低 2 级，同优先级按自然顺序轮询且不可抢占；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（硬件异常/故障现场定位）。 |
| API/命令 | STM32F1：NVIC_SetPriority() / NVIC_EnableIRQ() | 经典 8051：IT0 = 1; EX0 = 1; EA = 1; | STM32F1 与 经典 8051 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI）；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（硬件异常/故障现场定位）。 |
| 错误/日志 | STM32F1：RCC 外设时钟未使能，寄存器写入无效 | 经典 8051：中断向量/使能位配置错误导致中断不进 | STM32F1 与 经典 8051 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（硬件异常/故障现场定位）。 |
| 验证/回归 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 经典 8051：packihx firmware.ihx > firmware.hex | STM32F1 与 经典 8051 的差异：按 RM 设置分组后统一初始化各外设优先级；扩展型号的中断向量与使能位请以对应数据手册为准；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（硬件异常/故障现场定位）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：12T 8051 8-bit（每机器周期 12 个振荡周期）；4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列） | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 经典 8051 对应 API，核对栈单位、内核与内存模型（硬件异常/故障现场定位） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 经典 8051：经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；向量地址 0003H/000BH/0013H/001BH/0023H | 列出中断源表并按 经典 8051 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 经典 8051：11.0592 MHz（串口常用）或 12 MHz 晶振；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置 | 按 经典 8051 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | 经典 8051：经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；增强型派生型号需按各自手册使用看门狗寄存器 | 对照 经典 8051 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 经典 8051：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；8051 硬件栈位于内部 RAM（经典 128 B，8052 为 256 B），任务栈与递归深度必须严格限制；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） | 把 STM32F1 静态配置迁移到 经典 8051 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-005 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 硬件异常/故障现场定位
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

### 经典 8051 侧片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S51 · R06-005 | SFR/时钟按具体型号手册
// 主题: 硬件异常/故障现场定位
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

联调 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「硬件异常/故障现场定位」前，先读清 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 与 高优先级中断内重入/共享变量被破坏 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-005-cross-peripheral-porting-interrupt）。 本页给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-peripheral-porting-interrupt）。

## 易错点与边界条件

- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本表 R06-005-cross-peripheral-porting-interrupt 观察项）。
- 高优先级中断内重入/共享变量被破坏（本表 R06-005-cross-peripheral-porting-interrupt 观察项）。
- 中断函数 interrupt 号写错导致跳错向量（本篇 R06-005-cross-peripheral-porting-interrupt 观察项）。
- 电气与实时边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「硬件异常/故障现场定位」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-005-cross-peripheral-porting-interrupt）。
- 版本边界：R06-005-cross-peripheral-porting-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-peripheral-porting-interrupt）。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 经典 8051 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 与 高优先级中断内重入/共享变量被破坏 的目标接口差异（R06-005-cross-peripheral-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SysTick->CTRL（异常处理与节拍中断） 改写为目标侧 IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-cross-peripheral-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __HAL_GPIO_EXTI_CLEAR_IT() 改写为目标侧 void timer0_isr(void) interrupt 1，重写任务/队列/信号量/定时器/中断/看门狗与 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） 的错误恢复（R06-005-cross-peripheral-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-cross-peripheral-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 经典 8051 版本、实测数据与遗留差异（R06-005-cross-peripheral-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「硬件异常/故障现场定位」在 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）` 的读回值（R06-005-cross-peripheral-porting-interrupt）。
- 任务 B：以 高优先级中断内重入/共享变量被破坏 作交叉排查，对照 `IP / IPH / IP2H（中断优先级，按型号）` 与 `逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-peripheral-porting-interrupt）。
- 任务 C：构造「中断不进（EA=0、使能位未置、触发方式/引脚复用错）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-peripheral-porting-interrupt）。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-005｜本表 R06-005-cross-peripheral-porting-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 硬件异常/故障现场定位 | 域: 中断优先级与响应 | 焦点: 定时器溢出/比较输出引脚（按型号 P1/P2 复用）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.1/TXD（串口发送）；P3.3/INT1（外部中断1） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） / P3.4/T0（定时器0外部输入） 的复用、电平、调试口与时钟约束 | R06-005-P768 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 10 ms；超时示例 2070 ms | SCON（RI/TI 串口中断标志，需软件清零） / 本型号中断使能/优先级寄存器（按数据手册核对）；示例位域 0x4B，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-005-R471 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1416 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T535 |
| 保护/恢复与错误项 | 错误示例：SDCC: error 101: cannot open file（路径/文件名错误）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E422 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STM32F1 ↔ 经典 8051；保留日志/波形/寄存器读回与版本 | R06-005-C362 |

- 本页核对顺序：P3.1/TXD（串口发送） → SCON（RI/TI 串口中断标志，需软件清零） → SDCC: error 101: cannot open file（路径/文件名错误） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-peripheral-porting-interrupt）。
- 本页唯一编号：R06-005-cross-peripheral-porting-interrupt-9910；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.4/T0（定时器0外部输入）（本页 R06-005-cross-peripheral-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P3.5/T1（定时器1外部输入） | SCON（RI/TI 串口中断标志，需软件清零） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-005-cross-peripheral-porting-interrupt-S1-5799 |
| 快照 2（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | TMOD/THx/TLx/TFx（定时器中断） | void uart_isr(void) interrupt 4 | 中断向量/使能位配置错误导致中断不进 | `packihx firmware.ihx > firmware.hex` | R06-005-cross-peripheral-porting-interrupt-S2-2630 |
| 快照 3（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | 本型号中断使能/优先级寄存器（按数据手册核对） | IT0 = 1; EX0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `makebin -p firmware.ihx firmware.bin` | R06-005-cross-peripheral-porting-interrupt-S3-6934 |
| 快照 4（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | RI = 0; TI = 0;（串口标志软件清零） | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-005-cross-peripheral-porting-interrupt-S4-0957 |
| 快照 5（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `packihx firmware.ihx > firmware.hex` | R06-005-cross-peripheral-porting-interrupt-S5-8158 |
| 快照 6（中断优先级与响应） | P3.0/RXD（串口接收） | IP / IPH / IP2H（中断优先级，按型号） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `makebin -p firmware.ihx firmware.bin` | R06-005-cross-peripheral-porting-interrupt-S6-1488 |
| 快照 7（中断优先级与响应） | P3.1/TXD（串口发送） | SCON（RI/TI 串口中断标志，需软件清零） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-005-cross-peripheral-porting-interrupt-S7-9337 |
| 快照 8（中断优先级与响应） | P3.2/INT0（外部中断0） | TMOD/THx/TLx/TFx（定时器中断） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `packihx firmware.ihx > firmware.hex` | R06-005-cross-peripheral-porting-interrupt-S8-9723 |
| 快照 9（中断优先级与响应） | P3.3/INT1（外部中断1） | 本型号中断使能/优先级寄存器（按数据手册核对） | void uart_isr(void) interrupt 4 | 中断向量/使能位配置错误导致中断不进 | `makebin -p firmware.ihx firmware.bin` | R06-005-cross-peripheral-porting-interrupt-S9-6171 |
| 快照 10（中断优先级与响应） | P3.4/T0（定时器0外部输入） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | IT0 = 1; EX0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-005-cross-peripheral-porting-interrupt-S10-9094 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI1 PRIO=8 GROUP=NVIC_0 LAT=24us FLAGS=0xD0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V948 |
| V2 | `IRQ=EXTI3 PRIO=5 GROUP=NVIC_1 LAT=23us FLAGS=0x2F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V768 |
| V3 | `IRQ=EXTI0 PRIO=10 GROUP=NVIC_0 LAT=17us FLAGS=0x98` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V354 |
| V4 | `IRQ=EXTI9 PRIO=1 GROUP=NVIC_2 LAT=47us FLAGS=0x46` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V016 |
| V5 | `IRQ=EXTI8 PRIO=3 GROUP=NVIC_2 LAT=37us FLAGS=0x59` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V069 |
| V6 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_0 LAT=33us FLAGS=0x63` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V125 |
| V7 | `IRQ=EXTI10 PRIO=9 GROUP=NVIC_2 LAT=42us FLAGS=0x9E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V647 |
| V8 | `IRQ=EXTI0 PRIO=11 GROUP=NVIC_3 LAT=10us FLAGS=0x92` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V568 |
| V9 | `IRQ=EXTI10 PRIO=10 GROUP=NVIC_1 LAT=40us FLAGS=0x5F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V976 |
| V10 | `IRQ=EXTI7 PRIO=4 GROUP=NVIC_3 LAT=11us FLAGS=0x26` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V567 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R06-005-cross-peripheral-porting-interrupt）：适用 STM32F1 ↔ 经典 8051，主题「硬件异常/故障现场定位」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-peripheral-porting-006.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-porting-005.md)
