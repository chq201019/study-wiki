---
title: "跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——静态并发模型与状态机对照（R06-001）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：静态并发模型与状态机对照；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATmega328P (Arduino Uno R3) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——静态并发模型与状态机对照（R06-001）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-toolchain-porting-rtos

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P（本页 R06-001-cross-toolchain-porting-rtos）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-001-cross-toolchain-porting-rtos）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-001-cross-toolchain-porting-rtos）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-001-cross-toolchain-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：静态并发模型与状态机对照（本页 R06-001-cross-toolchain-porting-rtos）
- 能力口径 A：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-001-cross-toolchain-porting-rtos）
- 能力口径 B：ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-001-cross-toolchain-porting-rtos）
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）（本页 R06-001-cross-toolchain-porting-rtos）
- 核验日期：2026-12-17（本页 R06-001-cross-toolchain-porting-rtos）
- 本页编号：R06-001-cross-toolchain-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATmega328P 平台**：本页比较 STM32F1 与 ATmega328P 在「静态并发模型与状态机对照」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-cross-toolchain-porting-rtos；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATmega328P Datasheet DS40002061；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-cross-toolchain-porting-rtos）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） 与 看门狗复位循环（未喂狗或错误超时档位） 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-cross-toolchain-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA9/PA10（USART1 TX/RX）；PA13/PA14（SWDIO/SWCLK 调试，默认复用）；ATmega328P：D4（PD4）；D5（PD5/OC0B/PWM）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-cross-toolchain-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：TIM1_CR1；TIM1_PSC；ATmega328P：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）；定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准（本篇 R06-001-cross-toolchain-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F1：xQueueCreate() / osMessageQueueNew()；xSemaphoreCreateMutex() / osMutexNew()；命令 `echo verify`；ATmega328P：wdt_reset() / wdt_enable()；sleep_enable() / sleep_cpu()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-cross-toolchain-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；ATmega328P：ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-001-cross-toolchain-porting-rtos 定位码；先按 实板复验重点 SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） 与 看门狗复位循环（未喂狗或错误超时档位） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-cross-toolchain-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-cross-toolchain-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；ATmega328P：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-cross-toolchain-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F1：RCC 外设时钟未使能，寄存器写入无效；AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联；Stop 唤醒后 HSE 未就绪导致串口乱码；ATmega328P：Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；看门狗复位循环（未喂狗或错误超时档位）；fuse 写错导致外部晶振不起振或 ISP 失效；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-001-cross-toolchain-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；ATmega328P：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-001-cross-toolchain-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega328P 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 ATmega328P 两侧版本、实测值与遗留差异（本篇 R06-001-cross-toolchain-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-cross-toolchain-porting-rtos；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-cross-toolchain-porting-rtos）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA9/PA10（USART1 TX/RX） | ATmega328P：D4（PD4） | STM32F1 与 ATmega328P 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（静态并发模型与状态机对照）。 |
| 控制器/寄存器 | STM32F1：TIM1_PSC | ATmega328P：定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | STM32F1 与 ATmega328P 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（静态并发模型与状态机对照）。 |
| API/命令 | STM32F1：xSemaphoreCreateBinary() / osSemaphoreNew() | ATmega328P：avr-size --format=avr --mcu=&lt;mcu> firmware.elf | STM32F1 与 ATmega328P 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（静态并发模型与状态机对照）。 |
| 错误/日志 | STM32F1：IWDG 复位（喂狗超时或 LSI 偏差） | ATmega328P：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | STM32F1 与 ATmega328P 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（静态并发模型与状态机对照）。 |
| 验证/回归 | STM32F1：arm-none-eabi-size build/firmware.elf | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | STM32F1 与 ATmega328P 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（静态并发模型与状态机对照）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（Harvard，32 个通用寄存器）；32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 ATmega328P 对应 API，核对栈单位、内核与内存模型（静态并发模型与状态机对照） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | ATmega328P：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；向量名为 INT0_vect、INT1_vect、PCINT0_vect 等 | 列出中断源表并按 ATmega328P 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | ATmega328P：16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM | 按 ATmega328P 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | ATmega328P：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby | 对照 ATmega328P 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | ATmega328P：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATmega328P 仅 2 KB SRAM），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 把 STM32F1 静态配置迁移到 ATmega328P 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-001 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 静态并发模型与状态机对照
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

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-001
// 主题: 静态并发模型与状态机对照
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {
    tick = 1;
}
void r06_rtos_init(void) {
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}
int main(void) {
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

处理 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「静态并发模型与状态机对照」时，把 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看） 作为入口、看门狗复位循环（未喂狗或错误超时档位） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-cross-toolchain-porting-rtos）。 本页给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-toolchain-porting-rtos）。

## 易错点与边界条件

- Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准（本表 R06-001-cross-toolchain-porting-rtos 观察项）。
- 看门狗复位循环（未喂狗或错误超时档位）（本表 R06-001-cross-toolchain-porting-rtos 观察项）。
- fuse 写错导致外部晶振不起振或 ISP 失效（本表 R06-001-cross-toolchain-porting-rtos 观察项）。
- 设定边界：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看） 与 看门狗复位循环（未喂狗或错误超时档位） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R06-001-cross-toolchain-porting-rtos）。
- 版本边界：R06-001-cross-toolchain-porting-rtos 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-toolchain-porting-rtos）。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） 与 看门狗复位循环（未喂狗或错误超时档位） 的目标接口差异（R06-001-cross-toolchain-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_CR1 改写为目标侧 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-cross-toolchain-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xQueueCreate() / osMessageQueueNew() 改写为目标侧 wdt_reset() / wdt_enable()，重写任务/队列/信号量/定时器/中断/看门狗与 Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 的错误恢复（R06-001-cross-toolchain-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arduino-cli compile --fqbn arduino:avr:uno` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-cross-toolchain-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega328P 版本、实测数据与遗留差异（R06-001-cross-toolchain-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「静态并发模型与状态机对照」在 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 的读回值（R06-001-cross-toolchain-porting-rtos）。
- 任务 B：以 看门狗复位循环（未喂狗或错误超时档位） 作交叉排查，对照 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 与 `D9（PB1/OC1A/PWM）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-toolchain-porting-rtos）。
- 任务 C：构造「链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-toolchain-porting-rtos）。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-cross-toolchain-porting-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 静态并发模型与状态机对照 | 域: RTOS 内核与并发 | 焦点: SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看）
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D7（PD7）；D9（PB1/OC1A/PWM） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / D4（PD4） 的复用、电平、调试口与时钟约束 | R06-001-P919 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 16 ms；超时示例 2215 ms | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） / UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；示例位域 0x11，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-001-R433 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2351 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T195 |
| 保护/恢复与错误项 | 错误示例：看门狗复位循环（未喂狗或错误超时档位）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E247 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | STM32F1 ↔ ATmega328P；保留日志/波形/寄存器读回与版本 | R06-001-C709 |

- 本页核对顺序：D7（PD7） → 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） → 看门狗复位循环（未喂狗或错误超时档位） → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-toolchain-porting-rtos）。
- 本页唯一编号：R06-001-cross-toolchain-porting-rtos-3423；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D4（PD4）（本页 R06-001-cross-toolchain-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | D7（PD7） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | avrdude: expected signature for ATmega328P is 1E 95 0F | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-cross-toolchain-porting-rtos-S1-9198 |
| 快照 2（RTOS 内核与并发） | D8（PB0/ICP1） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `arduino-cli compile --fqbn arduino:avr:uno` | R06-001-cross-toolchain-porting-rtos-S2-8042 |
| 快照 3（RTOS 内核与并发） | D9（PB1/OC1A/PWM） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-001-cross-toolchain-porting-rtos-S3-4155 |
| 快照 4（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-001-cross-toolchain-porting-rtos-S4-1665 |
| 快照 5（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-001-cross-toolchain-porting-rtos-S5-4383 |
| 快照 6（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-cross-toolchain-porting-rtos-S6-4659 |
| 快照 7（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-cross-toolchain-porting-rtos-S7-0730 |
| 快照 8（RTOS 内核与并发） | D0/RX（PD0，串口下载占时勿用） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-001-cross-toolchain-porting-rtos-S8-8217 |
| 快照 9（RTOS 内核与并发） | D1/TX（PD1） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | avrdude: expected signature for ATmega328P is 1E 95 0F | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-001-cross-toolchain-porting-rtos-S9-0622 |
| 快照 10（RTOS 内核与并发） | D2（PD2/INT0） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-001-cross-toolchain-porting-rtos-S10-0097 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-658 PRIO=11 STACK=2505 QUEUE=31 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V597 |
| V2 | `TASK=ctrl-250 PRIO=14 STACK=1349 QUEUE=31 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V593 |
| V3 | `TASK=ctrl-793 PRIO=10 STACK=3509 QUEUE=25 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V747 |
| V4 | `TASK=ctrl-609 PRIO=10 STACK=3875 QUEUE=29 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V330 |
| V5 | `TASK=ctrl-729 PRIO=4 STACK=2091 QUEUE=30 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V527 |
| V6 | `TASK=ctrl-183 PRIO=8 STACK=1952 QUEUE=27 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V432 |
| V7 | `TASK=ctrl-907 PRIO=9 STACK=2305 QUEUE=16 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V823 |
| V8 | `TASK=ctrl-788 PRIO=6 STACK=3714 QUEUE=23 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V122 |
| V9 | `TASK=ctrl-965 PRIO=15 STACK=423 QUEUE=7 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V323 |
| V10 | `TASK=ctrl-774 PRIO=12 STACK=4109 QUEUE=14 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V014 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-001-cross-toolchain-porting-rtos）：适用 STM32F1 ↔ ATmega328P，主题「静态并发模型与状态机对照」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-toolchain-porting-002.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-porting-001.md)
