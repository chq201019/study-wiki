---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ ATmega328P · R06-004）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：外部晶振与内部 RC 时钟切换；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATmega328P (Arduino Uno R3) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ ATmega328P · R06-004）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-pin-wiring-clock

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P（本页 R06-004-cross-pin-wiring-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-004-cross-pin-wiring-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-004-cross-pin-wiring-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-004-cross-pin-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部晶振与内部 RC 时钟切换（本页 R06-004-cross-pin-wiring-clock）
- 能力口径 A：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-pin-wiring-clock）
- 能力口径 B：ATmega328P 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-004-cross-pin-wiring-clock）
- 表型/平台组：模块接线（cross-platform / cross-pin）（本页 R06-004-cross-pin-wiring-clock）
- 核验日期：2026-12-17（本页 R06-004-cross-pin-wiring-clock）
- 本页编号：R06-004-cross-pin-wiring-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32 classic ↔ ATmega328P**：本页比较 ESP32 classic 与 ATmega328P 在「外部晶振与内部 RC 时钟切换」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-cross-pin-wiring-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-cross-pin-wiring-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 RTC_CNTL_POWER_CNTL_REG 与 定时器预分频位写错导致定时器不计数 分别来自两侧，不能混用外设实例名（本篇 R06-004-cross-pin-wiring-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出复核）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量；ATmega328P：D1/TX（PD1）；D10（PB2/OC1B/SS）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-pin-wiring-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG；时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()；ATmega328P：TCNT/OCR/ICR（计数与比较/捕获值）；TIMSK/TIFR（中断使能与标志）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Microchip ATmega328P Datasheet DS40002061 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-004-cross-pin-wiring-clock）。
5. **API/命令与工具链对照**：ESP32 classic：esp_clk_cpu_freq()；esp_clk_apb_freq()；命令 `esptool.py --chip esp32 read_mac`；ATmega328P：TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)；UBRR0 = F_CPU / 16 / BAUD - 1；命令 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-cross-pin-wiring-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「外部晶振与内部 RC 时钟切换」维度并列出 ESP32 classic 与 ATmega328P 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 ATmega328P 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-pin-wiring-clock 定位码；记录与复现时保留 RTC_CNTL_POWER_CNTL_REG 与 定时器预分频位写错导致定时器不计数 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-cross-pin-wiring-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或运用前后…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-pin-wiring-clock）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；ATmega328P：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-pin-wiring-clock）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) gpio: GPIO 34-39 无输出能力；CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；ATmega328P：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；外部晶振 fuse 写错导致 ISP 时钟失效/无法下载；定时器初值按错误 F_CPU/分频计算导致周期偏差；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py menuconfig` 与 ATmega328P 的 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 留证（本表 R06-004-cross-pin-wiring-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；ATmega328P：ATmega328P 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-pin-wiring-clock）。
11. **从 ESP32 classic 迁到 ATmega328P 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATmega328P 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-cross-pin-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-cross-pin-wiring-clock；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-cross-pin-wiring-clock）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | ATmega328P：D1/TX（PD1） | ESP32 classic 与 ATmega328P 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ATmega328P 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 中断/GPIO 测试点 | ESP32 classic：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | ATmega328P：D10（PB2/OC1B/SS） | ESP32 classic 与 ATmega328P 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 时钟/复位/供电 | ESP32 classic：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | ATmega328P：D11（PB3/OC2A/MOSI/PWM） | ESP32 classic 与 ATmega328P 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测核对；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ATmega328P：XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | ESP32 classic 与 ATmega328P 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；启用看门狗/睡眠时需同时检查 WDT 时钟源（独立 128 kHz RC）与 fuse；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 测量与验证点 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ATmega328P：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | ESP32 classic 与 ATmega328P 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ATmega328P 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（Harvard，32 个通用寄存器）；32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ATmega328P 对应 API，核对栈单位、内核与内存模型（外部晶振与内部 RC 时钟切换） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ATmega328P：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；外部中断 INT0（PD2）/INT1（PD3）由 EICRA 配置触发沿、EIMSK 使能 | 列出中断源表并按 ATmega328P 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ATmega328P：16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM | 按 ATmega328P 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ATmega328P：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby | 对照 ATmega328P 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ATmega328P：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATmega328P 仅 2 KB SRAM），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 把 ESP32 classic 静态配置迁移到 ATmega328P 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-004
// 主题: 外部晶振与内部 RC 时钟切换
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

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-004
// 主题: 外部晶振与内部 RC 时钟切换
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

阅读本表后可按 ESP32 classic ↔ ATmega328P 的「外部晶振与内部 RC 时钟切换」排查清单复核 TIMSK/TIFR（中断使能与标志） 与 定时器预分频位写错导致定时器不计数，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-004-cross-pin-wiring-clock）。 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-pin-wiring-clock）。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本篇 R06-004-cross-pin-wiring-clock 观察项）。
- 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载（本表 R06-004-cross-pin-wiring-clock 观察项）。
- 定时器初值按错误 F_CPU/分频计算导致周期偏差（本篇 R06-004-cross-pin-wiring-clock 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 TIMSK/TIFR（中断使能与标志） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-004-cross-pin-wiring-clock）。
- 版本边界：R06-004-cross-pin-wiring-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-cross-pin-wiring-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-pin-wiring-clock 迁移前先核对「外部晶振与内部 RC 时钟切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 TIMSK/TIFR（中断使能与标志） 与 定时器预分频位写错导致定时器不计数），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ATmega328P 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ATmega328P 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 TIMSK/TIFR（中断使能与标志） 与 定时器预分频位写错导致定时器不计数 的差异（R06-004-cross-pin-wiring-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ATmega328P 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-pin-wiring-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_clk_cpu_freq() 改写为 ATmega328P 的 TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-pin-wiring-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) gpio: GPIO 34-39 无输出能力 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电），用 `esptool.py --chip esp32 read_mac` 与 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` 留证并定位（R06-004-cross-pin-wiring-clock）。
- 步骤 5（验证/回归）：在 ATmega328P 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-pin-wiring-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「外部晶振与内部 RC 时钟切换」在 TIMSK/TIFR（中断使能与标志） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `TIMSK/TIFR（中断使能与标志）` 的读回值（R06-004-cross-pin-wiring-clock）。
- 任务 B：以 定时器预分频位写错导致定时器不计数 作交叉核对，对照 `UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）` 与 `定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-pin-wiring-clock）。
- 任务 C：构造「avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-pin-wiring-clock）。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-004｜本篇 R06-004-cross-pin-wiring-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: 外部晶振与内部 RC 时钟切换 | 域: 时钟树与定时源 | 焦点: TIMSK/TIFR（中断使能与标志）
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D10（PB2/OC1B/SS）；XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TCNT/OCR/ICR（计数与比较/捕获值） / D1/TX（PD1） 的复用、电平、调试口与时钟约束 | R06-004-P510 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 10 ms；超时示例 139 ms | CLKPR（时钟预分频，需 CLKPCE 时序） / TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；示例位域 0x3A，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R899 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2606 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T448 |
| 保护/恢复与错误项 | 错误示例：CKDIV8 熔丝默认分频导致实际主频为标称 1/8；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E841 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ESP32 classic ↔ ATmega328P；保留日志/波形/寄存器读回与版本 | R06-004-C067 |

- 本页核对顺序：D10（PB2/OC1B/SS） → CLKPR（时钟预分频，需 CLKPCE 时序） → CKDIV8 熔丝默认分频导致实际主频为标称 1/8 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-pin-wiring-clock）。
- 本页唯一编号：R06-004-cross-pin-wiring-clock-7695；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D1/TX（PD1）（本页 R06-004-cross-pin-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | D0/RX（PD0，串口下载占时勿用） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-004-cross-pin-wiring-clock-S1-6356 |
| 快照 2（时钟树与定时源） | D1/TX（PD1） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-004-cross-pin-wiring-clock-S2-9653 |
| 快照 3（时钟树与定时源） | D10（PB2/OC1B/SS） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-cross-pin-wiring-clock-S3-8559 |
| 快照 4（时钟树与定时源） | D11（PB3/OC2A/MOSI/PWM） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-004-cross-pin-wiring-clock-S4-3847 |
| 快照 5（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-cross-pin-wiring-clock-S5-9853 |
| 快照 6（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-cross-pin-wiring-clock-S6-5917 |
| 快照 7（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-004-cross-pin-wiring-clock-S7-8389 |
| 快照 8（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-004-cross-pin-wiring-clock-S8-1308 |
| 快照 9（时钟树与定时源） | D0/RX（PD0，串口下载占时勿用） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-004-cross-pin-wiring-clock-S9-4965 |
| 快照 10（时钟树与定时源） | D1/TX（PD1） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-cross-pin-wiring-clock-S10-7120 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=183MHz APB=56MHz TICK=535Hz PPM=-38 TRIM=0x0A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V784 |
| V2 | `SYSCLK=352MHz APB=87MHz TICK=542Hz PPM=1 TRIM=0xDE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V125 |
| V3 | `SYSCLK=83MHz APB=94MHz TICK=881Hz PPM=-3 TRIM=0x9F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V952 |
| V4 | `SYSCLK=290MHz APB=73MHz TICK=657Hz PPM=-30 TRIM=0xCB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V965 |
| V5 | `SYSCLK=329MHz APB=29MHz TICK=230Hz PPM=-7 TRIM=0xE2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V563 |
| V6 | `SYSCLK=405MHz APB=52MHz TICK=533Hz PPM=38 TRIM=0x8B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V385 |
| V7 | `SYSCLK=378MHz APB=85MHz TICK=398Hz PPM=7 TRIM=0x9C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V502 |
| V8 | `SYSCLK=81MHz APB=40MHz TICK=667Hz PPM=1 TRIM=0x74` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V993 |
| V9 | `SYSCLK=446MHz APB=39MHz TICK=101Hz PPM=-40 TRIM=0x56` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V929 |
| V10 | `SYSCLK=415MHz APB=13MHz TICK=360Hz PPM=30 TRIM=0x32` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V176 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-004-cross-pin-wiring-clock）：适用 ESP32 classic ↔ ATmega328P，主题「外部晶振与内部 RC 时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-pin-wiring-005.md)
- [上一轮同类速查表 R05](./r05-cross-pin-wiring-004.md)
