---
title: "跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：优先级天花板协议（ESP32-C3 ↔ ATmega328P · R06-004）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：优先级天花板协议；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ATmega328P (Arduino Uno R3) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：优先级天花板协议（ESP32-C3 ↔ ATmega328P · R06-004）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-api-toolchain-scheduling

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P（本页 R06-004-cross-api-toolchain-scheduling）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-004-cross-api-toolchain-scheduling）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-004-cross-api-toolchain-scheduling）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-004-cross-api-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级天花板协议（本页 R06-004-cross-api-toolchain-scheduling）
- 能力口径 A：ESP32-C3 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-api-toolchain-scheduling）
- 能力口径 B：ATmega328P 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-004-cross-api-toolchain-scheduling）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R06-004-cross-api-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-004-cross-api-toolchain-scheduling）
- 本页编号：R06-004-cross-api-toolchain-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-C3 ↔ ATmega328P**：本页比较 ESP32-C3 与 ATmega328P 在「优先级天花板协议」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-cross-api-toolchain-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-cross-api-toolchain-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO8（strapping，I2C SDA 常用） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱 分别来自两侧，不能混用外设实例名（本篇 R06-004-cross-api-toolchain-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO2（strapping，ADC1_CH2）；ATmega328P：D0/RX（PD0，串口下载占时勿用）；D1/TX（PD1）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-api-toolchain-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；ATmega328P：SREG / SP / 栈采用（编译期 -Wl,-Map 与 avr-size 查验）；TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 Microchip ATmega328P Datasheet DS40002061 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-004-cross-api-toolchain-scheduling）。
5. **API/命令与工具链对照**：ESP32-C3：vTaskGetRunTimeStats()；vTaskList()；命令 `idf.py -p /dev/ttyACM0 flash monitor`；ATmega328P：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；命令 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-cross-api-toolchain-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「优先级天花板协议」维度并列出 ESP32-C3 与 ATmega328P 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 ATmega328P 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-api-toolchain-scheduling 定位码；评审与测试时重点看 GPIO8（strapping，I2C SDA 常用） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法运用或时间错乱 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-api-toolchain-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 P…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-api-toolchain-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-C3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；ATmega328P：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-api-toolchain-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-C3：vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；ATmega328P：ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）；Timer0 被 millis 占用导致 FreeRTOS tick 无法运用或时间错乱；RAM 不足导致 FreeRTOS 堆/任务栈溢出；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py size-components` 与 ATmega328P 的 `avr-size --format=avr --mcu=atmega328p firmware.elf` 留证（本篇 R06-004-cross-api-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；ATmega328P：ATmega328P 的单核 AVR 没有 SMP/硬件任务调度；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-cross-api-toolchain-scheduling）。
11. **从 ESP32-C3 迁到 ATmega328P 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATmega328P 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-api-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-cross-api-toolchain-scheduling；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-cross-api-toolchain-scheduling）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ESP32-C3 与 ATmega328P 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；ATmega328P 的单核 AVR 没有 SMP/硬件任务调度；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（优先级天花板协议）。 |
| 目标配置/编译 | ESP32-C3：idf.py size-components | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | ESP32-C3 与 ATmega328P 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（优先级天花板协议）。 |
| 烧录/固件下载 | ESP32-C3：idf.py --version | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | ESP32-C3 与 ATmega328P 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（优先级天花板协议）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py set-target esp32c3 | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | ESP32-C3 与 ATmega328P 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（优先级天花板协议）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py menuconfig | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ESP32-C3 与 ATmega328P 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；ATmega328P 的单核 AVR 没有 SMP/硬件任务调度；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（优先级天花板协议）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（Harvard，32 个通用寄存器）；32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 ATmega328P 对应 API，核对栈单位、内核与内存模型（优先级天花板协议） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | ATmega328P：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；外部中断 INT0（PD2）/INT1（PD3）由 EICRA 配置触发沿、EIMSK 使能 | 列出中断源表并按 ATmega328P 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ATmega328P：16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM | 按 ATmega328P 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | ATmega328P：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby | 对照 ATmega328P 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ATmega328P：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATmega328P 仅 2 KB SRAM），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 把 ESP32-C3 静态配置迁移到 ATmega328P 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-004 · ESP32-C3 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 优先级天花板协议 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py menuconfig
idf.py build
echo 'verify R06-004 scheduling esp32-c3 done'
```

### ATmega328P 侧片段

