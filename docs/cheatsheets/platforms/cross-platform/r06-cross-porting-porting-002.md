---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——中断看门狗与关中断检测（R06-002）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：中断看门狗与关中断检测；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATtiny (ATtiny85-20PU) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——中断看门狗与关中断检测（R06-002）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-porting-porting-watchdog

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny（本页 R06-002-cross-porting-porting-watchdog）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-002-cross-porting-porting-watchdog）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-002-cross-porting-porting-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-002-cross-porting-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗与关中断检测（本页 R06-002-cross-porting-porting-watchdog）
- 能力口径 A：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-002-cross-porting-porting-watchdog）
- 能力口径 B：ATtiny 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-002-cross-porting-porting-watchdog）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R06-002-cross-porting-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-cross-porting-porting-watchdog）
- 本页编号：R06-002-cross-porting-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATtiny 平台**：本页比较 STM32F1 与 ATtiny 在「中断看门狗与关中断检测」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-cross-porting-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATtiny25/45/85 Datasheet DS40001770；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-cross-porting-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 与 MCUSR 读出并清零 WDRF 分别来自源/目标，逐项查明后再动手改写（本表 R06-002-cross-porting-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F1：普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设置）；ATtiny：普通 GPIO 喂狗心跳测试点；ISP/UART 下载口（保留复位前日志）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-cross-porting-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；RCC_APB2ENR；ATtiny：fuse 高位（WDTON 常开看门狗选项，按型号）；WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATtiny25/45/85 Datasheet DS40001770 和 SDK 头文件为准（本篇 R06-002-cross-porting-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F1：HAL_WWDG_EarlyWakeupCallback()；__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；命令 `echo verify`；ATtiny：cli() / sei()（设置 WDTCSR 解锁时序）；wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-002-cross-porting-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：STM32F1：IWDG 启动后不可软件关闭，需保证所有低功耗/阻塞路径都有喂狗或合理复位策略；ATtiny：ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 复核），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-002-cross-porting-porting-watchdog 定位码；先按 写代码前先锁定 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 与 MCUSR 读出并清零 WDRF 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-cross-porting-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-cross-porting-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；ATtiny：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-cross-porting-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F1：调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；复位原因未清除导致启动逻辑反复进入错误分支；ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）；看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-002-cross-porting-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；ATtiny：启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATtiny25/45/85 Datasheet DS40001770 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-002-cross-porting-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATtiny 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 ATtiny 两侧版本、实测值与遗留差异（本表 R06-002-cross-porting-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-cross-porting-porting-watchdog；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-cross-porting-porting-watchdog）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | ATtiny：普通 GPIO 喂狗心跳测试点 | STM32F1 与 ATtiny 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |
| 控制器/寄存器 | STM32F1：RCC_APB2ENR | ATtiny：WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | STM32F1 与 ATtiny 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |
| API/命令 | STM32F1：__HAL_RCC_CLEAR_RESET_FLAGS() | ATtiny：ISR(WDT_vect) | STM32F1 与 ATtiny 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |
| 错误/日志 | STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | ATtiny：写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | STM32F1 与 ATtiny 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4 | ATtiny：avr-size --format=avr --mcu=attiny85 firmware.elf | STM32F1 与 ATtiny 的差异：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 ATtiny 对应 API，核对栈单位、内核与内存模型（中断看门狗与关中断检测） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | ATtiny：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同 | 列出中断源表并按 ATtiny 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | ATtiny：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号） | 按 ATtiny 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | ATtiny：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Power-down 下 WDT/PCINT/INT0 可唤醒 | 对照 ATtiny 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | ATtiny：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATtiny 512 B–1 KB SRAM（按型号）），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 把 STM32F1 静态配置迁移到 ATtiny 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-002 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 中断看门狗与关中断检测
#include "stm32f1xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-002
// 主题: 中断看门狗与关中断检测
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/wdt.h>
void r06_wdt_init(void) {
    wdt_enable(WDTO_2S);
    wdt_reset();
}
ISR(WDT_vect) {
    /* 仅在看门狗中断模式启用时进入；按 DS 清标志/处理 */
}
```

## 使用与核验建议

联调 STM32F1 ↔ ATtiny（STM32F1 ↔ ATtiny）的「中断看门狗与关中断检测」前，先读清 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 MCUSR 获取并清零 WDRF 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-002-cross-porting-porting-watchdog）。 本页给出从 STM32F1 平台迁到 ATtiny 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-cross-porting-porting-watchdog）。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本表 R06-002-cross-porting-porting-watchdog 观察项）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）（本篇 R06-002-cross-porting-porting-watchdog 观察项）。
- 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）（本篇 R06-002-cross-porting-porting-watchdog 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 SMCR / MCUCR（睡眠模式与看门狗唤醒） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-002-cross-porting-porting-watchdog）。
- 版本边界：R06-002-cross-porting-porting-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-porting-porting-watchdog）。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATtiny 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 MCUSR 读取并清零 WDRF 的目标接口差异（R06-002-cross-porting-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） 改写为目标侧 fuse 高位（WDTON 常开看门狗选项，按型号），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-cross-porting-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_WWDG_EarlyWakeupCallback() 改写为目标侧 cli() / sei()（配置 WDTCSR 解锁时序），重写任务/队列/信号量/定时器/中断/看门狗与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 的错误恢复（R06-002-cross-porting-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-cross-porting-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATtiny 版本、实测数据与遗留差异（R06-002-cross-porting-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「中断看门狗与关中断检测」在 SMCR / MCUCR（睡眠模式与看门狗唤醒） 上搭建最小测试，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并查验 `MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）` 的读回值（R06-002-cross-porting-porting-watchdog）。
- 任务 B：以 MCUSR 获取并清零 WDRF 作交叉查验，对照 `SREG（I 位，中断模式喂狗时）` 与 `ATtiny85 PB2（SCK/SCL/INT0）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-porting-porting-watchdog）。
- 任务 C：构造「avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-porting-porting-watchdog）。
- 验收记录：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-cross-porting-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 中断看门狗与关中断检测 | 域: 看门狗与复位安全 | 焦点: SMCR / MCUCR（睡眠模式与看门狗唤醒）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U hfuse:r:-:h
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ISP/UART 下载口（保留复位前日志）；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | fuse 高位（WDTON 常开看门狗选项，按型号） / 普通 GPIO 喂狗心跳测试点 的复用、电平、调试口与时钟约束 | R06-002-P827 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 5 ms；超时示例 2679 ms | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / SREG（I 位，中断模式喂狗时）；示例位域 0x40，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-002-R656 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 924 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T261 |
| 保护/恢复与错误项 | 错误示例：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E076 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | STM32F1 ↔ ATtiny；保留日志/波形/寄存器读回与版本 | R06-002-C264 |

