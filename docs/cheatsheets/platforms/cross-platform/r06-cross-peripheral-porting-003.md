---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——调度延迟与抖动测量方法（R06-003）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：调度延迟与抖动测量方法；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——调度延迟与抖动测量方法（R06-003）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-peripheral-porting-scheduling

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P（本页 R06-003-cross-peripheral-porting-scheduling）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-003-cross-peripheral-porting-scheduling）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-003-cross-peripheral-porting-scheduling）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-003-cross-peripheral-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：调度延迟与抖动测量方法（本页 R06-003-cross-peripheral-porting-scheduling）
- 能力口径 A：STM32F1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-003-cross-peripheral-porting-scheduling）
- 能力口径 B：ATmega328P 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-003-cross-peripheral-porting-scheduling）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R06-003-cross-peripheral-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-003-cross-peripheral-porting-scheduling）
- 本页编号：R06-003-cross-peripheral-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATmega328P 平台**：本页比较 STM32F1 与 ATmega328P 在「调度延迟与抖动测量方法」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-cross-peripheral-porting-scheduling；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATmega328P Datasheet DS40002061；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-cross-peripheral-porting-scheduling）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 RCC_APB2ENR 与 忙等延时阻塞其他任务/事件处理 分别来自源/目标，逐项校验后再动手改写（本篇 R06-003-cross-peripheral-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC13（LED/侵入检测，驱动弱）；ATmega328P：D2（PD2/INT0）；D3（PD3/INT1/OC2B/PWM）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-cross-peripheral-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；ITM/TIM 或 SWO 设置（M3/M4/M7 的跟踪输出）；ATmega328P：PCICR/EIMSK（事件输入）；FreeRTOSConfig.h（若运用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准（本篇 R06-003-cross-peripheral-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32F1：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；命令 `echo verify`；ATmega328P：millis() / micros()；TCNT1 读出（16-bit 周期测量）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-003-cross-peripheral-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F1：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；ATmega328P：FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-003-cross-peripheral-porting-scheduling 定位码；先按 评审与测试时重点看 RCC_APB2ENR 与 忙等延时阻塞其他任务/事件处理 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-003-cross-peripheral-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-003-cross-peripheral-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；ATmega328P：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-cross-peripheral-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；ATmega328P：RAM 不足导致 FreeRTOS 堆/任务栈溢出；忙等延时阻塞其他任务/事件处理；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-003-cross-peripheral-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：M3/M4/M7 可用 DWT/SWO；ATmega328P：任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-003-cross-peripheral-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega328P 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 ATmega328P 两侧版本、实测值与遗留差异（本表 R06-003-cross-peripheral-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-cross-peripheral-porting-scheduling；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-cross-peripheral-porting-scheduling）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | ATmega328P：D2（PD2/INT0） | STM32F1 与 ATmega328P 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 控制器/寄存器 | STM32F1：ITM/TIM 或 SWO 配置（M3/M4/M7 的跟踪输出） | ATmega328P：FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | STM32F1 与 ATmega328P 的差异：M3/M4/M7 可用 DWT/SWO；任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（调度延迟与抖动测量方法）。 |
| API/命令 | STM32F1：vTaskGetRunTimeStats() | ATmega328P：sleep_mode()（空闲时低功耗） | STM32F1 与 ATmega328P 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 错误/日志 | STM32F1：栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | ATmega328P：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | STM32F1 与 ATmega328P 的差异：STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；ATmega328P 的单核 AVR 没有 SMP/硬件任务调度；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 验证/回归 | STM32F1：arm-none-eabi-gcc --version | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | STM32F1 与 ATmega328P 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（调度延迟与抖动测量方法）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（Harvard，32 个通用寄存器）；32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 ATmega328P 对应 API，核对栈单位、内核与内存模型（调度延迟与抖动测量方法） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | ATmega328P：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 配置（任意 IO 可触发） | 列出中断源表并按 ATmega328P 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | ATmega328P：16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM | 按 ATmega328P 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | ATmega328P：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby | 对照 ATmega328P 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | ATmega328P：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATmega328P 仅 2 KB SRAM），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 把 STM32F1 静态配置迁移到 ATmega328P 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-003 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 调度延迟与抖动测量方法
#include "stm32f1xx_hal.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_start(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-003
// 主题: 调度延迟与抖动测量方法
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER1_COMPA_vect) {
    tick = 1;
}
int main(void) {
    DDRB |= (1 << PB5);
    TCCR1B = (1 << WGM12) | (1 << CS11);
    OCR1A = 9999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

联调 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「调度延迟与抖动测量方法」前，先读清 D4（PD4） 与 忙等延时阻塞其他任务/事件处理 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-003-cross-peripheral-porting-scheduling）。 本页给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-cross-peripheral-porting-scheduling）。

## 易错点与边界条件

- RAM 不足导致 FreeRTOS 堆/任务栈溢出（本表 R06-003-cross-peripheral-porting-scheduling 观察项）。
- 忙等延时阻塞其他任务/事件处理（本篇 R06-003-cross-peripheral-porting-scheduling 观察项）。
- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）（本篇 R06-003-cross-peripheral-porting-scheduling 观察项）。
- 设定边界：D4（PD4） 与 忙等延时阻塞其他任务/事件处理 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R06-003-cross-peripheral-porting-scheduling）。
- 版本边界：R06-003-cross-peripheral-porting-scheduling 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-cross-peripheral-porting-scheduling）。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 D4（PD4） 与 忙等延时阻塞其他任务/事件处理 的目标接口差异（R06-003-cross-peripheral-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用） 改写为目标侧 PCICR/EIMSK（事件输入），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-cross-peripheral-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskGetTickCount() 改写为目标侧 millis() / micros()，重写任务/队列/信号量/定时器/中断/看门狗与 RAM 不足导致 FreeRTOS 堆/任务栈溢出 的错误恢复（R06-003-cross-peripheral-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-cross-peripheral-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega328P 版本、实测数据与遗留差异（R06-003-cross-peripheral-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「调度延迟与抖动测量方法」在 D4（PD4） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 核对）` 的读回值（R06-003-cross-peripheral-porting-scheduling）。
- 任务 B：以 忙等延时阻塞其他任务/事件处理 作交叉排查，对照 `TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）` 与 `逻辑分析仪（测量 ISR/任务抖动）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-peripheral-porting-scheduling）。
- 任务 C：构造「Timer0 被 millis 占用导致 FreeRTOS tick 无法运用或时间错乱」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-peripheral-porting-scheduling）。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-cross-peripheral-porting-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 调度延迟与抖动测量方法 | 域: 调度与实时性 | 焦点: D4（PD4）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D3（PD3/INT1/OC2B/PWM）；普通 GPIO 任务心跳测试点（D13/LED 或排针） | PCICR/EIMSK（事件输入） / D2（PD2/INT0） 的复用、电平、调试口与时钟约束 | R06-003-P254 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 4 ms；超时示例 1398 ms | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）；示例位域 0x1D，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-003-R161 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2408 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T467 |
| 保护/恢复与错误项 | 错误示例：主循环阻塞导致事件响应超时/按键丢事件；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E866 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | STM32F1 ↔ ATmega328P；保留日志/波形/寄存器读回与版本 | R06-003-C166 |

- 本页核对顺序：D3（PD3/INT1/OC2B/PWM） → FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING → 主循环阻塞导致事件响应超时/按键丢事件 → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-peripheral-porting-scheduling）。
- 本页唯一编号：R06-003-cross-peripheral-porting-scheduling-8110；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D2（PD2/INT0）（本页 R06-003-cross-peripheral-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | D1/TX（PD1） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | millis() / micros() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-cross-peripheral-porting-scheduling-S1-6158 |
| 快照 2（调度与实时性） | D2（PD2/INT0） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-cross-peripheral-porting-scheduling-S2-4905 |
| 快照 3（调度与实时性） | D3（PD3/INT1/OC2B/PWM） | PCICR/EIMSK（事件输入） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-cross-peripheral-porting-scheduling-S3-1969 |
| 快照 4（调度与实时性） | D4（PD4） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-003-cross-peripheral-porting-scheduling-S4-0135 |
| 快照 5（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-003-cross-peripheral-porting-scheduling-S5-8716 |
| 快照 6（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-cross-peripheral-porting-scheduling-S6-7811 |
| 快照 7（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-003-cross-peripheral-porting-scheduling-S7-0246 |
| 快照 8（调度与实时性） | D0/RX（PD0，串口下载占时勿用） | PCICR/EIMSK（事件输入） | millis() / micros() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-cross-peripheral-porting-scheduling-S8-7782 |
| 快照 9（调度与实时性） | D1/TX（PD1） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-cross-peripheral-porting-scheduling-S9-6108 |
| 快照 10（调度与实时性） | D2（PD2/INT0） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-cross-peripheral-porting-scheduling-S10-1527 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=2ms JITTER=13us LOAD=24% SWITCH=22us DL=0x45` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V381 |
| V2 | `PERIOD=13ms JITTER=150us LOAD=86% SWITCH=29us DL=0xB8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V535 |
| V3 | `PERIOD=50ms JITTER=32us LOAD=93% SWITCH=26us DL=0xF6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V950 |
| V4 | `PERIOD=32ms JITTER=169us LOAD=90% SWITCH=12us DL=0x08` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V851 |
| V5 | `PERIOD=19ms JITTER=16us LOAD=16% SWITCH=15us DL=0x24` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V323 |
| V6 | `PERIOD=16ms JITTER=12us LOAD=49% SWITCH=3us DL=0x93` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V792 |
| V7 | `PERIOD=12ms JITTER=195us LOAD=37% SWITCH=3us DL=0x08` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V331 |
| V8 | `PERIOD=45ms JITTER=63us LOAD=37% SWITCH=10us DL=0xAD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V131 |
| V9 | `PERIOD=13ms JITTER=33us LOAD=44% SWITCH=20us DL=0x32` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V701 |
| V10 | `PERIOD=33ms JITTER=90us LOAD=54% SWITCH=24us DL=0x3C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V776 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-003-cross-peripheral-porting-scheduling）：适用 STM32F1 ↔ ATmega328P，主题「调度延迟与抖动测量方法」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-peripheral-porting-004.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-porting-003.md)
