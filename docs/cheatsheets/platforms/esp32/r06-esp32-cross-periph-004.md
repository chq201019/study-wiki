---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：RTC 时钟源与低频时钟校准（ESP32-S2 ↔ ESP32-C3 · R06-004）"
description: "ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：RTC 时钟源与低频时钟校准；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R06 跨平台"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：RTC 时钟源与低频时钟校准（ESP32-S2 ↔ ESP32-C3 · R06-004）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-cross-peripheral-clock

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3（本页 R06-004-esp32-cross-peripheral-clock）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R06-004-esp32-cross-peripheral-clock）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-004-esp32-cross-peripheral-clock）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-004-esp32-cross-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC 时钟源与低频时钟校准（本页 R06-004-esp32-cross-peripheral-clock）
- 能力口径 A：ESP32-S2 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-cross-peripheral-clock）
- 能力口径 B：ESP32-C3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-cross-peripheral-clock）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）（本页 R06-004-esp32-cross-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-004-esp32-cross-peripheral-clock）
- 本页编号：R06-004-esp32-cross-peripheral-clock

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-S2 ↔ ESP32-C3**：本页比较 ESP32-S2 与 ESP32-C3 在「RTC 时钟源与低频时钟校准」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-esp32-cross-peripheral-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-esp32-cross-peripheral-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO0（BOOT/strapping） 与 gptimer_start() 分别来自两侧，不能混用外设实例名（本表 R06-004-esp32-cross-peripheral-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S2：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出复核）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量；ESP32-C3：主晶振与负载电容（按模组规格书，靠近芯片放置）；32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出复核）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-esp32-cross-peripheral-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S2：TIMG_T1CONFIG_REG；TIMG_RTCCALICFG_REG；ESP32-C3：TIMG_T1CONFIG_REG；TIMG_RTCCALICFG_REG；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-C3 Technical Reference Manual v1.3 和两侧 SDK 头文件比对复位值与保留位（本表 R06-004-esp32-cross-peripheral-clock）。
5. **API/命令与工具链对照**：ESP32-S2：esp_timer_create()；gptimer_new_timer()；命令 `idf.py -p /dev/ttyUSB0 flash monitor`；ESP32-C3：esp_timer_create()；gptimer_new_timer()；命令 `esptool.py --chip esp32c3 read_mac`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-esp32-cross-peripheral-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「RTC 时钟源与低频时钟校准」维度并且列出 ESP32-S2 与 ESP32-C3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S2 侧与 ESP32-C3 侧两份最小示例，查验卡/快照/示例向量均带 R06-004-esp32-cross-peripheral-clock 定位码；评审与测试时重点看 GPIO0（BOOT/strapping） 与 gptimer_start() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-esp32-cross-peripheral-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 运用 ESP-IDF FreeRTOS …；ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；看门狗与复位安全（看门狗）：ESP32-S2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-esp32-cross-peripheral-clock）。
8. **模块接线、探针与保护对照**：ESP32-S2：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；ESP32-C3：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-004-esp32-cross-peripheral-clock）。
9. **错误码/现象与定位方法对照**：ESP32-S2：E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；E (log) gpio: GPIO 46 只能作为输入；ESP32-C3：E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；E (log) gpio: gpio_set_level: GPIO output not enabled；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S2 的 `esptool.py --chip esp32s2 chip_id` 与 ESP32-C3 的 `idf.py menuconfig` 留证（本篇 R06-004-esp32-cross-peripheral-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S2：ESP32-S2 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；ESP32-C3：ESP32-C3 的 CPU 时钟档位（160 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-esp32-cross-peripheral-clock）。
11. **从 ESP32-S2 迁到 ESP32-C3 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C3 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-esp32-cross-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-esp32-cross-peripheral-clock；ESP32-S2 根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-esp32-cross-peripheral-clock）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S2：TIMG_T1CONFIG_REG | ESP32-C3：TIMG_T1CONFIG_REG | ESP32-S2 与 ESP32-C3 的差异：ESP32-S2 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ESP32-C3 的 CPU 时钟档位（160 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |
| 时钟/复位/定时器寄存器 | ESP32-S2：TIMG_RTCCALICFG_REG | ESP32-C3：TIMG_RTCCALICFG_REG | ESP32-S2 与 ESP32-C3 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |
| 看门狗/低功耗寄存器 | ESP32-S2：RTC_CNTL_STATE0_REG | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-S2 与 ESP32-C3 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |
| 状态/错误标志 | ESP32-S2：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | ESP32-C3：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | ESP32-S2 与 ESP32-C3 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |
| 配置顺序与回读 | ESP32-S2：RTC_CNTL_WAKEUP_STATE_REG | ESP32-C3：RTC_GPIO_ENABLE_W1TS_REG | ESP32-S2 与 ESP32-C3 的差异：ESP32-S2 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ESP32-C3 的 CPU 时钟档位（160 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTC 时钟源与低频时钟校准）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S2 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S2：ESP-IDF FreeRTOS（单核）；架构/存储：Xtensa LX7 单核 240 MHz；320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | 把 ESP32-S2 的任务/队列/信号量/定时器调用改写为 ESP32-C3 对应 API，核对栈单位、内核与内存模型（RTC 时钟源与低频时钟校准） |
| 中断优先级 | ESP32-S2：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + Xtensa LX7 中断分发 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | 列出中断源表并按 ESP32-C3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S2：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S2：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | 对照 ESP32-C3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S2：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32-S2 静态配置迁移到 ESP32-C3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-004
// 主题: RTC 时钟源与低频时钟校准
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
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-004
// 主题: RTC 时钟源与低频时钟校准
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