- 本页核对顺序：ISP/UART 下载口（保留复位前日志） → WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） → 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-porting-porting-watchdog）。
- 本页唯一编号：R06-002-cross-porting-porting-watchdog-6546；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（本页 R06-002-cross-porting-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-002-cross-porting-porting-watchdog-S1-1995 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-002-cross-porting-porting-watchdog-S2-8087 |
| 快照 3（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-cross-porting-porting-watchdog-S3-6140 |
| 快照 4（看门狗与复位安全） | 5V 电源去耦 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-002-cross-porting-porting-watchdog-S4-9820 |
| 快照 5（看门狗与复位安全） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p t85 -U hfuse:r:-:h` | R06-002-cross-porting-porting-watchdog-S5-4124 |
| 快照 6（看门狗与复位安全） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-002-cross-porting-porting-watchdog-S6-1094 |
| 快照 7（看门狗与复位安全） | ATtiny85 PB2（SCK/SCL/INT0） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-cross-porting-porting-watchdog-S7-0966 |
| 快照 8（看门狗与复位安全） | ATtiny85 PB3（XTAL1/普通 IO） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-002-cross-porting-porting-watchdog-S8-9823 |
| 快照 9（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-002-cross-porting-porting-watchdog-S9-1194 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-cross-porting-porting-watchdog-S10-9783 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2672ms PRESC=13 RELOAD=613 RST=0xB4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V287 |
| V2 | `WDT=IWDG-0 TIMEOUT=2785ms PRESC=49 RELOAD=3384 RST=0x0F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V494 |
| V3 | `WDT=IWDG-1 TIMEOUT=613ms PRESC=160 RELOAD=1085 RST=0xE7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V259 |
| V4 | `WDT=IWDG-1 TIMEOUT=1384ms PRESC=61 RELOAD=3286 RST=0xC1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V254 |
| V5 | `WDT=IWDG-0 TIMEOUT=3085ms PRESC=162 RELOAD=3205 RST=0x23` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V384 |
| V6 | `WDT=IWDG-1 TIMEOUT=2286ms PRESC=29 RELOAD=1436 RST=0x50` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V864 |
| V7 | `WDT=IWDG-2 TIMEOUT=1205ms PRESC=64 RELOAD=790 RST=0xB8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V194 |
| V8 | `WDT=IWDG-1 TIMEOUT=436ms PRESC=66 RELOAD=133 RST=0xE7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V977 |
| V9 | `WDT=IWDG-0 TIMEOUT=2790ms PRESC=93 RELOAD=2915 RST=0xCE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V904 |
| V10 | `WDT=IWDG-2 TIMEOUT=2133ms PRESC=183 RELOAD=3021 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V483 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-002-cross-porting-porting-watchdog）：适用 STM32F1 ↔ ATtiny，主题「中断看门狗与关中断检测」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-porting-porting-003.md)
- [上一轮同类速查表 R05](./r05-cross-porting-porting-002.md)
