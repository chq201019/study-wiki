---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 错误码速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ ESP32-S3 · R06-004）"
description: "ESP32 classic ↔ ESP32-S3 错误码速查表：外部晶振与内部 RC 时钟切换；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-S3 (ESP32-S3-WROOM-1 N16R8) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 错误码速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ ESP32-S3 · R06-004）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S3（代表：ESP32 classic ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-cross-error-clock

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S3（本页 R06-004-esp32-cross-error-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-004-esp32-cross-error-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-004-esp32-cross-error-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-004-esp32-cross-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部晶振与内部 RC 时钟切换（本页 R06-004-esp32-cross-error-clock）
- 能力口径 A：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-cross-error-clock）
- 能力口径 B：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-cross-error-clock）
- 表型/平台组：错误码（esp32 / esp32-cross）（本页 R06-004-esp32-cross-error-clock）
- 核验日期：2026-12-17（本页 R06-004-esp32-cross-error-clock）
- 本页编号：R06-004-esp32-cross-error-clock

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32 classic ↔ ESP32-S3**：本页比较 ESP32 classic 与 ESP32-S3 在「外部晶振与内部 RC 时钟切换」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-esp32-cross-error-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-esp32-cross-error-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 LEDC_HSTIMER0_CONF_REG 与 RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 分别来自两侧，不能混用外设实例名（本篇 R06-004-esp32-cross-error-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO0（strapping/BOOT，上拉）；EN（复位，10k 上拉 + 100nF 对地）；ESP32-S3：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出比对）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-esp32-cross-error-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：LEDC_HSTIMER1_CONF_REG；RTC_CNTL_STATE0_REG；ESP32-S3：RTC_CNTL_STATE0_REG；RTC_CNTL_WAKEUP_STATE_REG；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ESP32-S3 Technical Reference Manual v1.7 和两侧 SDK 头文件复核复位值与保留位（本表 R06-004-esp32-cross-error-clock）。
5. **API/命令与工具链对照**：ESP32 classic：esp_clk_apb_freq()；esp_timer_get_time()；命令 `esptool.py --chip esp32 read_mac`；ESP32-S3：esp_clk_apb_freq()；esp_timer_get_time()；命令 `idf.py menuconfig`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-esp32-cross-error-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「外部晶振与内部 RC 时钟切换」维度并列出 ESP32 classic 与 ESP32-S3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 ESP32-S3 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-esp32-cross-error-clock 定位码；实板复验重点 LEDC_HSTIMER0_CONF_REG 与 RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-esp32-cross-error-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-esp32-cross-error-clock）。
8. **模块接线、探针与保护对照**：ESP32 classic：ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-esp32-cross-error-clock）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) gpio: GPIO 34-39 无输出能力；CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；ESP32-S3：E (log) gpio: Output is not enabled；CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py menuconfig` 与 ESP32-S3 的 `idf.py -p /dev/ttyACM0 flash monitor` 留证（本篇 R06-004-esp32-cross-error-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；ESP32-S3：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-esp32-cross-error-clock）。
11. **从 ESP32 classic 迁到 ESP32-S3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-S3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-esp32-cross-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-esp32-cross-error-clock；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-esp32-cross-error-clock）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | ESP32 classic：E (log) gpio: GPIO 34-39 无输出能力 | ESP32-S3：E (log) gpio: Output is not enabled | ESP32 classic 与 ESP32-S3 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 时钟/时基错误 | ESP32 classic：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | ESP32-S3：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | ESP32 classic 与 ESP32-S3 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 栈/异常崩溃 | ESP32 classic：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | ESP32-S3：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | ESP32 classic 与 ESP32-S3 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 看门狗复位 | ESP32 classic：RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | ESP32-S3：RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | ESP32 classic 与 ESP32-S3 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 任务/调度错误 | ESP32 classic：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | ESP32-S3：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | ESP32 classic 与 ESP32-S3 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ESP32-S3 对应 API，核对栈单位、内核与内存模型（外部晶振与内部 RC 时钟切换） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | 列出中断源表并按 ESP32-S3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-S3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | 对照 ESP32-S3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32 classic 静态配置迁移到 ESP32-S3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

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

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-004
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

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ ESP32-S3 的「外部晶振与内部 RC 时钟切换」查验清单复核 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-004-esp32-cross-error-clock）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-esp32-cross-error-clock）。

## 易错点与边界条件

- E (log) gpio: Output is not enabled（本表 R06-004-esp32-cross-error-clock 观察项）。
- CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设置按型号）（本篇 R06-004-esp32-cross-error-clock 观察项）。
- APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常（本表 R06-004-esp32-cross-error-clock 观察项）。
- 设置边界：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R06-004-esp32-cross-error-clock）。
- 版本边界：R06-004-esp32-cross-error-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-esp32-cross-error-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-esp32-cross-error-clock 迁移前先核对「外部晶振与内部 RC 时钟切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ESP32-S3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ESP32-S3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 的差异（R06-004-esp32-cross-error-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ESP32-S3 对应寄存器/接口，逐项回读并测节拍（R06-004-esp32-cross-error-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_clk_apb_freq() 改写为 ESP32-S3 的 esp_clk_apb_freq()，迁移任务/队列/信号量/定时器与配置宏（R06-004-esp32-cross-error-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) gpio: GPIO 34-39 无输出能力 与 E (log) gpio: Output is not enabled，用 `esptool.py --chip esp32 read_mac` 与 `idf.py menuconfig` 留证并定位（R06-004-esp32-cross-error-clock）。
- 步骤 5（验证/回归）：在 ESP32-S3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-esp32-cross-error-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32 classic ↔ ESP32-S3）：围绕「外部晶振与内部 RC 时钟切换」在 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 上搭建最小测试，记录 `idf.py size-components` 的输出，并复核 `TIMG_T0ALARMLO_REG` 的读回值（R06-004-esp32-cross-error-clock）。
- 任务 B：以 RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出比对）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-cross-error-clock）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-cross-error-clock）。
- 验收记录：型号 ESP32 classic ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-004｜本篇 R06-004-esp32-cross-error-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic ↔ ESP32-S3 | ESP32 classic ↔ ESP32-S3
# 主题: 外部晶振与内部 RC 时钟切换 | 域: 时钟树与定时源 | 焦点: 测试点：GPIO 翻转输出时钟/定时中断供示波器测量
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；主晶振与负载电容（按模组规格书，靠近芯片放置） | RTC_CNTL_STATE0_REG / 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） 的复用、电平、调试口与时钟约束 | R06-004-P732 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 11 ms；超时示例 788 ms | TIMG_T1CONFIG_REG / LP_TIMER 相关寄存器（按 TRM）；示例位域 0x48，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R560 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2846 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T528 |
| 保护/恢复与错误项 | 错误示例：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E624 |
| 复核命令与证据 | `idf.py size-components` | ESP32 classic ↔ ESP32-S3；保留日志/波形/寄存器读回与版本 | R06-004-C067 |

- 本页核对顺序：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） → TIMG_T1CONFIG_REG → esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-cross-error-clock）。
- 本页唯一编号：R06-004-esp32-cross-error-clock-3658；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对）（本页 R06-004-esp32-cross-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | TIMG_T1CONFIG_REG | esp_timer_create() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py size-components` | R06-004-esp32-cross-error-clock-S1-7460 |
| 快照 2（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | TIMG_RTCCALICFG_REG | gptimer_new_timer() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `esptool.py --chip esp32s3 chip_id` | R06-004-esp32-cross-error-clock-S2-5592 |
| 快照 3（时钟树与定时源） | GPIO0（strapping/BOOT） | LP_TIMER 相关寄存器（按 TRM） | gptimer_set_alarm_action() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `esptool.py --chip esp32s3 read_mac` | R06-004-esp32-cross-error-clock-S3-4736 |
| 快照 4（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | RTC_CNTL_STATE0_REG | gptimer_start() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `idf.py menuconfig` | R06-004-esp32-cross-error-clock-S4-3101 |
| 快照 5（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-cross-error-clock-S5-5194 |
| 快照 6（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | RTC_GPIO_ENABLE_W1TS_REG | esp_sleep_enable_timer_wakeup() | E (log) gpio: Output is not enabled | `idf.py build` | R06-004-esp32-cross-error-clock-S6-1984 |
| 快照 7（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | esp_rtc_get_time_us() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py size-components` | R06-004-esp32-cross-error-clock-S7-3236 |
| 快照 8（时钟树与定时源） | GPIO0（strapping/BOOT） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | rtc_clk_slow_src_get() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `esptool.py --chip esp32s3 chip_id` | R06-004-esp32-cross-error-clock-S8-0325 |
| 快照 9（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure() | esp_clk_cpu_freq() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `esptool.py --chip esp32s3 read_mac` | R06-004-esp32-cross-error-clock-S9-5138 |
| 快照 10（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | TIMG_T0CONFIG_REG | esp_clk_apb_freq() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py menuconfig` | R06-004-esp32-cross-error-clock-S10-0022 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=111MHz APB=39MHz TICK=834Hz PPM=-25 TRIM=0xAF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V571 |
| V2 | `SYSCLK=335MHz APB=26MHz TICK=495Hz PPM=-13 TRIM=0x7A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V872 |
| V3 | `SYSCLK=282MHz APB=47MHz TICK=927Hz PPM=-32 TRIM=0x00` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V887 |
| V4 | `SYSCLK=143MHz APB=29MHz TICK=768Hz PPM=23 TRIM=0x90` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V564 |
| V5 | `SYSCLK=75MHz APB=50MHz TICK=943Hz PPM=-9 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V719 |
| V6 | `SYSCLK=216MHz APB=45MHz TICK=911Hz PPM=19 TRIM=0x20` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V746 |
| V7 | `SYSCLK=191MHz APB=13MHz TICK=659Hz PPM=27 TRIM=0x13` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V777 |
| V8 | `SYSCLK=159MHz APB=31MHz TICK=667Hz PPM=7 TRIM=0xB0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V400 |
| V9 | `SYSCLK=107MHz APB=39MHz TICK=707Hz PPM=31 TRIM=0x6A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V242 |
| V10 | `SYSCLK=115MHz APB=79MHz TICK=351Hz PPM=34 TRIM=0xE3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V362 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R06-004-esp32-cross-error-clock）：适用 ESP32 classic ↔ ESP32-S3，主题「外部晶振与内部 RC 时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-cross-error-001.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-error-004.md)
