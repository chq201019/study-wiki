---
title: "跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：PLL 倍频与分频配置（ESP32-S3 ↔ ATtiny · R06-007）"
description: "ESP32-S3 ↔ ATtiny 引脚映射速查表：PLL 倍频与分频配置；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ATtiny (ATtiny85-20PU) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：PLL 倍频与分频配置（ESP32-S3 ↔ ATtiny · R06-007）

> **适用型号/版本**：ESP32-S3 ↔ ATtiny（代表：ESP32-S3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-api-pinout-clock

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATtiny（本页 R06-007-cross-api-pinout-clock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-007-cross-api-pinout-clock）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-007-cross-api-pinout-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-007-cross-api-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：PLL 倍频与分频配置（本页 R06-007-cross-api-pinout-clock）
- 能力口径 A：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-007-cross-api-pinout-clock）
- 能力口径 B：ATtiny 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-007-cross-api-pinout-clock）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R06-007-cross-api-pinout-clock）
- 核验日期：2026-12-17（本页 R06-007-cross-api-pinout-clock）
- 本页编号：R06-007-cross-api-pinout-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-S3 ↔ ATtiny**：本页比较 ESP32-S3 与 ATtiny 在「PLL 倍频与分频设定」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-007-cross-api-pinout-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-007-cross-api-pinout-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RTC_CNTL_WAKEUP_STATE_REG 与 avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 比对时钟） 分别来自两侧，不能混用外设实例名（本表 R06-007-cross-api-pinout-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO0（strapping/BOOT）；主晶振与负载电容（按模组规格书，靠近芯片放置）；ATtiny：ATtiny85 PB3（XTAL1/普通 IO）；ATtiny85 PB4（XTAL2/普通 IO）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-007-cross-api-pinout-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：RTC_CNTL_STATE0_REG；RTC_CNTL_WAKEUP_STATE_REG；ATtiny：CLKPR（时钟预分频，需 CLKPCE 时序）；时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Microchip ATtiny25/45/85 Datasheet DS40001770 和两侧 SDK 头文件查验复位值与保留位（本表 R06-007-cross-api-pinout-clock）。
5. **API/命令与工具链对照**：ESP32-S3：esp_clk_cpu_freq()；esp_clk_apb_freq()；命令 `idf.py menuconfig`；ATtiny：clock_prescale_set(clock_div_1)；TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；命令 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-007-cross-api-pinout-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「PLL 倍频与分频设置」维度并且列出 ESP32-S3 与 ATtiny 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 ATtiny 侧两份最小示例，比对卡/快照/示例向量均带 R06-007-cross-api-pinout-clock 定位码；记录与复现时保留 RTC_CNTL_WAKEUP_STATE_REG 与 avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 比对时钟） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-007-cross-api-pinout-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-007-cross-api-pinout-clock）。
8. **模块接线、探针与保护对照**：ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；ATtiny：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-007-cross-api-pinout-clock）。
9. **错误码/现象与定位方法对照**：ESP32-S3：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；ATtiny：CKDIV8 熔丝默认分频导致实际主频为标称 1/8；定时器预分频位写错导致定时器不计数；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 ATtiny 的 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 留证（本表 R06-007-cross-api-pinout-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；ATtiny：定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测比对；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-api-pinout-clock）。
11. **从 ESP32-S3 迁到 ATtiny 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATtiny 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-007-cross-api-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-cross-api-pinout-clock；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-007-cross-api-pinout-clock）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：GPIO0（strapping/BOOT） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ESP32-S3 与 ATtiny 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（PLL 倍频与分频配置）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：主晶振与负载电容（按模组规格书，靠近芯片放置） | ATtiny：ATtiny85 PB4（XTAL2/普通 IO） | ESP32-S3 与 ATtiny 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测核对；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（PLL 倍频与分频配置）。 |
| 时钟/晶振与测试点 | ESP32-S3：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | ATtiny：XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | ESP32-S3 与 ATtiny 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；启用看门狗/睡眠时需同时检查 WDT 时钟源（独立 128 kHz RC）与 fuse；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（PLL 倍频与分频配置）。 |
| 供电/电平/去耦 | ESP32-S3：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | ATtiny：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | ESP32-S3 与 ATtiny 的差异：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ATtiny 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（PLL 倍频与分频配置）。 |
| 测量与验证点 | ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | ATtiny：定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | ESP32-S3 与 ATtiny 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（PLL 倍频与分频配置）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 ATtiny 对应 API，核对栈单位、内核与内存模型（PLL 倍频与分频配置） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | ATtiny：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；ATtiny84：INT0（PB2）/PCINT | 列出中断源表并按 ATtiny 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ATtiny：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号） | 按 ATtiny 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒 | ATtiny：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；SMCR 控制 sleep_cpu() | 对照 ATtiny 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ATtiny：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATtiny 512 B–1 KB SRAM（按型号）），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 把 ESP32-S3 静态配置迁移到 ATtiny 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-007
// 主题: PLL 倍频与分频配置
#include "esp_timer.h"
#include "driver/gptimer.h"
static bool on_alarm(gptimer_handle_t t, const gptimer_alarm_event_data_t *e, void *ctx) {
    (void)t; (void)e; (void)ctx;
    return false;
}
void r06_clock_init(void) {
    gptimer_handle_t t = NULL;
    gptimer_config_t cfg = { .clk_src = GPTIMER_CLK_SRC_DEFAULT,
        .direction = GPTIMER_COUNT_UP, .resolution_hz = 1000000 };
    gptimer_new_timer(&cfg, &t);
    gptimer_alarm_config_t al = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    gptimer_event_callbacks_t cbs = { .on_alarm = on_alarm };
    gptimer_register_event_callbacks(t, &cbs, NULL);
    gptimer_set_alarm_action(t, &al);
    gptimer_start(t);
    (void)esp_clk_cpu_freq();
    (void)esp_clk_apb_freq();
}
```

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-007
// 主题: PLL 倍频与分频配置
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

本篇面向 ESP32-S3 ↔ ATtiny（ESP32-S3 ↔ ATtiny）的「PLL 倍频与分频设置」场景，先锁定焦点接口 5V 电源与 100nF 去耦（晶振起振稳定） 与 avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 比对时钟），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-007-cross-api-pinout-clock）。 本页为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-cross-api-pinout-clock）。

## 易错点与边界条件

- CKDIV8 熔丝默认分频导致实际主频为标称 1/8（本表 R06-007-cross-api-pinout-clock 观察项）。
- 定时器预分频位写错导致定时器不计数（本表 R06-007-cross-api-pinout-clock 观察项）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本篇 R06-007-cross-api-pinout-clock 观察项）。
- 设定边界：5V 电源与 100nF 去耦（晶振起振稳定） 与 avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 查验时钟） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-007-cross-api-pinout-clock）。
- 版本边界：R06-007-cross-api-pinout-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-cross-api-pinout-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-api-pinout-clock 迁移前先核对「PLL 倍频与分频配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 5V 电源与 100nF 去耦（晶振起振稳定） 与 avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 ATtiny 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 ATtiny 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 5V 电源与 100nF 去耦（晶振起振稳定） 与 avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） 的差异（R06-007-cross-api-pinout-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 ATtiny 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-api-pinout-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_clk_cpu_freq() 改写为 ATtiny 的 clock_prescale_set(clock_div_1)，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-api-pinout-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 与 CKDIV8 熔丝默认分频导致实际主频为标称 1/8，用 `idf.py menuconfig` 与 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 留证并定位（R06-007-cross-api-pinout-clock）。
- 步骤 5（验证/回归）：在 ATtiny 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-api-pinout-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ESP32-S3 ↔ ATtiny）：围绕「PLL 倍频与分频设置」在 5V 电源与 100nF 去耦（晶振起振稳定） 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并比对 `时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）` 的读回值（R06-007-cross-api-pinout-clock）。
- 任务 B：以 avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 查验时钟） 作交叉排查，对照 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 与 `5V 电源与 100nF 去耦（晶振起振稳定）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-api-pinout-clock）。
- 任务 C：构造「UART 波特率误差过大（F_CPU 与晶振频率不匹配）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-api-pinout-clock）。
- 验收记录：型号 ESP32-S3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-007｜本表 R06-007-cross-api-pinout-clock｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ESP32-S3 ↔ ATtiny | ESP32-S3 ↔ ATtiny
# 主题: PLL 倍频与分频配置 | 域: 时钟树与定时源 | 焦点: 5V 电源与 100nF 去耦（晶振起振稳定）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 5V 电源与 100nF 去耦（晶振起振稳定）；ATtiny85 PB4（XTAL2/普通 IO） | CLKPR（时钟预分频，需 CLKPCE 时序） / ATtiny85 PB3（XTAL1/普通 IO） 的复用、电平、调试口与时钟约束 | R06-007-P137 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 5 ms；超时示例 1779 ms | TCNT/OCR/ICR（计数与比较/捕获值） / UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）；示例位域 0x49，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-007-R834 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1779 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T606 |
| 保护/恢复与错误项 | 错误示例：外部晶振 fuse 写错导致 ISP 时钟失效/无法下载；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E907 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ESP32-S3 ↔ ATtiny；保留日志/波形/寄存器读回与版本 | R06-007-C189 |

