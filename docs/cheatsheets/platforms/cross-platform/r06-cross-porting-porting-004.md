---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——互斥量与优先级继承（R06-004）"
description: "STM32F1 ↔ STC8 移植/验证速查表：互斥量与优先级继承；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——互斥量与优先级继承（R06-004）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-porting-porting-rtos

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8（本页 R06-004-cross-porting-porting-rtos）
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R06-004-cross-porting-porting-rtos）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R06-004-cross-porting-porting-rtos）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-004-cross-porting-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：互斥量与优先级继承（本页 R06-004-cross-porting-porting-rtos）
- 能力口径 A：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-004-cross-porting-porting-rtos）
- 能力口径 B：STC8 的 RTOS 内核与并发 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；时钟基线 内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）（本页 R06-004-cross-porting-porting-rtos）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R06-004-cross-porting-porting-rtos）
- 核验日期：2026-12-17（本页 R06-004-cross-porting-porting-rtos）
- 本页编号：R06-004-cross-porting-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STC8 平台**：本页比较 STM32F1 与 STC8 在「互斥量与优先级继承」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-cross-porting-porting-rtos；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-cross-porting-porting-rtos）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册设定），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 设定）；RTX51 Tiny 节拍按 Keil 设定；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） 与 void int0_isr(void) interrupt 0 分别来自源/目标，逐项查明后再动手改写（本篇 R06-004-cross-porting-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；STC8：P3.3/INT1；P3.4/T0；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-cross-porting-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：RCC 外设时钟使能寄存器（定时器/GPIO/USART 采用前务必置位）；基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；STC8：SCON（0x98）/ SBUF（0x99）（串口日志）；IP（0xB8）/ IPH（按型号）中断优先级；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准（本篇 R06-004-cross-porting-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F1：xEventGroupCreate()；xTaskNotifyGive()；命令 `echo verify`；STC8：TMOD = 0x01; TH0 = ...; TL0 = ...;；IE /= 0x82;（串口中断）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-004-cross-porting-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STC8：STC8 的单核 8-bit 开发以事件标志 + 状态机为主：ISR 只置标志/入环形缓冲，主循环按节拍轮询；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-004-cross-porting-porting-rtos 定位码；先按 记录与复现时保留 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） 与 void int0_isr(void) interrupt 0 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-004-cross-porting-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STC8 中断体系：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；STC8 时钟：内部高精度 IRC（典型 11.0592/24 MHz，STC8H 支持更高频，按型号手册），STC8 可选 1T…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STC8 看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STC8 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-004-cross-porting-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STC8：USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-cross-porting-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F1：IWDG 复位（喂狗超时或 LSI 偏差）；HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；STC8：内部 RAM 不足/栈溢出（递归、大数组、多任务栈）；主循环阻塞导致定时事件/串口接收丢失；共享变量在 ISR 与主循环间竞争（字节撕裂）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-004-cross-porting-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STC8：若采用 RTX51 Tiny 需按 Keil 文档设置任务数与栈，并校验芯片内部 RAM/XRAM 资源；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-004-cross-porting-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STC8 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 STC8 两侧版本、实测值与遗留差异（本表 R06-004-cross-porting-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-porting-porting-rtos；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-004-cross-porting-porting-rtos）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | STC8：P3.3/INT1 | STM32F1 与 STC8 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STC8 的单核 8-bit 开发以事件标志 + 状态机为主：ISR 只置标志/入环形缓冲，主循环按节拍轮询；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（互斥量与优先级继承）。 |
| 控制器/寄存器 | STM32F1：基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | STC8：IP（0xB8）/ IPH（按型号）中断优先级 | STM32F1 与 STC8 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；若使用 RTX51 Tiny 需按 Keil 文档配置任务数与栈，并确认芯片内部 RAM/XRAM 资源；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（互斥量与优先级继承）。 |
| API/命令 | STM32F1：xTaskGetTickCount() | STC8：SDCC __sfr / __sbit 定义 | STM32F1 与 STC8 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；函数可重入与寄存器组切换（using）必须在中断与主循环共享调用链上核对；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（互斥量与优先级继承）。 |
| 错误/日志 | STM32F1：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | STC8：SDCC/Keil 语法差异（__interrupt vs interrupt）导致编译失败 | STM32F1 与 STC8 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；中断号与向量地址按本型号芯片手册核对；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（互斥量与优先级继承）。 |
| 验证/回归 | STM32F1：STM32CubeMX -q project.ioc | STC8：packihx firmware.ihx > firmware.hex | STM32F1 与 STC8 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STC8 的单核 8-bit 开发以事件标志 + 状态机为主：ISR 只置标志/入环形缓冲，主循环按节拍轮询；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（互斥量与优先级继承）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：1T 增强型 8051（现代 STC8 内核，48 MHz 级）；STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STC8 对应 API，核对栈单位、内核与内存模型（互斥量与优先级继承） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STC8：STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/PWM、SPI、I2C、USB、LVD、比较器等 | 列出中断源表并按 STC8 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STC8：内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置 | 按 STC8 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | STC8：STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；Idle（CPU 停、外设运行） | 对照 STC8 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STC8：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；STC8 8 KB SRAM/扩展 XRAM 需 large 模型与栈策略，栈深度按型号手册限制；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 | 把 STM32F1 静态配置迁移到 STC8 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-004 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 互斥量与优先级继承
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

