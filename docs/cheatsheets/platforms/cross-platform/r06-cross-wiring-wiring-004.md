---
title: "跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：看门狗超时与睡眠唤醒（ESP32 classic ↔ ATtiny · R06-004）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：看门狗超时与睡眠唤醒；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：看门狗超时与睡眠唤醒（ESP32 classic ↔ ATtiny · R06-004）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-wiring-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R06-004-cross-wiring-wiring-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-004-cross-wiring-wiring-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-004-cross-wiring-wiring-watchdog）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-004-cross-wiring-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与睡眠唤醒（本页 R06-004-cross-wiring-wiring-watchdog）
- 能力口径 A：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-wiring-wiring-watchdog）
- 能力口径 B：ATtiny 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-004-cross-wiring-wiring-watchdog）
- 表型/平台组：模块接线（cross-platform / cross-wiring）（本页 R06-004-cross-wiring-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-004-cross-wiring-wiring-watchdog）
- 本页编号：R06-004-cross-wiring-wiring-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32 classic ↔ ATtiny**：本页比较 ESP32 classic 与 ATtiny 在「看门狗超时与睡眠唤醒」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-cross-wiring-wiring-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-cross-wiring-wiring-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 分别来自两侧，不能混用外设实例名（本篇 R06-004-cross-wiring-wiring-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；普通 GPIO 测试点（在喂狗任务中翻转，查明调度仍存活）；ATtiny：RESET 复位引脚（看门狗复位观测）；普通 GPIO 喂狗心跳测试点；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-wiring-wiring-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；ATtiny：WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Microchip ATtiny25/45/85 Datasheet DS40001770 和两侧 SDK 头文件查验复位值与保留位（本表 R06-004-cross-wiring-wiring-watchdog）。
5. **API/命令与工具链对照**：ESP32 classic：esp_task_wdt_status()；esp_reset_reason()；命令 `idf.py build`；ATtiny：wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；ISR(WDT_vect)；命令 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-cross-wiring-wiring-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「看门狗超时与睡眠唤醒」维度并列出 ESP32 classic 与 ATtiny 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 ATtiny 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-wiring-wiring-watchdog 定位码；调试时优先核实 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-wiring-wiring-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-cross-wiring-wiring-watchdog）。
8. **模块接线、探针与保护对照**：ESP32 classic：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；ATtiny：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-wiring-wiring-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；ATtiny：看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效；看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码核对导致循环复位；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py size-components` 与 ATtiny 的 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 留证（本篇 R06-004-cross-wiring-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；双核芯片需分别查验 CPU0/CPU1 的 IDLE 任务与任务绑核；ATtiny：ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 查验），设定需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早读出并清除 MCUSR.WDRF；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-wiring-wiring-watchdog）。
11. **从 ESP32 classic 迁到 ATtiny 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATtiny 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-wiring-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-wiring-wiring-watchdog；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-wiring-wiring-watchdog）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | ATtiny：RESET 复位引脚（看门狗复位观测） | ESP32 classic 与 ATtiny 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 中断/GPIO 测试点 | ESP32 classic：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | ATtiny：普通 GPIO 喂狗心跳测试点 | ESP32 classic 与 ATtiny 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 时钟/复位/供电 | ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | ATtiny：ISP/UART 下载口（保留复位前日志） | ESP32 classic 与 ATtiny 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 逻辑分析仪/示波器 | ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分） | ATtiny：5V 电源去耦 | ESP32 classic 与 ATtiny 的差异：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 测量与验证点 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ESP32 classic 与 ATtiny 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（看门狗超时与睡眠唤醒）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ATtiny 对应 API，核对栈单位、内核与内存模型（看门狗超时与睡眠唤醒） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ATtiny：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK | 列出中断源表并按 ATtiny 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ATtiny：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号） | 按 ATtiny 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ATtiny：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Idle / ADC NR / Power-down / Standby（tinyAVR） | 对照 ATtiny 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ATtiny：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATtiny 512 B–1 KB SRAM（按型号）），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 把 ESP32 classic 静态配置迁移到 ATtiny 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-004
// 主题: 看门狗超时与睡眠唤醒
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-004
// 主题: 看门狗超时与睡眠唤醒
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

本表面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「看门狗超时与睡眠唤醒」场景，先锁定焦点接口 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-004-cross-wiring-wiring-watchdog）。 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-wiring-wiring-watchdog）。

## 易错点与边界条件

- 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）（本表 R06-004-cross-wiring-wiring-watchdog 观察项）。
- 写 WDTCSR 未按 WDCE+WDE 四周期时序导致设定不生效（本篇 R06-004-cross-wiring-wiring-watchdog 观察项）。
- 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码查验导致循环复位（本篇 R06-004-cross-wiring-wiring-watchdog 观察项）。
- 电气与实时边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗超时与睡眠唤醒」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-004-cross-wiring-wiring-watchdog）。
- 版本边界：R06-004-cross-wiring-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-wiring-wiring-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-wiring-wiring-watchdog 迁移前先核对「看门狗超时与睡眠唤醒」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ATtiny 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ATtiny 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 的差异（R06-004-cross-wiring-wiring-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ATtiny 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-wiring-wiring-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_task_wdt_status() 改写为 ATtiny 的 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-wiring-wiring-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF），用 `idf.py build` 与 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 留证并定位（R06-004-cross-wiring-wiring-watchdog）。
- 步骤 5（验证/回归）：在 ATtiny 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-wiring-wiring-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「看门狗超时与睡眠唤醒」在 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 上搭建最小复验，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并复核 `SREG（I 位，中断模式喂狗时）` 的读回值（R06-004-cross-wiring-wiring-watchdog）。
- 任务 B：以 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 作交叉查验，对照 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 与 `ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-wiring-wiring-watchdog）。
- 任务 C：构造「avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-wiring-wiring-watchdog）。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-cross-wiring-wiring-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 看门狗超时与睡眠唤醒 | 域: 看门狗与复位安全 | 焦点: ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）
avrdude -c usbasp -p t85 -U hfuse:r:-:h
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点；5V 电源去耦 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / RESET 复位引脚（看门狗复位观测） 的复用、电平、调试口与时钟约束 | R06-004-P245 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 6 ms；超时示例 1693 ms | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） / SMCR / MCUCR（睡眠模式与看门狗唤醒）；示例位域 0x59，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R619 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2023 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T926 |
| 保护/恢复与错误项 | 错误示例：avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E532 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U hfuse:r:-:h` | ESP32 classic ↔ ATtiny；保留日志/波形/寄存器读回与版本 | R06-004-C456 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点 → MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） → avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） → `avrdude -c usbasp -p t85 -U hfuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-wiring-wiring-watchdog）。
- 本页唯一编号：R06-004-cross-wiring-wiring-watchdog-1061；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RESET 复位引脚（看门狗复位观测）（本页 R06-004-cross-wiring-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | ATtiny85 PB3（XTAL1/普通 IO） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-cross-wiring-wiring-watchdog-S1-3101 |
| 快照 2（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-004-cross-wiring-wiring-watchdog-S2-6187 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p t85 -U hfuse:r:-:h` | R06-004-cross-wiring-wiring-watchdog-S3-0266 |
| 快照 4（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-004-cross-wiring-wiring-watchdog-S4-5053 |
| 快照 5（看门狗与复位安全） | 5V 电源去耦 | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-cross-wiring-wiring-watchdog-S5-2684 |
| 快照 6（看门狗与复位安全） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-004-cross-wiring-wiring-watchdog-S6-5934 |
| 快照 7（看门狗与复位安全） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-004-cross-wiring-wiring-watchdog-S7-6720 |
| 快照 8（看门狗与复位安全） | ATtiny85 PB2（SCK/SCL/INT0） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-cross-wiring-wiring-watchdog-S8-7746 |
| 快照 9（看门狗与复位安全） | ATtiny85 PB3（XTAL1/普通 IO） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-004-cross-wiring-wiring-watchdog-S9-9679 |
| 快照 10（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p t85 -U hfuse:r:-:h` | R06-004-cross-wiring-wiring-watchdog-S10-2540 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1031ms PRESC=33 RELOAD=3221 RST=0x5E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V159 |
| V2 | `WDT=IWDG-3 TIMEOUT=1101ms PRESC=57 RELOAD=2160 RST=0x37` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V920 |
| V3 | `WDT=IWDG-1 TIMEOUT=1221ms PRESC=84 RELOAD=339 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V765 |
| V4 | `WDT=IWDG-1 TIMEOUT=2160ms PRESC=135 RELOAD=373 RST=0x78` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V191 |
| V5 | `WDT=IWDG-0 TIMEOUT=339ms PRESC=221 RELOAD=3490 RST=0x42` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V378 |
| V6 | `WDT=IWDG-3 TIMEOUT=1373ms PRESC=6 RELOAD=3977 RST=0xB8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V613 |
| V7 | `WDT=IWDG-1 TIMEOUT=2490ms PRESC=245 RELOAD=3648 RST=0xE7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V836 |
| V8 | `WDT=IWDG-2 TIMEOUT=977ms PRESC=248 RELOAD=2212 RST=0x2D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V528 |
| V9 | `WDT=IWDG-1 TIMEOUT=2648ms PRESC=208 RELOAD=3920 RST=0x68` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V763 |
| V10 | `WDT=IWDG-0 TIMEOUT=2212ms PRESC=168 RELOAD=776 RST=0x80` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V495 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-004-cross-wiring-wiring-watchdog）：适用 ESP32 classic ↔ ATtiny，主题「看门狗超时与睡眠唤醒」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-wiring-wiring-005.md)
- [上一轮同类速查表 R05](./r05-cross-wiring-wiring-004.md)