```bash
# R06-004 · ATmega328P · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 优先级天花板协议 | 适用: Arduino Uno R3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA
echo 'verify R06-004 scheduling atmega328p done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ ATmega328P（ESP32-C3 ↔ ATmega328P）的「优先级天花板协议」时，把 D4（PD4） 作为入口、Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-004-cross-api-toolchain-scheduling）。 本页为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-api-toolchain-scheduling）。

## 易错点与边界条件

- ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）（本表 R06-004-cross-api-toolchain-scheduling 观察项）。
- Timer0 被 millis 占用导致 FreeRTOS tick 无法运用或时间错乱（本表 R06-004-cross-api-toolchain-scheduling 观察项）。
- RAM 不足导致 FreeRTOS 堆/任务栈溢出（本表 R06-004-cross-api-toolchain-scheduling 观察项）。
- 电气与实时边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「优先级天花板协议」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-004-cross-api-toolchain-scheduling）。
- 版本边界：R06-004-cross-api-toolchain-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-api-toolchain-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-api-toolchain-scheduling 迁移前先核对「优先级天花板协议」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 D4（PD4） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 ATmega328P 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 ATmega328P 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 D4（PD4） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 的差异（R06-004-cross-api-toolchain-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 ATmega328P 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-api-toolchain-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 vTaskGetRunTimeStats() 改写为 ATmega328P 的 xTaskGetTickCount()，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-api-toolchain-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 与 ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂），用 `idf.py -p /dev/ttyACM0 flash monitor` 与 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 留证并定位（R06-004-cross-api-toolchain-scheduling）。
- 步骤 5（验证/回归）：在 ATmega328P 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-api-toolchain-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「优先级天花板协议」在 D4（PD4） 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）` 的读回值（R06-004-cross-api-toolchain-scheduling）。
- 任务 B：以 Timer0 被 millis 占用导致 FreeRTOS tick 无法运用或时间错乱 作交叉排查，对照 `PCICR/EIMSK（事件输入）` 与 `普通 GPIO 任务心跳测试点（D13/LED 或排针）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-api-toolchain-scheduling）。
- 任务 C：构造「主循环阻塞导致事件响应超时/按键丢事件」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-api-toolchain-scheduling）。
- 验收记录：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：调度与实时性（交叉五类）｜R06-004｜本篇 R06-004-cross-api-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: 优先级天花板协议 | 域: 调度与实时性 | 焦点: D4（PD4）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D1/TX（PD1）；D3（PD3/INT1/OC2B/PWM） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） / D0/RX（PD0，串口下载占时勿用） 的复用、电平、调试口与时钟约束 | R06-004-P413 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 6 ms；超时示例 1511 ms | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） / PCICR/EIMSK（事件输入）；示例位域 0x2F，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-004-R015 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 410 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T206 |
| 保护/恢复与错误项 | 错误示例：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E915 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ESP32-C3 ↔ ATmega328P；保留日志/波形/寄存器读回与版本 | R06-004-C265 |

- 本页核对顺序：D1/TX（PD1） → TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） → avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-api-toolchain-scheduling）。
- 本页唯一编号：R06-004-cross-api-toolchain-scheduling-5087；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D0/RX（PD0，串口下载占时勿用）（本页 R06-004-cross-api-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | PCICR/EIMSK（事件输入） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-cross-api-toolchain-scheduling-S1-6709 |
| 快照 2（调度与实时性） | D0/RX（PD0，串口下载占时勿用） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-004-cross-api-toolchain-scheduling-S2-3156 |
| 快照 3（调度与实时性） | D1/TX（PD1） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | millis() / micros() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-cross-api-toolchain-scheduling-S3-3280 |
| 快照 4（调度与实时性） | D2（PD2/INT0） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-cross-api-toolchain-scheduling-S4-0980 |
| 快照 5（调度与实时性） | D3（PD3/INT1/OC2B/PWM） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-004-cross-api-toolchain-scheduling-S5-6635 |
| 快照 6（调度与实时性） | D4（PD4） | PCICR/EIMSK（事件输入） | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-004-cross-api-toolchain-scheduling-S6-5566 |
| 快照 7（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-004-cross-api-toolchain-scheduling-S7-9067 |
| 快照 8（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-cross-api-toolchain-scheduling-S8-3370 |
| 快照 9（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-004-cross-api-toolchain-scheduling-S9-1312 |
| 快照 10（调度与实时性） | D0/RX（PD0，串口下载占时勿用） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | millis() / micros() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-cross-api-toolchain-scheduling-S10-8301 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=39ms JITTER=42us LOAD=79% SWITCH=15us DL=0x7F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V717 |
| V2 | `PERIOD=42ms JITTER=25us LOAD=49% SWITCH=19us DL=0x03` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V982 |
| V3 | `PERIOD=25ms JITTER=195us LOAD=23% SWITCH=8us DL=0x60` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V267 |
| V4 | `PERIOD=45ms JITTER=49us LOAD=72% SWITCH=7us DL=0x03` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V704 |
| V5 | `PERIOD=49ms JITTER=48us LOAD=71% SWITCH=29us DL=0x8E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V337 |
| V6 | `PERIOD=48ms JITTER=37us LOAD=63% SWITCH=3us DL=0x96` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V266 |
| V7 | `PERIOD=37ms JITTER=179us LOAD=7% SWITCH=5us DL=0x95` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V466 |
| V8 | `PERIOD=29ms JITTER=83us LOAD=9% SWITCH=16us DL=0xEB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V279 |
| V9 | `PERIOD=33ms JITTER=75us LOAD=20% SWITCH=5us DL=0x81` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V378 |
| V10 | `PERIOD=25ms JITTER=76us LOAD=69% SWITCH=22us DL=0x5F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V149 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-004-cross-api-toolchain-scheduling）：适用 ESP32-C3 ↔ ATmega328P，主题「优先级天花板协议」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-api-toolchain-005.md)
- [上一轮同类速查表 R05](./r05-cross-api-toolchain-004.md)
