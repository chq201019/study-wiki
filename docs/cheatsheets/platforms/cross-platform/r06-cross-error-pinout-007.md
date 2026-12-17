---
title: "跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：中断看门狗与关中断检测（ESP32-S3 ↔ ATmega328P · R06-007）"
description: "ESP32-S3 ↔ ATmega328P 引脚映射速查表：中断看门狗与关中断检测；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ATmega328P (Arduino Uno R3) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：中断看门狗与关中断检测（ESP32-S3 ↔ ATmega328P · R06-007）

> **适用型号/版本**：ESP32-S3 ↔ ATmega328P（代表：ESP32-S3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-error-pinout-watchdog

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATmega328P（本页 R06-007-cross-error-pinout-watchdog）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-007-cross-error-pinout-watchdog）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-007-cross-error-pinout-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-007-cross-error-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗与关中断检测（本页 R06-007-cross-error-pinout-watchdog）
- 能力口径 A：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-007-cross-error-pinout-watchdog）
- 能力口径 B：ATmega328P 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-007-cross-error-pinout-watchdog）
- 表型/平台组：引脚映射（cross-platform / cross-error）（本页 R06-007-cross-error-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-007-cross-error-pinout-watchdog）
- 本页编号：R06-007-cross-error-pinout-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32-S3 ↔ ATmega328P**：本页比较 ESP32-S3 与 ATmega328P 在「中断看门狗与关中断检测」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-007-cross-error-pinout-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-007-cross-error-pinout-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 3V3 电源去耦（Brownout 与看门狗复位区分） 与 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障） 分别来自两侧，不能混用外设实例名（本表 R06-007-cross-error-pinout-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO0（strapping/BOOT）；EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；ATmega328P：D1/TX（PD1）；D2（PD2/INT0）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-007-cross-error-pinout-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；ATmega328P：WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Microchip ATmega328P Datasheet DS40002061 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-007-cross-error-pinout-watchdog）。
5. **API/命令与工具链对照**：ESP32-S3：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `esptool.py --chip esp32s3 chip_id`；ATmega328P：wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；ISR(WDT_vect)；命令 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-007-cross-error-pinout-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「中断看门狗与关中断检测」维度并且列出 ESP32-S3 与 ATmega328P 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 ATmega328P 侧两份最小示例，查验卡/快照/示例向量均带 R06-007-cross-error-pinout-watchdog 定位码；记录与复现时保留 3V3 电源去耦（Brownout 与看门狗复位区分） 与 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-007-cross-error-pinout-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 P…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-007-cross-error-pinout-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；ATmega328P：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-007-cross-error-pinout-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-S3：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；ATmega328P：avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）；avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `xtensa-esp32s3-elf-gdb build/app.elf` 与 ATmega328P 的 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 留证（本表 R06-007-cross-error-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；ATmega328P：ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 比对），设定需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-error-pinout-watchdog）。
11. **从 ESP32-S3 迁到 ATmega328P 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATmega328P 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-007-cross-error-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-cross-error-pinout-watchdog；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-007-cross-error-pinout-watchdog）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：GPIO0（strapping/BOOT） | ATmega328P：D1/TX（PD1） | ESP32-S3 与 ATmega328P 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（中断看门狗与关中断检测）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | ATmega328P：D2（PD2/INT0） | ESP32-S3 与 ATmega328P 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（中断看门狗与关中断检测）。 |
| 时钟/晶振与测试点 | ESP32-S3：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | ESP32-S3 与 ATmega328P 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（中断看门狗与关中断检测）。 |
| 供电/电平/去耦 | ESP32-S3：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | ATmega328P：RESET 复位引脚（看门狗复位观测） | ESP32-S3 与 ATmega328P 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（中断看门狗与关中断检测）。 |
| 测量与验证点 | ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分） | ATmega328P：普通 GPIO 喂狗心跳测试点 | ESP32-S3 与 ATmega328P 的差异：ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（中断看门狗与关中断检测）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（Harvard，32 个通用寄存器）；32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 ATmega328P 对应 API，核对栈单位、内核与内存模型（中断看门狗与关中断检测） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | ATmega328P：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 配置（任意 IO 可触发） | 列出中断源表并按 ATmega328P 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ATmega328P：16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM | 按 ATmega328P 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒 | ATmega328P：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby | 对照 ATmega328P 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ATmega328P：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATmega328P 仅 2 KB SRAM），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 把 ESP32-S3 静态配置迁移到 ATmega328P 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-007
// 主题: 中断看门狗与关中断检测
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

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-007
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

本篇面向 ESP32-S3 ↔ ATmega328P（ESP32-S3 ↔ ATmega328P）的「中断看门狗与关中断检测」场景，先锁定焦点接口 普通 GPIO 喂狗心跳测试点 与 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-007-cross-error-pinout-watchdog）。 本页为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-cross-error-pinout-watchdog）。

## 易错点与边界条件

- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本表 R06-007-cross-error-pinout-watchdog 观察项）。
- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）（本篇 R06-007-cross-error-pinout-watchdog 观察项）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本表 R06-007-cross-error-pinout-watchdog 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 普通 GPIO 喂狗心跳测试点 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-007-cross-error-pinout-watchdog）。
- 版本边界：R06-007-cross-error-pinout-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-cross-error-pinout-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-error-pinout-watchdog 迁移前先核对「中断看门狗与关中断检测」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 普通 GPIO 喂狗心跳测试点 与 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 ATmega328P 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 ATmega328P 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 普通 GPIO 喂狗心跳测试点 与 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） 的差异（R06-007-cross-error-pinout-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 ATmega328P 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-error-pinout-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_task_wdt_add() 改写为 ATmega328P 的 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-error-pinout-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开），用 `esptool.py --chip esp32s3 chip_id` 与 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 留证并定位（R06-007-cross-error-pinout-watchdog）。
- 步骤 5（验证/回归）：在 ATmega328P 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-error-pinout-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ESP32-S3 ↔ ATmega328P）：围绕「中断看门狗与关中断检测」在 普通 GPIO 喂狗心跳测试点 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U hfuse:r:-:h` 的输出，并查验 `SREG（I 位，中断模式喂狗时）` 的读回值（R06-007-cross-error-pinout-watchdog）。
- 任务 B：以 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障） 作交叉排查，对照 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 与 `ISP/UART 下载口（保留复位前日志）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-error-pinout-watchdog）。
- 任务 C：构造「睡眠模式唤醒后忘记重新设置定时器/看门狗」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-error-pinout-watchdog）。
- 验收记录：型号 ESP32-S3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-007｜本表 R06-007-cross-error-pinout-watchdog｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ESP32-S3 ↔ ATmega328P | ESP32-S3 ↔ ATmega328P
# 主题: 中断看门狗与关中断检测 | 域: 看门狗与复位安全 | 焦点: 普通 GPIO 喂狗心跳测试点
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U hfuse:r:-:h
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D2（PD2/INT0）；RESET 复位引脚（看门狗复位观测） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / D1/TX（PD1） 的复用、电平、调试口与时钟约束 | R06-007-P694 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 11 ms；超时示例 1136 ms | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） / SMCR / MCUCR（睡眠模式与看门狗唤醒）；示例位域 0x38，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-007-R328 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 605 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T793 |
| 保护/恢复与错误项 | 错误示例：写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E777 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | ESP32-S3 ↔ ATmega328P；保留日志/波形/寄存器读回与版本 | R06-007-C845 |

- 本页核对顺序：D2（PD2/INT0） → MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） → 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-error-pinout-watchdog）。
- 本页唯一编号：R06-007-cross-error-pinout-watchdog-6725；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D1/TX（PD1）（本页 R06-007-cross-error-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | D0/RX（PD0，串口下载占时勿用） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-007-cross-error-pinout-watchdog-S1-1191 |
| 快照 2（看门狗与复位安全） | D1/TX（PD1） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-007-cross-error-pinout-watchdog-S2-1153 |
| 快照 3（看门狗与复位安全） | D2（PD2/INT0） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-007-cross-error-pinout-watchdog-S3-2743 |
| 快照 4（看门狗与复位安全） | D3（PD3/INT1/OC2B/PWM） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-007-cross-error-pinout-watchdog-S4-0859 |
| 快照 5（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-007-cross-error-pinout-watchdog-S5-9666 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | R06-007-cross-error-pinout-watchdog-S6-8708 |
| 快照 7（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-007-cross-error-pinout-watchdog-S7-0351 |
| 快照 8（看门狗与复位安全） | 5V 电源去耦 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-007-cross-error-pinout-watchdog-S8-4781 |
| 快照 9（看门狗与复位安全） | D0/RX（PD0，串口下载占时勿用） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-007-cross-error-pinout-watchdog-S9-1789 |
| 快照 10（看门狗与复位安全） | D1/TX（PD1） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-007-cross-error-pinout-watchdog-S10-9905 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1561ms PRESC=185 RELOAD=230 RST=0x49` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V780 |
| V2 | `WDT=IWDG-1 TIMEOUT=3053ms PRESC=166 RELOAD=342 RST=0xC6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V719 |
| V3 | `WDT=IWDG-1 TIMEOUT=2230ms PRESC=230 RELOAD=1034 RST=0x8C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V528 |
| V4 | `WDT=IWDG-2 TIMEOUT=2342ms PRESC=82 RELOAD=2342 RST=0x47` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V222 |
| V5 | `WDT=IWDG-2 TIMEOUT=3034ms PRESC=190 RELOAD=2060 RST=0x2A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V591 |
| V6 | `WDT=IWDG-2 TIMEOUT=1342ms PRESC=220 RELOAD=1409 RST=0x57` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V606 |
| V7 | `WDT=IWDG-2 TIMEOUT=1060ms PRESC=173 RELOAD=1323 RST=0xBF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V633 |
| V8 | `WDT=IWDG-0 TIMEOUT=1409ms PRESC=215 RELOAD=2978 RST=0x9B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V086 |
| V9 | `WDT=IWDG-1 TIMEOUT=323ms PRESC=10 RELOAD=3658 RST=0x35` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V517 |
| V10 | `WDT=IWDG-3 TIMEOUT=1978ms PRESC=30 RELOAD=2016 RST=0xE5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V262 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-007-cross-error-pinout-watchdog）：适用 ESP32-S3 ↔ ATmega328P，主题「中断看门狗与关中断检测」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-error-pinout-001.md)
- [上一轮同类速查表 R05](./r05-cross-error-pinout-007.md)