本篇面向 ESP32-S2 ↔ ESP32-C3（ESP32-S2 ↔ ESP32-C3）的「RTC 时钟源与低频时钟校准」场景，先锁定焦点接口 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 gptimer_start()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-004-esp32-cross-peripheral-clock）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-esp32-cross-peripheral-clock）。

## 易错点与边界条件

- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本篇 R06-004-esp32-cross-peripheral-clock 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）（本表 R06-004-esp32-cross-peripheral-clock 观察项）。
- E (log) gpio: gpio_set_level: GPIO output not enabled（本表 R06-004-esp32-cross-peripheral-clock 观察项）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-004-esp32-cross-peripheral-clock）。
- 版本边界：R06-004-esp32-cross-peripheral-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-esp32-cross-peripheral-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-esp32-cross-peripheral-clock 迁移前先核对「RTC 时钟源与低频时钟校准」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 gptimer_start()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S2 迁到 ESP32-C3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S2 与 ESP32-C3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 gptimer_start() 的差异（R06-004-esp32-cross-peripheral-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S2 的时钟树、中断优先级与看门狗配置改写为 ESP32-C3 对应寄存器/接口，逐项回读并测节拍（R06-004-esp32-cross-peripheral-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S2 的 esp_timer_create() 改写为 ESP32-C3 的 esp_timer_create()，迁移任务/队列/信号量/定时器与配置宏（R06-004-esp32-cross-peripheral-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） 与 E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽），用 `idf.py -p /dev/ttyUSB0 flash monitor` 与 `esptool.py --chip esp32c3 read_mac` 留证并定位（R06-004-esp32-cross-peripheral-clock）。
- 步骤 5（验证/回归）：在 ESP32-C3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-esp32-cross-peripheral-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「RTC 时钟源与低频时钟校准」在 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `esp_pm 电源管理设置：CONFIG_PM_ENABLE / esp_pm_configure()` 的读回值（R06-004-esp32-cross-peripheral-clock）。
- 任务 B：以 gptimer_start() 作交叉排查，对照 `TIMG_T0CONFIG_REG` 与 `EN（复位/芯片使能）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-cross-peripheral-clock）。
- 任务 C：构造「esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-cross-peripheral-clock）。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：时钟树与定时源（交叉五类）｜R06-004｜本表 R06-004-esp32-cross-peripheral-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: RTC 时钟源与低频时钟校准 | 域: 时钟树与定时源 | 焦点: GPIO0/GPIO1（ADC1/普通 IO，RTC 域）
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对）；GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | TIMG_T1CONFIG_REG / 主晶振与负载电容（按模组规格书，靠近芯片放置） 的复用、电平、调试口与时钟约束 | R06-004-P299 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 20 ms；超时示例 2762 ms | TIMG_T0ALARMHI_REG / TIMG_RTCCALICFG_REG；示例位域 0x30，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-004-R614 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2471 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T543 |
| 保护/恢复与错误项 | 错误示例：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E141 |
| 复核命令与证据 | `idf.py build` | ESP32-S2 ↔ ESP32-C3；保留日志/波形/寄存器读回与版本 | R06-004-C728 |

- 本页核对顺序：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） → TIMG_T0ALARMHI_REG → APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-cross-peripheral-clock）。
- 本页唯一编号：R06-004-esp32-cross-peripheral-clock-4626；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 主晶振与负载电容（按模组规格书，靠近芯片放置）（本页 R06-004-esp32-cross-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | TIMG_T1CONFIG_REG | gptimer_set_alarm_action() | E (log) gpio: gpio_set_level: GPIO output not enabled | `idf.py build` | R06-004-esp32-cross-peripheral-clock-S1-2378 |
| 快照 2（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_RTCCALICFG_REG | gptimer_start() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py size-components` | R06-004-esp32-cross-peripheral-clock-S2-1147 |
| 快照 3（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC_CNTL_STATE0_REG | esp_pm_configure() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `esptool.py --chip esp32c3 chip_id` | R06-004-esp32-cross-peripheral-clock-S3-2589 |
| 快照 4（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `esptool.py --chip esp32c3 read_mac` | R06-004-esp32-cross-peripheral-clock-S4-0141 |
| 快照 5（时钟树与定时源） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | RTC_GPIO_ENABLE_W1TS_REG | esp_rtc_get_time_us() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py menuconfig` | R06-004-esp32-cross-peripheral-clock-S5-7445 |
| 快照 6（时钟树与定时源） | GPIO10（普通 IO/RTC） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | rtc_clk_slow_src_get() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-cross-peripheral-clock-S6-6453 |
| 快照 7（时钟树与定时源） | EN（复位/芯片使能） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | esp_clk_cpu_freq() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py build` | R06-004-esp32-cross-peripheral-clock-S7-1594 |
| 快照 8（时钟树与定时源） | VDD3P3/3V3/GND（电源） | esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure() | esp_clk_apb_freq() | E (log) gpio: gpio_set_level: GPIO output not enabled | `idf.py size-components` | R06-004-esp32-cross-peripheral-clock-S8-7275 |
| 快照 9（时钟树与定时源） | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | TIMG_T0CONFIG_REG | esp_timer_get_time() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `esptool.py --chip esp32c3 chip_id` | R06-004-esp32-cross-peripheral-clock-S9-3046 |
| 快照 10（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_T0ALARMLO_REG | esp_timer_create() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `esptool.py --chip esp32c3 read_mac` | R06-004-esp32-cross-peripheral-clock-S10-0992 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=413MHz APB=75MHz TICK=104Hz PPM=33 TRIM=0xE6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V398 |
| V2 | `SYSCLK=231MHz APB=16MHz TICK=573Hz PPM=-28 TRIM=0x19` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V025 |
| V3 | `SYSCLK=252MHz APB=35MHz TICK=472Hz PPM=-2 TRIM=0x22` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V463 |
| V4 | `SYSCLK=121MHz APB=24MHz TICK=838Hz PPM=-35 TRIM=0x2F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V639 |
| V5 | `SYSCLK=220MHz APB=30MHz TICK=685Hz PPM=25 TRIM=0xFA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V936 |
| V6 | `SYSCLK=86MHz APB=57MHz TICK=905Hz PPM=-26 TRIM=0xF1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V832 |
| V7 | `SYSCLK=133MHz APB=97MHz TICK=414Hz PPM=38 TRIM=0x1F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V953 |
| V8 | `SYSCLK=353MHz APB=56MHz TICK=578Hz PPM=-27 TRIM=0xA5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V824 |
| V9 | `SYSCLK=62MHz APB=40MHz TICK=453Hz PPM=-7 TRIM=0x94` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V848 |
| V10 | `SYSCLK=126MHz APB=95MHz TICK=953Hz PPM=-23 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V687 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R06-004-esp32-cross-peripheral-clock）：适用 ESP32-S2 ↔ ESP32-C3，主题「RTC 时钟源与低频时钟校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-esp32-cross-periph-005.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-periph-004.md)
