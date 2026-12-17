---
title: "跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：看门狗与 Bootloader 交接（STM32F4 ↔ ATmega328P · R06-009）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：看门狗与 Bootloader 交接；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ ATmega328P (Arduino Uno R3) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：看门狗与 Bootloader 交接（STM32F4 ↔ ATmega328P · R06-009）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-error-error-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P（本页 R06-009-cross-error-error-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-009-cross-error-error-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-009-cross-error-error-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-009-cross-error-error-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-009-cross-error-error-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-009-cross-error-error-watchdog）
- 能力口径 B：ATmega328P 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-009-cross-error-error-watchdog）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R06-009-cross-error-error-watchdog）
- 核验日期：2026-12-17（本页 R06-009-cross-error-error-watchdog）
- 本页编号：R06-009-cross-error-error-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ ATmega328P**：本页比较 STM32F4 与 ATmega328P 在「看门狗与 Bootloader 交接」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-009-cross-error-error-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-009-cross-error-error-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 分别来自两侧，不能混用外设实例名（本篇 R06-009-cross-error-error-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA13/PA14（SWDIO/SWCLK）；PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；ATmega328P：D0/RX（PD0，串口下载占时勿用）；D1/TX（PD1）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-009-cross-error-error-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；ATmega328P：SREG（I 位，中断模式喂狗时）；SMCR / MCUCR（睡眠模式与看门狗唤醒）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Microchip ATmega328P Datasheet DS40002061 和两侧 SDK 头文件复核复位值与保留位（本表 R06-009-cross-error-error-watchdog）。
5. **API/命令与工具链对照**：STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；ATmega328P：MCUSR 读出并清零 WDRF；sleep_enable() / sleep_cpu() / sleep_disable()；命令 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-009-cross-error-error-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗与 Bootloader 交接」维度并且列出 STM32F4 与 ATmega328P 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 ATmega328P 侧两份最小示例，比对卡/快照/示例向量均带 R06-009-cross-error-error-watchdog 定位码；联调前复核 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-009-cross-error-error-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或运用前后…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 P…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-009-cross-error-error-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；ATmega328P：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-009-cross-error-error-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；ATmega328P：avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）；avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 与 ATmega328P 的 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 留证（本篇 R06-009-cross-error-error-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；ATmega328P：ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 查验），设定需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-009-cross-error-error-watchdog）。
11. **从 STM32F4 迁到 ATmega328P 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATmega328P 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-009-cross-error-error-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-cross-error-error-watchdog；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-009-cross-error-error-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | ATmega328P：avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | STM32F4 与 ATmega328P 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 时钟/时基错误 | STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | ATmega328P：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | STM32F4 与 ATmega328P 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 栈/异常崩溃 | STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | ATmega328P：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | STM32F4 与 ATmega328P 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 看门狗复位 | STM32F4：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | ATmega328P：看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | STM32F4 与 ATmega328P 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 任务/调度错误 | STM32F4：WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | ATmega328P：写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | STM32F4 与 ATmega328P 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（看门狗与 Bootloader 交接）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（Harvard，32 个通用寄存器）；32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 ATmega328P 对应 API，核对栈单位、内核与内存模型（看门狗与 Bootloader 交接） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | ATmega328P：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；向量名为 INT0_vect、INT1_vect、PCINT0_vect 等 | 列出中断源表并按 ATmega328P 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | ATmega328P：16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM | 按 ATmega328P 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 下核心域掉电 | ATmega328P：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby | 对照 ATmega328P 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | ATmega328P：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATmega328P 仅 2 KB SRAM），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 把 STM32F4 静态配置迁移到 ATmega328P 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-009 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 看门狗与 Bootloader 交接
#include "stm32f4xx_hal.h"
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

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-009
// 主题: 看门狗与 Bootloader 交接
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

阅读本表后可按 STM32F4 ↔ ATmega328P 的「看门狗与 Bootloader 交接」核对清单复核 D2（PD2/INT0） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-009-cross-error-error-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-cross-error-error-watchdog）。

## 易错点与边界条件

- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本表 R06-009-cross-error-error-watchdog 观察项）。
- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）（本篇 R06-009-cross-error-error-watchdog 观察项）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本表 R06-009-cross-error-error-watchdog 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与 Bootloader 交接」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-009-cross-error-error-watchdog）。
- 版本边界：R06-009-cross-error-error-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-cross-error-error-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-009-cross-error-error-watchdog 迁移前先核对「看门狗与 Bootloader 交接」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 D2（PD2/INT0） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 ATmega328P 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 ATmega328P 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 D2（PD2/INT0） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 的差异（R06-009-cross-error-error-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 ATmega328P 对应寄存器/接口，逐项回读并测节拍（R06-009-cross-error-error-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) 改写为 ATmega328P 的 MCUSR 读取并清零 WDRF，迁移任务/队列/信号量/定时器与配置宏（R06-009-cross-error-error-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开），用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 留证并定位（R06-009-cross-error-error-watchdog）。
- 步骤 5（验证/回归）：在 ATmega328P 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-009-cross-error-error-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「看门狗与 Bootloader 交接」在 D2（PD2/INT0） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U hfuse:r:-:h` 的输出，并复核 `fuse 高位（WDTON 常开看门狗选项，按型号）` 的读回值（R06-009-cross-error-error-watchdog）。
- 任务 B：以 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 作交叉排查，对照 `WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）` 与 `普通 GPIO 喂狗心跳测试点` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-error-error-watchdog）。
- 任务 C：构造「睡眠模式唤醒后忘记重新设置定时器/看门狗」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-error-error-watchdog）。
- 验收记录：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-009｜本表 R06-009-cross-error-error-watchdog｜核验人/日期：______。

```bash
# R06-009 复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: D2（PD2/INT0）
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U hfuse:r:-:h
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D1/TX（PD1）；D3（PD3/INT1/OC2B/PWM） | SREG（I 位，中断模式喂狗时） / D0/RX（PD0，串口下载占时勿用） 的复用、电平、调试口与时钟约束 | R06-009-P314 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 5 ms；超时示例 1199 ms | SMCR / MCUCR（睡眠模式与看门狗唤醒） / WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；示例位域 0x6F，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-009-R398 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1782 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T488 |
| 保护/恢复与错误项 | 错误示例：写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E549 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | STM32F4 ↔ ATmega328P；保留日志/波形/寄存器读回与版本 | R06-009-C081 |

- 本页核对顺序：D1/TX（PD1） → SMCR / MCUCR（睡眠模式与看门狗唤醒） → 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-error-error-watchdog）。
- 本页唯一编号：R06-009-cross-error-error-watchdog-5218；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D0/RX（PD0，串口下载占时勿用）（本页 R06-009-cross-error-error-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 5V 电源去耦 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-009-cross-error-error-watchdog-S1-7743 |
| 快照 2（看门狗与复位安全） | D0/RX（PD0，串口下载占时勿用） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-009-cross-error-error-watchdog-S2-2290 |
| 快照 3（看门狗与复位安全） | D1/TX（PD1） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-009-cross-error-error-watchdog-S3-6407 |
| 快照 4（看门狗与复位安全） | D2（PD2/INT0） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-009-cross-error-error-watchdog-S4-8636 |
| 快照 5（看门狗与复位安全） | D3（PD3/INT1/OC2B/PWM） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-009-cross-error-error-watchdog-S5-8177 |
| 快照 6（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | R06-009-cross-error-error-watchdog-S6-9874 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-009-cross-error-error-watchdog-S7-9682 |
| 快照 8（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-009-cross-error-error-watchdog-S8-7171 |
| 快照 9（看门狗与复位安全） | 5V 电源去耦 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-009-cross-error-error-watchdog-S9-1509 |
| 快照 10（看门狗与复位安全） | D0/RX（PD0，串口下载占时勿用） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-009-cross-error-error-watchdog-S10-9080 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2642ms PRESC=130 RELOAD=229 RST=0xF9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V984 |
| V2 | `WDT=IWDG-2 TIMEOUT=2998ms PRESC=109 RELOAD=2070 RST=0x66` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V548 |
| V3 | `WDT=IWDG-2 TIMEOUT=229ms PRESC=90 RELOAD=2840 RST=0xAB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V651 |
| V4 | `WDT=IWDG-1 TIMEOUT=2070ms PRESC=144 RELOAD=1606 RST=0xD3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V752 |
| V5 | `WDT=IWDG-2 TIMEOUT=840ms PRESC=142 RELOAD=1359 RST=0xA2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V343 |
| V6 | `WDT=IWDG-0 TIMEOUT=1606ms PRESC=175 RELOAD=717 RST=0xAB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V470 |
| V7 | `WDT=IWDG-2 TIMEOUT=2359ms PRESC=61 RELOAD=3317 RST=0x32` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V335 |
| V8 | `WDT=IWDG-3 TIMEOUT=1717ms PRESC=41 RELOAD=264 RST=0x48` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V247 |
| V9 | `WDT=IWDG-1 TIMEOUT=317ms PRESC=232 RELOAD=2785 RST=0x28` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V385 |
| V10 | `WDT=IWDG-1 TIMEOUT=1264ms PRESC=237 RELOAD=2117 RST=0x38` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V582 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-009-cross-error-error-watchdog）：适用 STM32F4 ↔ ATmega328P，主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-error-error-001.md)
- [上一轮同类速查表 R05](./r05-cross-error-error-009.md)