### STC8 侧片段

```c
// SDCC 4.4.0 · STC8 · STC8H8K64U · R06-004 | SFR/时钟按具体型号手册
// 主题: 互斥量与优先级继承
#include <8051.h>
volatile unsigned char tick = 0;
void timer0_isr(void) __interrupt(1) {
    TH0 = 0xFC;
    TL0 = 0x18;
    tick = 1;
}
void main(void) {
    TMOD = 0x01;
    TH0 = 0xFC;
    TL0 = 0x18;
    ET0 = 1;
    EA = 1;
    TR0 = 1;
    while (1) {
        if (tick) {
            tick = 0;
            P1 ^= 0x01;
        }
    }
}
```

## 使用与核验建议

本表面向 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「互斥量与优先级继承」场景，先锁定焦点接口 TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位） 与 void int0_isr(void) interrupt 0，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-004-cross-porting-porting-rtos）。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-porting-porting-rtos）。

## 易错点与边界条件

- 内部 RAM 不足/栈溢出（递归、大数组、多任务栈）（本表 R06-004-cross-porting-porting-rtos 观察项）。
- 主循环阻塞导致定时事件/串口接收丢失（本表 R06-004-cross-porting-porting-rtos 观察项）。
- 共享变量在 ISR 与主循环间竞争（字节撕裂）（本表 R06-004-cross-porting-porting-rtos 观察项）。
- 复现边界：R06-004 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-cross-porting-porting-rtos）。
- 版本边界：R06-004-cross-porting-porting-rtos 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-cross-porting-porting-rtos）。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位） 与 void int0_isr(void) interrupt 0 的目标接口差异（R06-004-cross-porting-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） 改写为目标侧 SCON（0x98）/ SBUF（0x99）（串口日志），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-cross-porting-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xEventGroupCreate() 改写为目标侧 TMOD = 0x01; TH0 = ...; TL0 = ...;，重写任务/队列/信号量/定时器/中断/看门狗与 内部 RAM 不足/栈溢出（递归、大数组、多任务栈） 的错误恢复（R06-004-cross-porting-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `s51 -t 8051 firmware.ihx` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-cross-porting-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STC8 版本、实测数据与遗留差异（R06-004-cross-porting-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32F1 ↔ STC8）：围绕「互斥量与优先级继承」在 TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位） 上搭建最小复验，记录 `s51 -t 8051 firmware.ihx` 的输出，并复核 `TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B）` 的读回值（R06-004-cross-porting-porting-rtos）。
- 任务 B：以 void int0_isr(void) interrupt 0 作交叉排查，对照 `SCON（0x98）/ SBUF（0x99）（串口日志）` 与 `P1/P2 普通 IO（LED/按键，P0 开漏需上拉排阻）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-porting-porting-rtos）。
- 任务 C：构造「中断服务函数未正确声明 interrupt 号/寄存器组导致无法进入或现场破坏」边界场景，按本表定位步骤排查并用 `sdobjcopy -O ihex firmware.ihx firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-porting-porting-rtos）。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本篇 R06-004-cross-porting-porting-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 互斥量与优先级继承 | 域: RTOS 内核与并发 | 焦点: TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位）
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地）；XTAL1/XTAL2 晶振与 RST 复位（按板卡），VCC/GND 去耦 | SCON（0x98）/ SBUF（0x99）（串口日志） / P3.3/INT1 的复用、电平、调试口与时钟约束 | R06-004-P574 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 1 ms；超时示例 2597 ms | IE（0xA8，EA/ET1/EX1/ET0/EX0/ES） / TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B）；示例位域 0x4A，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-004-R812 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 511 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T853 |
| 保护/恢复与错误项 | 错误示例：STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E228 |
| 复核命令与证据 | `s51 -t 8051 firmware.ihx` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回与版本 | R06-004-C709 |

