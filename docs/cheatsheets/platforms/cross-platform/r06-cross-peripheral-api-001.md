---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：中断看门狗与关中断检测（STM32F4 ↔ ATtiny · R06-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：中断看门狗与关中断检测；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ ATtiny (ATtiny85-20PU) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：中断看门狗与关中断检测（STM32F4 ↔ ATtiny · R06-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-peripheral-api-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny（本页 R06-001-cross-peripheral-api-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-001-cross-peripheral-api-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-001-cross-peripheral-api-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-001-cross-peripheral-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗与关中断检测（本页 R06-001-cross-peripheral-api-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-cross-peripheral-api-watchdog）
- 能力口径 B：ATtiny 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-001-cross-peripheral-api-watchdog）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R06-001-cross-peripheral-api-watchdog）
- 核验日期：2026-12-17（本页 R06-001-cross-peripheral-api-watchdog）
- 本页编号：R06-001-cross-peripheral-api-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ ATtiny**：本页比较 STM32F4 与 ATtiny 在「中断看门狗与关中断检测」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-001-cross-peripheral-api-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-001-cross-peripheral-api-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设置） 与 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() 分别来自两侧，不能混用外设实例名（本篇 R06-001-cross-peripheral-api-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；PA13/PA14（SWDIO/SWCLK）；ATtiny：5V 电源去耦；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-cross-peripheral-api-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC_APB1ENR；IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；ATtiny：WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Microchip ATtiny25/45/85 Datasheet DS40001770 和两侧 SDK 头文件比对复位值与保留位（本表 R06-001-cross-peripheral-api-watchdog）。
5. **API/命令与工具链对照**：STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；__HAL_RCC_CLEAR_RESET_FLAGS()；命令 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4`；ATtiny：wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；ISR(WDT_vect)；命令 `avr-size --format=avr --mcu=attiny85 firmware.elf`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-001-cross-peripheral-api-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「中断看门狗与关中断检测」维度并且列出 STM32F4 与 ATtiny 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 ATtiny 侧两份最小示例，比对卡/快照/示例向量均带 R06-001-cross-peripheral-api-watchdog 定位码；评审与测试时重点看 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定） 与 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-001-cross-peripheral-api-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-cross-peripheral-api-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；ATtiny：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-cross-peripheral-api-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：复位原因未清除导致启动逻辑反复进入错误分支；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；ATtiny：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码排查导致循环复位；睡眠模式唤醒后忘记重新设定定时器/看门狗；avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-gcc --version` 与 ATtiny 的 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 留证（本篇 R06-001-cross-peripheral-api-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；复位后读出 RCC->CSR 标志并清除，记录复位原因；ATtiny：ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 比对），设定需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早读出并清除 MCUSR.WDRF；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-cross-peripheral-api-watchdog）。
11. **从 STM32F4 迁到 ATtiny 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATtiny 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-cross-peripheral-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-cross-peripheral-api-watchdog；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-001-cross-peripheral-api-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | ATtiny：wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | STM32F4 与 ATtiny 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |
| 同步/队列 API | STM32F4：__HAL_RCC_CLEAR_RESET_FLAGS() | ATtiny：ISR(WDT_vect) | STM32F4 与 ATtiny 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |
| 定时/时钟 API | STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | ATtiny：MCUSR 读取并清零 WDRF | STM32F4 与 ATtiny 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |
| 中断/看门狗 API | STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | STM32F4 与 ATtiny 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |
| 错误处理/验证 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ATtiny：avrdude -c usbasp -p t85 -U hfuse:r:-:h | STM32F4 与 ATtiny 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（中断看门狗与关中断检测）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 ATtiny 对应 API，核对栈单位、内核与内存模型（中断看门狗与关中断检测） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | ATtiny：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；全局 sei() | 列出中断源表并按 ATtiny 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | ATtiny：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号） | 按 ATtiny 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；F4 的 Stop 进入前需配置 PWR_CR 并清 PWR_CSR.WU | ATtiny：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；低电压 BOD 配置与内部 RC 时钟精度需按 DS | 对照 ATtiny 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | ATtiny：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATtiny 512 B–1 KB SRAM（按型号）），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 把 STM32F4 静态配置迁移到 ATtiny 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 中断看门狗与关中断检测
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

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-001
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

本篇面向 STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）的「中断看门狗与关中断检测」场景，先锁定焦点接口 普通 GPIO 喂狗心跳测试点 与 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-001-cross-peripheral-api-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-cross-peripheral-api-watchdog）。

## 易错点与边界条件

