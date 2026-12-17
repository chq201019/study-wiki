---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：时钟树初始化顺序与回读（ESP32 classic ↔ ESP32-C3 · R06-003）"
description: "ESP32 classic ↔ ESP32-C3 引脚映射速查表：时钟树初始化顺序与回读；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：时钟树初始化顺序与回读（ESP32 classic ↔ ESP32-C3 · R06-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-cross-pinout-clock

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R06-003-esp32-cross-pinout-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R06-003-esp32-cross-pinout-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-003-esp32-cross-pinout-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-003-esp32-cross-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟树初始化顺序与回读（本页 R06-003-esp32-cross-pinout-clock）
- 能力口径 A：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-cross-pinout-clock）
- 能力口径 B：ESP32-C3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-cross-pinout-clock）
- 表型/平台组：引脚映射（esp32 / esp32-cross）（本页 R06-003-esp32-cross-pinout-clock）
- 核验日期：2026-12-17（本页 R06-003-esp32-cross-pinout-clock）
- 本页编号：R06-003-esp32-cross-pinout-clock

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32 classic ↔ ESP32-C3**：本页比较 ESP32 classic 与 ESP32-C3 在「时钟树初始化顺序与回读」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-esp32-cross-pinout-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-esp32-cross-pinout-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() 与 esp_clk_cpu_freq() 分别来自两侧，不能混用外设实例名（本表 R06-003-esp32-cross-pinout-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；GPIO0（strapping/BOOT，上拉）；ESP32-C3：测试点：GPIO 翻转输出时钟/定时中断供示波器测量；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-003-esp32-cross-pinout-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设置寄存器）；TIMG_T0CONFIG_REG；ESP32-C3：TIMG_T0ALARMLO_REG；TIMG_T0ALARMHI_REG；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ESP32-C3 Technical Reference Manual v1.3 和两侧 SDK 头文件比对复位值与保留位（本表 R06-003-esp32-cross-pinout-clock）。
5. **API/命令与工具链对照**：ESP32 classic：esp_clk_apb_freq()；esp_timer_get_time()；命令 `idf.py size-components`；ESP32-C3：esp_clk_apb_freq()；esp_timer_get_time()；命令 `esptool.py --chip esp32c3 read_mac`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-esp32-cross-pinout-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「时钟树初始化顺序与回读」维度并且列出 ESP32 classic 与 ESP32-C3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 ESP32-C3 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-esp32-cross-pinout-clock 定位码；量产签核前复核 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() 与 esp_clk_cpu_freq() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-esp32-cross-pinout-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-esp32-cross-pinout-clock）。
8. **模块接线、探针与保护对照**：ESP32 classic：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；ESP32-C3：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-003-esp32-cross-pinout-clock）。
9. **错误码/现象与定位方法对照**：ESP32 classic：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；ESP32-C3：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py -p /dev/ttyUSB0 flash monitor` 与 ESP32-C3 的 `idf.py menuconfig` 留证（本表 R06-003-esp32-cross-pinout-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；ESP32-C3：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-esp32-cross-pinout-clock）。
11. **从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-003-esp32-cross-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-esp32-cross-pinout-clock；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-003-esp32-cross-pinout-clock）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32 classic：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | ESP32-C3：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | ESP32 classic 与 ESP32-C3 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（时钟树初始化顺序与回读）。 |
| 中断/GPIO 输入与复用 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32 classic 与 ESP32-C3 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（时钟树初始化顺序与回读）。 |
| 时钟/晶振与测试点 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ESP32-C3：GPIO10（普通 IO/RTC） | ESP32 classic 与 ESP32-C3 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（时钟树初始化顺序与回读）。 |
| 供电/电平/去耦 | ESP32 classic：主晶振与负载电容（按模组规格书，靠近芯片放置） | ESP32-C3：EN（复位/芯片使能） | ESP32 classic 与 ESP32-C3 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ESP32-C3 的 CPU 时钟档位（160 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（时钟树初始化顺序与回读）。 |
| 测量与验证点 | ESP32 classic：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | ESP32-C3：VDD3P3/3V3/GND（电源） | ESP32 classic 与 ESP32-C3 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（时钟树初始化顺序与回读）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ESP32-C3 对应 API，核对栈单位、内核与内存模型（时钟树初始化顺序与回读） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | 列出中断源表并按 ESP32-C3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、GPIO 唤醒 | 对照 ESP32-C3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32 classic 静态配置迁移到 ESP32-C3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-003
// 主题: 时钟树初始化顺序与回读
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-003
// 主题: 时钟树初始化顺序与回读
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

## 使用与核验建议

围绕 ESP32 classic ↔ ESP32-C3 的「时钟树初始化顺序与回读」，先在实板或仿真中复验 VDD3P3/3V3/GND（电源），再对照 esp_clk_cpu_freq() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-003-esp32-cross-pinout-clock）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-esp32-cross-pinout-clock）。

## 易错点与边界条件

- esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本表 R06-003-esp32-cross-pinout-clock 观察项）。
- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本表 R06-003-esp32-cross-pinout-clock 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）（本篇 R06-003-esp32-cross-pinout-clock 观察项）。
- 复现边界：R06-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-esp32-cross-pinout-clock）。
- 版本边界：R06-003-esp32-cross-pinout-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-esp32-cross-pinout-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-esp32-cross-pinout-clock 迁移前先核对「时钟树初始化顺序与回读」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 VDD3P3/3V3/GND（电源） 与 esp_clk_cpu_freq()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ESP32-C3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 VDD3P3/3V3/GND（电源） 与 esp_clk_cpu_freq() 的差异（R06-003-esp32-cross-pinout-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ESP32-C3 对应寄存器/接口，逐项回读并测节拍（R06-003-esp32-cross-pinout-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_clk_apb_freq() 改写为 ESP32-C3 的 esp_clk_apb_freq()，迁移任务/队列/信号量/定时器与配置宏（R06-003-esp32-cross-pinout-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 与 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调，用 `idf.py size-components` 与 `esptool.py --chip esp32c3 read_mac` 留证并定位（R06-003-esp32-cross-pinout-clock）。
- 步骤 5（验证/回归）：在 ESP32-C3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-esp32-cross-pinout-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「时钟树初始化顺序与回读」在 VDD3P3/3V3/GND（电源） 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()` 的读回值（R06-003-esp32-cross-pinout-clock）。
- 任务 B：以 esp_clk_cpu_freq() 作交叉查验，对照 `RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设置寄存器）` 与 `RTC GPIO 子集（GPIO0–5 等，按 TRM 表）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-cross-pinout-clock）。
- 任务 C：构造「RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-cross-pinout-clock）。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-003｜本篇 R06-003-esp32-cross-pinout-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 时钟树初始化顺序与回读 | 域: 时钟树与定时源 | 焦点: VDD3P3/3V3/GND（电源）
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；EN（复位/芯片使能） | TIMG_T0ALARMLO_REG / 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 的复用、电平、调试口与时钟约束 | R06-003-P081 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 12 ms；超时示例 194 ms | TIMG_T0CONFIG_REG / TIMG_T0ALARMHI_REG；示例位域 0x69，按 ESP32 Technical Reference Manual v5.3 读回 | R06-003-R122 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2988 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T983 |
| 保护/恢复与错误项 | 错误示例：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E697 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回与版本 | R06-003-C777 |

- 本页核对顺序：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） → TIMG_T0CONFIG_REG → CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-cross-pinout-clock）。
- 本页唯一编号：R06-003-esp32-cross-pinout-clock-9313；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 测试点：GPIO 翻转输出时钟/定时中断供示波器测量（本页 R06-003-esp32-cross-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | TIMG_T0ALARMLO_REG | esp_timer_create() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py build` | R06-003-esp32-cross-pinout-clock-S1-1317 |
| 快照 2（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | TIMG_T0ALARMHI_REG | gptimer_new_timer() | E (log) gpio: gpio_set_level: GPIO output not enabled | `idf.py size-components` | R06-003-esp32-cross-pinout-clock-S2-9010 |
| 快照 3（时钟树与定时源） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | TIMG_T1CONFIG_REG | gptimer_set_alarm_action() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `esptool.py --chip esp32c3 chip_id` | R06-003-esp32-cross-pinout-clock-S3-8534 |
| 快照 4（时钟树与定时源） | GPIO10（普通 IO/RTC） | TIMG_RTCCALICFG_REG | gptimer_start() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `esptool.py --chip esp32c3 read_mac` | R06-003-esp32-cross-pinout-clock-S4-2633 |
| 快照 5（时钟树与定时源） | EN（复位/芯片使能） | RTC_CNTL_STATE0_REG | esp_pm_configure() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py menuconfig` | R06-003-esp32-cross-pinout-clock-S5-4284 |
| 快照 6（时钟树与定时源） | VDD3P3/3V3/GND（电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-cross-pinout-clock-S6-1593 |
| 快照 7（时钟树与定时源） | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | RTC_GPIO_ENABLE_W1TS_REG | esp_rtc_get_time_us() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `idf.py build` | R06-003-esp32-cross-pinout-clock-S7-3751 |
| 快照 8（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | rtc_clk_slow_src_get() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py size-components` | R06-003-esp32-cross-pinout-clock-S8-2643 |
| 快照 9（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | esp_clk_cpu_freq() | E (log) gpio: gpio_set_level: GPIO output not enabled | `esptool.py --chip esp32c3 chip_id` | R06-003-esp32-cross-pinout-clock-S9-1538 |
| 快照 10（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure() | esp_clk_apb_freq() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `esptool.py --chip esp32c3 read_mac` | R06-003-esp32-cross-pinout-clock-S10-9554 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=325MHz APB=16MHz TICK=808Hz PPM=17 TRIM=0xBE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V161 |
| V2 | `SYSCLK=242MHz APB=90MHz TICK=737Hz PPM=6 TRIM=0xB2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V244 |
| V3 | `SYSCLK=156MHz APB=19MHz TICK=726Hz PPM=-39 TRIM=0xF7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V319 |
| V4 | `SYSCLK=185MHz APB=98MHz TICK=121Hz PPM=10 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V289 |
| V5 | `SYSCLK=174MHz APB=33MHz TICK=350Hz PPM=18 TRIM=0xD4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V036 |
| V6 | `SYSCLK=369MHz APB=82MHz TICK=238Hz PPM=-7 TRIM=0x15` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V292 |
| V7 | `SYSCLK=98MHz APB=60MHz TICK=493Hz PPM=-36 TRIM=0x93` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V323 |
| V8 | `SYSCLK=186MHz APB=45MHz TICK=944Hz PPM=-20 TRIM=0x71` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V015 |
| V9 | `SYSCLK=241MHz APB=46MHz TICK=540Hz PPM=4 TRIM=0xAC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V825 |
| V10 | `SYSCLK=292MHz APB=92MHz TICK=884Hz PPM=-33 TRIM=0x92` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V495 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R06-003-esp32-cross-pinout-clock）：适用 ESP32 classic ↔ ESP32-C3，主题「时钟树初始化顺序与回读」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-esp32-cross-pinout-004.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-pinout-003.md)
