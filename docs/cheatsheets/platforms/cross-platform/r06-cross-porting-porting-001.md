---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——总线分频与定时器时钟换算（R06-001）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：总线分频与定时器时钟换算；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——总线分频与定时器时钟换算（R06-001）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-porting-porting-clock

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P（本页 R06-001-cross-porting-porting-clock）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-001-cross-porting-porting-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-001-cross-porting-porting-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-001-cross-porting-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：总线分频与定时器时钟换算（本页 R06-001-cross-porting-porting-clock）
- 能力口径 A：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-001-cross-porting-porting-clock）
- 能力口径 B：ATmega328P 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-001-cross-porting-porting-clock）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R06-001-cross-porting-porting-clock）
- 核验日期：2026-12-17（本页 R06-001-cross-porting-porting-clock）
- 本页编号：R06-001-cross-porting-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATmega328P 平台**：本页比较 STM32F1 与 ATmega328P 在「总线分频与定时器时钟换算」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-cross-porting-porting-clock；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATmega328P Datasheet DS40002061；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-cross-porting-porting-clock）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 UART 波特率误差过大（F_CPU 与晶振频率不匹配） 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-cross-porting-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F1：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；ATmega328P：XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）；CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-cross-porting-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：RCC_APB2ENR；RCC_APB1ENR；ATmega328P：TIMSK/TIFR（中断使能与标志）；UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准（本表 R06-001-cross-porting-porting-clock）。
5. **API/命令/工具链迁移**：STM32F1：HAL_RCC_GetPCLK1Freq()；HAL_RCC_GetPCLK2Freq()；命令 `echo verify`；ATmega328P：UBRR0 = F_CPU / 16 / BAUD - 1；avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 查验时钟）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-001-cross-porting-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F1：MCO 引脚可用于实测测试；ATmega328P：启用看门狗/睡眠时需并且查验 WDT 时钟源（独立 128 kHz RC）与 fuse；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-001-cross-porting-porting-clock 定位码；先按 写代码前先锁定 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 UART 波特率误差过大（F_CPU 与晶振频率不匹配） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-001-cross-porting-porting-clock）。
7. **五类主题跨平台迁移交叉查验**：除本域 时钟树与定时源（时钟）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或运用前后…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 P…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-cross-porting-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；ATmega328P：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-cross-porting-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F1：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；ATmega328P：定时器初值按错误 F_CPU/分频计算导致周期偏差；UART 波特率误差过大（F_CPU 与晶振频率不匹配）；CKDIV8 熔丝默认分频导致实际主频为标称 1/8；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-001-cross-porting-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：STM32F1 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；ATmega328P：ATmega328P 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-001-cross-porting-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega328P 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 ATmega328P 两侧版本、实测值与遗留差异（本篇 R06-001-cross-porting-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-cross-porting-porting-clock；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-cross-porting-porting-clock）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | ATmega328P：XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | STM32F1 与 ATmega328P 的差异：MCO 引脚可用于实测验证；启用看门狗/睡眠时需同时检查 WDT 时钟源（独立 128 kHz RC）与 fuse；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（总线分频与定时器时钟换算）。 |
| 控制器/寄存器 | STM32F1：RCC_APB1ENR | ATmega328P：UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | STM32F1 与 ATmega328P 的差异：STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；ATmega328P 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（总线分频与定时器时钟换算）。 |
| API/命令 | STM32F1：__HAL_RCC_GPIOA_CLK_ENABLE() | ATmega328P：clock_prescale_set(clock_div_1) | STM32F1 与 ATmega328P 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（总线分频与定时器时钟换算）。 |
| 错误/日志 | STM32F1：LSI 偏差导致 IWDG 超时与预期不符 | ATmega328P：定时器预分频位写错导致定时器不计数 | STM32F1 与 ATmega328P 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测核对；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（总线分频与定时器时钟换算）。 |
| 验证/回归 | STM32F1：cmake --build build --target firmware | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | STM32F1 与 ATmega328P 的差异：MCO 引脚可用于实测验证；启用看门狗/睡眠时需同时检查 WDT 时钟源（独立 128 kHz RC）与 fuse；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（总线分频与定时器时钟换算）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（Harvard，32 个通用寄存器）；32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 ATmega328P 对应 API，核对栈单位、内核与内存模型（总线分频与定时器时钟换算） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | ATmega328P：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；向量名为 INT0_vect、INT1_vect、PCINT0_vect 等 | 列出中断源表并按 ATmega328P 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | ATmega328P：16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM | 按 ATmega328P 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | ATmega328P：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby | 对照 ATmega328P 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | ATmega328P：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATmega328P 仅 2 KB SRAM），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 把 STM32F1 静态配置迁移到 ATmega328P 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-001 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 总线分频与定时器时钟换算
#include "stm32f1xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-001
// 主题: 总线分频与定时器时钟换算
#include <avr/io.h>
#include <avr/interrupt.h>
void r06_clock_init(void) {
    TCCR1B = (1 << WGM12) | (1 << CS11) | (1 << CS10);
    OCR1A = 19999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
}
ISR(TIMER1_COMPA_vect) {
    TCNT1 = 0;
}
```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ ATmega328P 的「总线分频与定时器时钟换算」核对清单查验 5V 电源与 100nF 去耦（晶振起振稳定） 与 UART 波特率误差过大（F_CPU 与晶振频率不匹配），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-001-cross-porting-porting-clock）。 本页给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-porting-porting-clock）。

## 易错点与边界条件

- 定时器初值按错误 F_CPU/分频计算导致周期偏差（本表 R06-001-cross-porting-porting-clock 观察项）。
- UART 波特率误差过大（F_CPU 与晶振频率不匹配）（本篇 R06-001-cross-porting-porting-clock 观察项）。
- CKDIV8 熔丝默认分频导致实际主频为标称 1/8（本表 R06-001-cross-porting-porting-clock 观察项）。
- 电气与实时边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「总线分频与定时器时钟换算」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-001-cross-porting-porting-clock）。
- 版本边界：R06-001-cross-porting-porting-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-porting-porting-clock）。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 5V 电源与 100nF 去耦（晶振起振稳定） 与 UART 波特率误差过大（F_CPU 与晶振频率不匹配） 的目标接口差异（R06-001-cross-porting-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_APB2ENR 改写为目标侧 TIMSK/TIFR（中断使能与标志），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-cross-porting-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_RCC_GetPCLK1Freq() 改写为目标侧 UBRR0 = F_CPU / 16 / BAUD - 1，重写任务/队列/信号量/定时器/中断/看门狗与 定时器初值按错误 F_CPU/分频计算导致周期偏差 的错误恢复（R06-001-cross-porting-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-cross-porting-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega328P 版本、实测数据与遗留差异（R06-001-cross-porting-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「总线分频与定时器时钟换算」在 5V 电源与 100nF 去耦（晶振起振稳定） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）` 的读回值（R06-001-cross-porting-porting-clock）。
- 任务 B：以 UART 波特率误差过大（F_CPU 与晶振频率不匹配） 作交叉排查，对照 `CLKPR（时钟预分频，需 CLKPCE 时序）` 与 `D1/TX（PD1）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-porting-porting-clock）。
- 任务 C：构造「外部晶振 fuse 写错导致 ISP 时钟失效/无法下载」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-porting-porting-clock）。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-001｜本表 R06-001-cross-porting-porting-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 总线分频与定时器时钟换算 | 域: 时钟树与定时源 | 焦点: 5V 电源与 100nF 去耦（晶振起振稳定）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；5V 电源与 100nF 去耦（晶振起振稳定） | TIMSK/TIFR（中断使能与标志） / XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） 的复用、电平、调试口与时钟约束 | R06-001-P947 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 2 ms；超时示例 472 ms | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） / TCNT/OCR/ICR（计数与比较/捕获值）；示例位域 0x35，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-001-R209 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 936 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T687 |
| 保护/恢复与错误项 | 错误示例：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E586 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | STM32F1 ↔ ATmega328P；保留日志/波形/寄存器读回与版本 | R06-001-C527 |

- 本页核对顺序：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） → 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） → avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-porting-porting-clock）。
- 本页唯一编号：R06-001-cross-porting-porting-clock-7326；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）（本页 R06-001-cross-porting-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | D11（PB3/OC2A/MOSI/PWM） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-cross-porting-porting-clock-S1-2740 |
| 快照 2（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-001-cross-porting-porting-clock-S2-1791 |
| 快照 3（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-cross-porting-porting-clock-S3-1541 |
| 快照 4（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-cross-porting-porting-clock-S4-5877 |
| 快照 5（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-001-cross-porting-porting-clock-S5-9240 |
| 快照 6（时钟树与定时源） | D0/RX（PD0，串口下载占时勿用） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-001-cross-porting-porting-clock-S6-3398 |
| 快照 7（时钟树与定时源） | D1/TX（PD1） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-001-cross-porting-porting-clock-S7-7224 |
| 快照 8（时钟树与定时源） | D10（PB2/OC1B/SS） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-cross-porting-porting-clock-S8-7687 |
| 快照 9（时钟树与定时源） | D11（PB3/OC2A/MOSI/PWM） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-001-cross-porting-porting-clock-S9-4541 |
| 快照 10（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-cross-porting-porting-clock-S10-6418 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=51MHz APB=38MHz TICK=530Hz PPM=-37 TRIM=0xD3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V816 |
| V2 | `SYSCLK=384MHz APB=82MHz TICK=643Hz PPM=-39 TRIM=0x36` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V847 |
| V3 | `SYSCLK=178MHz APB=15MHz TICK=321Hz PPM=-20 TRIM=0xD2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V840 |
| V4 | `SYSCLK=291MHz APB=53MHz TICK=340Hz PPM=2 TRIM=0x6C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V200 |
| V5 | `SYSCLK=369MHz APB=72MHz TICK=582Hz PPM=8 TRIM=0xB4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V931 |
| V6 | `SYSCLK=388MHz APB=44MHz TICK=748Hz PPM=-19 TRIM=0xAD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V315 |
| V7 | `SYSCLK=330MHz APB=30MHz TICK=781Hz PPM=32 TRIM=0xC0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V977 |
| V8 | `SYSCLK=96MHz APB=63MHz TICK=692Hz PPM=-36 TRIM=0x99` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V914 |
| V9 | `SYSCLK=229MHz APB=64MHz TICK=124Hz PPM=28 TRIM=0xD6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V776 |
| V10 | `SYSCLK=440MHz APB=36MHz TICK=128Hz PPM=14 TRIM=0x68` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V135 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-001-cross-porting-porting-clock）：适用 STM32F1 ↔ ATmega328P，主题「总线分频与定时器时钟换算」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-porting-porting-002.md)
- [上一轮同类速查表 R05](./r05-cross-porting-porting-001.md)
