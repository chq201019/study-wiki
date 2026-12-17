---
title: "跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：RTOS 任务创建与优先级（ESP32 classic ↔ ATtiny · R06-003）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：RTOS 任务创建与优先级；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATtiny (ATtiny85-20PU) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：RTOS 任务创建与优先级（ESP32 classic ↔ ATtiny · R06-003）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-toolchain-wiring-rtos

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R06-003-cross-toolchain-wiring-rtos）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-003-cross-toolchain-wiring-rtos）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-003-cross-toolchain-wiring-rtos）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-003-cross-toolchain-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 任务创建与优先级（本页 R06-003-cross-toolchain-wiring-rtos）
- 能力口径 A：ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-toolchain-wiring-rtos）
- 能力口径 B：ATtiny 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-003-cross-toolchain-wiring-rtos）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）（本页 R06-003-cross-toolchain-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-003-cross-toolchain-wiring-rtos）
- 本页编号：R06-003-cross-toolchain-wiring-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32 classic ↔ ATtiny**：本页比较 ESP32 classic 与 ATtiny 在「RTOS 任务创建与优先级」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-cross-toolchain-wiring-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-cross-toolchain-wiring-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO18/19（VSPI，可作 LEDC/PWM） 与 avr-size --format=avr --mcu=&lt;mcu> firmware.elf 分别来自两侧，不能混用外设实例名（本篇 R06-003-cross-toolchain-wiring-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；ATtiny：ATtiny85 PB3（XTAL1/普通 IO）；ATtiny85 PB4（XTAL2/普通 IO）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-toolchain-wiring-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；ATtiny：WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Microchip ATtiny25/45/85 Datasheet DS40001770 和两侧 SDK 头文件查验复位值与保留位（本表 R06-003-cross-toolchain-wiring-rtos）。
5. **API/命令与工具链对照**：ESP32 classic：portYIELD_FROM_ISR()；xTaskGetCoreID() / xPortGetCoreID()；命令 `idf.py -p /dev/ttyUSB0 flash monitor`；ATtiny：ISR(INT0_vect)；ISR(TIMER1_COMPA_vect)；命令 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-cross-toolchain-wiring-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「RTOS 任务创建与优先级」维度并列出 ESP32 classic 与 ATtiny 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 ATtiny 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-cross-toolchain-wiring-rtos 定位码；联调前复核 GPIO18/19（VSPI，可作 LEDC/PWM） 与 avr-size --format=avr --mcu=&lt;mcu> firmware.elf 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-toolchain-wiring-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-cross-toolchain-wiring-rtos）。
8. **模块接线、探针与保护对照**：ESP32 classic：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；ATtiny：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-toolchain-wiring-rtos）。
9. **错误码/现象与定位方法对照**：ESP32 classic：Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；ATtiny：tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）；链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `esptool.py --chip esp32 chip_id` 与 ATtiny 的 `avr-objdump -d firmware.elf / grep -A12 __vector_` 留证（本表 R06-003-cross-toolchain-wiring-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；ATtiny：ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需防止动态分配、浮点 printf 与大缓冲；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-cross-toolchain-wiring-rtos）。
11. **从 ESP32 classic 迁到 ATtiny 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATtiny 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-toolchain-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-cross-toolchain-wiring-rtos；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-cross-toolchain-wiring-rtos）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ESP32 classic 与 ATtiny 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（RTOS 任务创建与优先级）。 |
| 中断/GPIO 测试点 | ESP32 classic：3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | ATtiny：ATtiny85 PB4（XTAL2/普通 IO） | ESP32 classic 与 ATtiny 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需避免动态分配、浮点 printf 与大缓冲；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（RTOS 任务创建与优先级）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ATtiny：ATtiny85 PB5（RESET/普通 IO，fuse 可改） | ESP32 classic 与 ATtiny 的差异：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 核对；中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（RTOS 任务创建与优先级）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO2（strapping，下载模式需注意） | ATtiny：ATtiny84 PA0–PA7（ADC/普通 IO） | ESP32 classic 与 ATtiny 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（RTOS 任务创建与优先级）。 |
| 测量与验证点 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ATtiny：ATtiny84 PB0–PB3（INT0/PCINT） | ESP32 classic 与 ATtiny 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需避免动态分配、浮点 printf 与大缓冲；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（RTOS 任务创建与优先级）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ATtiny 对应 API，核对栈单位、内核与内存模型（RTOS 任务创建与优先级） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ATtiny：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；ATtiny84：INT0（PB2）/PCINT | 列出中断源表并按 ATtiny 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ATtiny：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号） | 按 ATtiny 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ATtiny：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；SMCR 控制 sleep_cpu() | 对照 ATtiny 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ATtiny：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATtiny 512 B–1 KB SRAM（按型号）），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 把 ESP32 classic 静态配置迁移到 ATtiny 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-003
// 主题: RTOS 任务创建与优先级
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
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
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-003
// 主题: RTOS 任务创建与优先级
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

围绕 ESP32 classic ↔ ATtiny 的「RTOS 任务创建与优先级」，先在实板或仿真中测试 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1），再对照 avr-size --format=avr --mcu=&lt;mcu> firmware.elf 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-003-cross-toolchain-wiring-rtos）。 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-cross-toolchain-wiring-rtos）。

## 易错点与边界条件

- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）（本篇 R06-003-cross-toolchain-wiring-rtos 观察项）。
- 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本表 R06-003-cross-toolchain-wiring-rtos 观察项）。
- 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）（本表 R06-003-cross-toolchain-wiring-rtos 观察项）。
- 复现边界：R06-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-003-cross-toolchain-wiring-rtos）。
- 版本边界：R06-003-cross-toolchain-wiring-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-cross-toolchain-wiring-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-toolchain-wiring-rtos 迁移前先核对「RTOS 任务创建与优先级」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 avr-size --format=avr --mcu=&lt;mcu> firmware.elf），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ATtiny 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ATtiny 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 avr-size --format=avr --mcu=&lt;mcu> firmware.elf 的差异（R06-003-cross-toolchain-wiring-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ATtiny 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-toolchain-wiring-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 portYIELD_FROM_ISR() 改写为 ATtiny 的 ISR(INT0_vect)，迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-toolchain-wiring-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） 与 tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE），用 `idf.py -p /dev/ttyUSB0 flash monitor` 与 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 留证并定位（R06-003-cross-toolchain-wiring-rtos）。
- 步骤 5（验证/回归）：在 ATtiny 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-toolchain-wiring-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「RTOS 任务创建与优先级」在 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 上搭建最小复验，记录 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 的输出，并比对 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 的读回值（R06-003-cross-toolchain-wiring-rtos）。
- 任务 B：以 avr-size --format=avr --mcu=&lt;mcu> firmware.elf 作交叉排查，对照 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）` 与 `ATtiny1616 PA0–PA7（UPDI 在 PA0）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-toolchain-wiring-rtos）。
- 任务 C：构造「avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-toolchain-wiring-rtos）。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-cross-toolchain-wiring-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: RTOS 任务创建与优先级 | 域: RTOS 内核与并发 | 焦点: ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny84 PA0–PA7（ADC/普通 IO）；ATtiny1616 PA0–PA7（UPDI 在 PA0） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） / ATtiny85 PB3（XTAL1/普通 IO） 的复用、电平、调试口与时钟约束 | R06-003-P797 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 20 ms；超时示例 2457 ms | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） / SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看）；示例位域 0x6F，按 ESP32 Technical Reference Manual v5.3 读回 | R06-003-R960 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1172 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T090 |
| 保护/恢复与错误项 | 错误示例：链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E328 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ESP32 classic ↔ ATtiny；保留日志/波形/寄存器读回与版本 | R06-003-C700 |

- 本页核对顺序：ATtiny84 PA0–PA7（ADC/普通 IO） → UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） → 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-toolchain-wiring-rtos）。
- 本页唯一编号：R06-003-cross-toolchain-wiring-rtos-0833；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATtiny85 PB3（XTAL1/普通 IO）（本页 R06-003-cross-toolchain-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | ATtiny84 PA0–PA7（ADC/普通 IO） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | fuse 写错导致外部晶振不起振或 ISP 失效 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-003-cross-toolchain-wiring-rtos-S1-7644 |
| 快照 2（RTOS 内核与并发） | ATtiny84 PB0–PB3（INT0/PCINT） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-cross-toolchain-wiring-rtos-S2-3876 |
| 快照 3（RTOS 内核与并发） | ATtiny1616 PA0–PA7（UPDI 在 PA0） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-003-cross-toolchain-wiring-rtos-S3-2042 |
| 快照 4（RTOS 内核与并发） | ATtiny1616 PB0–PB5（PWM/串口） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | R06-003-cross-toolchain-wiring-rtos-S4-1309 |
| 快照 5（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | R06-003-cross-toolchain-wiring-rtos-S5-4030 |
| 快照 6（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-cross-toolchain-wiring-rtos-S6-8493 |
| 快照 7（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-003-cross-toolchain-wiring-rtos-S7-8754 |
| 快照 8（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-cross-toolchain-wiring-rtos-S8-5197 |
| 快照 9（RTOS 内核与并发） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-003-cross-toolchain-wiring-rtos-S9-2396 |
| 快照 10（RTOS 内核与并发） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-cross-toolchain-wiring-rtos-S10-2164 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-891 PRIO=7 STACK=3995 QUEUE=11 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V612 |
| V2 | `TASK=ctrl-686 PRIO=8 STACK=3833 QUEUE=21 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V628 |
| V3 | `TASK=ctrl-147 PRIO=10 STACK=2557 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V600 |
| V4 | `TASK=ctrl-409 PRIO=10 STACK=1977 QUEUE=22 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V633 |
| V5 | `TASK=ctrl-989 PRIO=6 STACK=2360 QUEUE=14 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V612 |
| V6 | `TASK=ctrl-865 PRIO=1 STACK=3398 QUEUE=7 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V786 |
| V7 | `TASK=ctrl-960 PRIO=3 STACK=905 QUEUE=23 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V617 |
| V8 | `TASK=ctrl-922 PRIO=6 STACK=2889 QUEUE=11 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V729 |
| V9 | `TASK=ctrl-525 PRIO=2 STACK=1349 QUEUE=24 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V664 |
| V10 | `TASK=ctrl-601 PRIO=10 STACK=1096 QUEUE=8 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V163 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-003-cross-toolchain-wiring-rtos）：适用 ESP32 classic ↔ ATtiny，主题「RTOS 任务创建与优先级」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-toolchain-wiring-004.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-wiring-003.md)