- 本页核对顺序：P3.0/RXD 与 P3.1/TXD（串口下载/日志，TX/RX 交叉共地） → IE（0xA8，EA/ET1/EX1/ET0/EX0/ES） → STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） → `s51 -t 8051 firmware.ihx`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-porting-porting-rtos）。
- 本页唯一编号：R06-004-cross-porting-porting-rtos-9054；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.3/INT1（本页 R06-004-cross-porting-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P1/P2 普通 IO（LED/按键，P0 开漏需上拉排阻） | IP（0xB8）/ IPH（按型号）中断优先级 | Keil C51 sfr/sbit/interrupt N | 共享变量在 ISR 与主循环间竞争（字节撕裂） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-cross-porting-porting-rtos-S1-3500 |
| 快照 2（RTOS 内核与并发） | XTAL1/XTAL2 晶振与 RST 复位（按板卡），VCC/GND 去耦 | SP（0x81）/ 内部 RAM 栈与 __using 寄存器组 | data/idata/xdata 存储类型选择（资源预算） | SDCC/Keil 语法差异（__interrupt vs interrupt）导致编译失败 | `packihx firmware.ihx > firmware.hex` | R06-004-cross-porting-porting-rtos-S2-5551 |
| 快照 3（RTOS 内核与并发） | P0.0–P0.7（推挽/开漏/高阻/准双向可配） | TMOD | void timer0_isr(void) interrupt 1 | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-004-cross-porting-porting-rtos-S3-6438 |
| 快照 4（RTOS 内核与并发） | P1.0–P1.7（PWM/ADC/GPIO 复用） | TCON | void int0_isr(void) interrupt 0 | 1T 定时器初值按 12T 算导致周期错 12 倍 | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-004-cross-porting-porting-rtos-S4-8640 |
| 快照 5（RTOS 内核与并发） | P2.0–P2.7（PWM/GPIO/外设复用） | IE（0xA8，EA/ET1/EX1/ET0/EX0/ES） | EA = 1; ET0 = 1; TR0 = 1; | 中断服务函数未正确声明 interrupt 号/寄存器组导致无法进入或现场破坏 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-004-cross-porting-porting-rtos-S5-1834 |
| 快照 6（RTOS 内核与并发） | P3.0/RXD/USB D-（STC8H8K64U） | TMOD（0x89，定时器模式）/ TCON（0x88，TR/TF/IT 位） | TMOD = 0x01; TH0 = ...; TL0 = ...; | 内部 RAM 不足/栈溢出（递归、大数组、多任务栈） | `makebin -p firmware.ihx firmware.bin` | R06-004-cross-porting-porting-rtos-S6-8477 |
| 快照 7（RTOS 内核与并发） | P3.1/TXD/USB D+（STC8H8K64U） | TH0/TL0（0x8C/0x8A）、TH1/TL1（0x8D/0x8B） | IE /= 0x82;（串口中断） | 主循环阻塞导致定时事件/串口接收丢失 | `s51 -t 8051 firmware.ihx` | R06-004-cross-porting-porting-rtos-S7-3888 |
| 快照 8（RTOS 内核与并发） | P3.2/INT0 | SCON（0x98）/ SBUF（0x99）（串口日志） | SDCC __sfr / __sbit 定义 | 共享变量在 ISR 与主循环间竞争（字节撕裂） | `sdcc --version` | R06-004-cross-porting-porting-rtos-S8-1099 |
| 快照 9（RTOS 内核与并发） | P3.3/INT1 | IP（0xB8）/ IPH（按型号）中断优先级 | Keil C51 sfr/sbit/interrupt N | SDCC/Keil 语法差异（__interrupt vs interrupt）导致编译失败 | `sdobjcopy -O ihex firmware.ihx firmware.hex` | R06-004-cross-porting-porting-rtos-S9-0521 |
| 快照 10（RTOS 内核与并发） | P3.4/T0 | SP（0x81）/ 内部 RAM 栈与 __using 寄存器组 | data/idata/xdata 存储类型选择（资源预算） | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-cross-porting-porting-rtos-S10-8171 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-440 PRIO=16 STACK=4170 QUEUE=6 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V452 |
| V2 | `TASK=ctrl-755 PRIO=3 STACK=4002 QUEUE=23 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V787 |
| V3 | `TASK=ctrl-922 PRIO=15 STACK=581 QUEUE=12 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V322 |
| V4 | `TASK=ctrl-854 PRIO=2 STACK=1854 QUEUE=28 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V482 |
| V5 | `TASK=ctrl-601 PRIO=11 STACK=3022 QUEUE=14 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V563 |
| V6 | `TASK=ctrl-350 PRIO=7 STACK=2150 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V048 |
| V7 | `TASK=ctrl-786 PRIO=3 STACK=3815 QUEUE=15 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V741 |
| V8 | `TASK=ctrl-322 PRIO=4 STACK=333 QUEUE=4 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V291 |
| V9 | `TASK=ctrl-423 PRIO=14 STACK=406 QUEUE=18 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V223 |
| V10 | `TASK=ctrl-833 PRIO=3 STACK=1228 QUEUE=18 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V541 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R06-004-cross-porting-porting-rtos）：适用 STM32F1 ↔ STC8，主题「互斥量与优先级继承」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-porting-porting-005.md)
- [上一轮同类速查表 R05](./r05-cross-porting-porting-004.md)