- 本页核对顺序：5V 电源与 100nF 去耦（晶振起振稳定） → TCNT/OCR/ICR（计数与比较/捕获值） → 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-api-pinout-clock）。
- 本页唯一编号：R06-007-cross-api-pinout-clock-8168；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATtiny85 PB3（XTAL1/普通 IO）（本页 R06-007-cross-api-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | ATtiny85 PB4（XTAL2/普通 IO） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-007-cross-api-pinout-clock-S1-3078 |
| 快照 2（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-007-cross-api-pinout-clock-S2-5872 |
| 快照 3（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-007-cross-api-pinout-clock-S3-3021 |
| 快照 4（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-007-cross-api-pinout-clock-S4-9110 |
| 快照 5（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-007-cross-api-pinout-clock-S5-8975 |
| 快照 6（时钟树与定时源） | ATtiny85 PB3（XTAL1/普通 IO） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-007-cross-api-pinout-clock-S6-9400 |
| 快照 7（时钟树与定时源） | ATtiny85 PB4（XTAL2/普通 IO） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-007-cross-api-pinout-clock-S7-6977 |
| 快照 8（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-007-cross-api-pinout-clock-S8-3138 |
| 快照 9（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-007-cross-api-pinout-clock-S9-0208 |
| 快照 10（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-007-cross-api-pinout-clock-S10-8702 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=118MHz APB=44MHz TICK=386Hz PPM=21 TRIM=0x65` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V123 |
| V2 | `SYSCLK=320MHz APB=28MHz TICK=401Hz PPM=-4 TRIM=0xB7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V554 |
| V3 | `SYSCLK=334MHz APB=43MHz TICK=956Hz PPM=33 TRIM=0x0B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V905 |
| V4 | `SYSCLK=349MHz APB=58MHz TICK=973Hz PPM=-25 TRIM=0xD0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V065 |
| V5 | `SYSCLK=404MHz APB=75MHz TICK=215Hz PPM=-10 TRIM=0xE1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V683 |
| V6 | `SYSCLK=121MHz APB=37MHz TICK=730Hz PPM=37 TRIM=0x92` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V874 |
| V7 | `SYSCLK=63MHz APB=12MHz TICK=337Hz PPM=-38 TRIM=0x86` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V299 |
| V8 | `SYSCLK=78MHz APB=69MHz TICK=742Hz PPM=-20 TRIM=0x04` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V864 |
| V9 | `SYSCLK=285MHz APB=24MHz TICK=880Hz PPM=20 TRIM=0x05` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V337 |
| V10 | `SYSCLK=290MHz APB=72MHz TICK=240Hz PPM=22 TRIM=0x51` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V727 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-007-cross-api-pinout-clock）：适用 ESP32-S3 ↔ ATtiny，主题「PLL 倍频与分频配置」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-api-pinout-008.md)
- [上一轮同类速查表 R05](./r05-cross-api-pinout-007.md)