- 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码核对导致循环复位（本表 R06-001-cross-peripheral-api-watchdog 观察项）。
- 睡眠模式唤醒后忘记重新设置定时器/看门狗（本篇 R06-001-cross-peripheral-api-watchdog 观察项）。
- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本表 R06-001-cross-peripheral-api-watchdog 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-cross-peripheral-api-watchdog）。
- 版本边界：R06-001-cross-peripheral-api-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-cross-peripheral-api-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-peripheral-api-watchdog 迁移前先核对「中断看门狗与关中断检测」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 普通 GPIO 喂狗心跳测试点 与 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 ATtiny 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 ATtiny 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 普通 GPIO 喂狗心跳测试点 与 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() 的差异（R06-001-cross-peripheral-api-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 ATtiny 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-peripheral-api-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) 改写为 ATtiny 的 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-peripheral-api-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 复位原因未清除导致启动逻辑反复进入错误分支 与 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位，用 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 与 `avr-size --format=avr --mcu=attiny85 firmware.elf` 留证并定位（R06-001-cross-peripheral-api-watchdog）。
- 步骤 5（验证/回归）：在 ATtiny 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-peripheral-api-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「中断看门狗与关中断检测」在 普通 GPIO 喂狗心跳测试点 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `SREG（I 位，中断模式喂狗时）` 的读回值（R06-001-cross-peripheral-api-watchdog）。
- 任务 B：以 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() 作交叉核对，对照 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 与 `RESET 复位引脚（看门狗复位观测）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-peripheral-api-watchdog）。
- 任务 C：构造「写 WDTCSR 未按 WDCE+WDE 四周期时序导致设定不生效」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p t85 -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-peripheral-api-watchdog）。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-cross-peripheral-api-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: 中断看门狗与关中断检测 | 域: 看门狗与复位安全 | 焦点: 普通 GPIO 喂狗心跳测试点
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB2（SCK/SCL/INT0） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / 5V 电源去耦 的复用、电平、调试口与时钟约束 | R06-001-P585 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 4 ms；超时示例 2405 ms | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） / SMCR / MCUCR（睡眠模式与看门狗唤醒）；示例位域 0x53，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R616 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2993 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T890 |
| 保护/恢复与错误项 | 错误示例：avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E039 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | STM32F4 ↔ ATtiny；保留日志/波形/寄存器读回与版本 | R06-001-C210 |

- 本页核对顺序：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） → MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） → avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-peripheral-api-watchdog）。
- 本页唯一编号：R06-001-cross-peripheral-api-watchdog-5963；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 5V 电源去耦（本页 R06-001-cross-peripheral-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p t85 -U hfuse:r:-:h` | R06-001-cross-peripheral-api-watchdog-S1-5513 |
| 快照 2（看门狗与复位安全） | 5V 电源去耦 | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-001-cross-peripheral-api-watchdog-S2-7209 |
| 快照 3（看门狗与复位安全） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-cross-peripheral-api-watchdog-S3-1534 |
| 快照 4（看门狗与复位安全） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-001-cross-peripheral-api-watchdog-S4-0777 |
| 快照 5（看门狗与复位安全） | ATtiny85 PB2（SCK/SCL/INT0） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-001-cross-peripheral-api-watchdog-S5-2999 |
| 快照 6（看门狗与复位安全） | ATtiny85 PB3（XTAL1/普通 IO） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-cross-peripheral-api-watchdog-S6-9558 |
| 快照 7（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-001-cross-peripheral-api-watchdog-S7-4535 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p t85 -U hfuse:r:-:h` | R06-001-cross-peripheral-api-watchdog-S8-3585 |
| 快照 9（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-001-cross-peripheral-api-watchdog-S9-6775 |
| 快照 10（看门狗与复位安全） | 5V 电源去耦 | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-cross-peripheral-api-watchdog-S10-6567 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=787ms PRESC=172 RELOAD=2412 RST=0x7D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V233 |
| V2 | `WDT=IWDG-3 TIMEOUT=1612ms PRESC=68 RELOAD=1295 RST=0xBF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V690 |
| V3 | `WDT=IWDG-0 TIMEOUT=1412ms PRESC=227 RELOAD=218 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V056 |
| V4 | `WDT=IWDG-0 TIMEOUT=1295ms PRESC=246 RELOAD=1349 RST=0xD5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V650 |
| V5 | `WDT=IWDG-3 TIMEOUT=1218ms PRESC=185 RELOAD=3170 RST=0xC7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V918 |
| V6 | `WDT=IWDG-2 TIMEOUT=1349ms PRESC=226 RELOAD=3921 RST=0xF6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V803 |
| V7 | `WDT=IWDG-1 TIMEOUT=2170ms PRESC=205 RELOAD=1905 RST=0x9E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V071 |
| V8 | `WDT=IWDG-2 TIMEOUT=1921ms PRESC=9 RELOAD=2029 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V487 |
| V9 | `WDT=IWDG-1 TIMEOUT=1905ms PRESC=237 RELOAD=2415 RST=0x6D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V343 |
| V10 | `WDT=IWDG-1 TIMEOUT=1029ms PRESC=19 RELOAD=1796 RST=0x4B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V414 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-001-cross-peripheral-api-watchdog）：适用 STM32F4 ↔ ATtiny，主题「中断看门狗与关中断检测」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-peripheral-api-002.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-api-001.md)
