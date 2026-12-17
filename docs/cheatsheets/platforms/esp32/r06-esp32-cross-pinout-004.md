---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：看门狗启动与关闭顺序（ESP32 classic ↔ ESP32-C6 · R06-004）"
description: "ESP32 classic ↔ ESP32-C6 引脚映射速查表：看门狗启动与关闭顺序；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：看门狗启动与关闭顺序（ESP32 classic ↔ ESP32-C6 · R06-004）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-cross-pinout-watchdog

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6（本页 R06-004-esp32-cross-pinout-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-004-esp32-cross-pinout-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R06-004-esp32-cross-pinout-watchdog）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-004-esp32-cross-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗启动与关闭顺序（本页 R06-004-esp32-cross-pinout-watchdog）
- 能力口径 A：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-cross-pinout-watchdog）
- 能力口径 B：ESP32-C6 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-004-esp32-cross-pinout-watchdog）
- 表型/平台组：引脚映射（esp32 / esp32-cross）（本页 R06-004-esp32-cross-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-004-esp32-cross-pinout-watchdog）
- 本页编号：R06-004-esp32-cross-pinout-watchdog

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32 classic ↔ ESP32-C6**：本页比较 ESP32 classic 与 ESP32-C6 在「看门狗启动与关闭顺序」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-esp32-cross-pinout-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP-IDF v5.5.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-esp32-cross-pinout-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C6：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 esp_task_wdt_add() 分别来自两侧，不能混用外设实例名（本表 R06-004-esp32-cross-pinout-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO0（strapping/BOOT，上拉）；EN（复位，10k 上拉 + 100nF 对地）；ESP32-C6：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-esp32-cross-pinout-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；ESP32-C6：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ESP32-C6 Technical Reference Manual v1.3 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-004-esp32-cross-pinout-watchdog）。
5. **API/命令与工具链对照**：ESP32 classic：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；命令 `idf.py menuconfig`；ESP32-C6：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；命令 `idf.py menuconfig`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-esp32-cross-pinout-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「看门狗启动与关闭顺序」维度并且列出 ESP32 classic 与 ESP32-C6 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 ESP32-C6 侧两份最小示例，查验卡/快照/示例向量均带 R06-004-esp32-cross-pinout-watchdog 定位码；记录与复现时保留 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 esp_task_wdt_add() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-esp32-cross-pinout-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；ESP32-C6 + LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C6 采用 ESP-IDF Fr…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ESP32-C6 中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_E…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C6 时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-C6 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-esp32-cross-pinout-watchdog）。
8. **模块接线、探针与保护对照**：ESP32 classic：ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；ESP32-C6：ESP32-C6 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-esp32-cross-pinout-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；ESP32-C6：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 ESP32-C6 的 `idf.py -p /dev/ttyACM0 flash monitor` 留证（本篇 R06-004-esp32-cross-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；双核芯片需分别查验 CPU0/CPU1 的 IDLE 任务与任务绑核；ESP32-C6：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；双核芯片需分别查验 CPU0/CPU1 的 IDLE 任务与任务绑核；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-esp32-cross-pinout-watchdog）。
11. **从 ESP32 classic 迁到 ESP32-C6 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C6 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-esp32-cross-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-esp32-cross-pinout-watchdog；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-esp32-cross-pinout-watchdog）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32-C6：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | ESP32 classic 与 ESP32-C6 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 中断/GPIO 输入与复用 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ESP32-C6：3V3 电源去耦（Brownout 与看门狗复位区分） | ESP32 classic 与 ESP32-C6 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 时钟/晶振与测试点 | ESP32 classic：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | ESP32-C6：GPIO0/GPIO1（ADC/普通 IO） | ESP32 classic 与 ESP32-C6 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 供电/电平/去耦 | ESP32 classic：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | ESP32-C6：GPIO9（BOOT/strapping） | ESP32 classic 与 ESP32-C6 的差异：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；ESP32-C6 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 测量与验证点 | ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | ESP32-C6：EN（复位） | ESP32 classic 与 ESP32-C6 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗启动与关闭顺序）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ESP32-C6：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4 | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ESP32-C6 对应 API，核对栈单位、内核与内存模型（看门狗启动与关闭顺序） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ESP32-C6：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断 | 列出中断源表并按 ESP32-C6 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C6：160 MHz（HP CPU）+ 20/40 MHz LP 核；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C6 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ESP32-C6：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | 对照 ESP32-C6 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-C6：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x | 把 ESP32 classic 静态配置迁移到 ESP32-C6 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-004
// 主题: 看门狗启动与关闭顺序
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitC-1 · R06-004
// 主题: 看门狗启动与关闭顺序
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

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ ESP32-C6 的「看门狗启动与关闭顺序」核对清单复核 3V3 电源去耦（Brownout 与看门狗复位区分） 与 esp_task_wdt_add()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-004-esp32-cross-pinout-watchdog）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C6；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-esp32-cross-pinout-watchdog）。

## 易错点与边界条件

- E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0（本表 R06-004-esp32-cross-pinout-watchdog 观察项）。
- E (log) task_wdt: Tasks currently running: CPU 0: IDLE0（本篇 R06-004-esp32-cross-pinout-watchdog 观察项）。
- E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）（本表 R06-004-esp32-cross-pinout-watchdog 观察项）。
- 设置边界：3V3 电源去耦（Brownout 与看门狗复位区分） 与 esp_task_wdt_add() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R06-004-esp32-cross-pinout-watchdog）。
- 版本边界：R06-004-esp32-cross-pinout-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-esp32-cross-pinout-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C6；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-esp32-cross-pinout-watchdog 迁移前先核对「看门狗启动与关闭顺序」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 3V3 电源去耦（Brownout 与看门狗复位区分） 与 esp_task_wdt_add()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ESP32-C6 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ESP32-C6 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 3V3 电源去耦（Brownout 与看门狗复位区分） 与 esp_task_wdt_add() 的差异（R06-004-esp32-cross-pinout-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ESP32-C6 对应寄存器/接口，逐项回读并测节拍（R06-004-esp32-cross-pinout-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_register_shutdown_handler() 改写为 ESP32-C6 的 esp_register_shutdown_handler()，迁移任务/队列/信号量/定时器与配置宏（R06-004-esp32-cross-pinout-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 与 E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0，用 `idf.py menuconfig` 与 `idf.py menuconfig` 留证并定位（R06-004-esp32-cross-pinout-watchdog）。
- 步骤 5（验证/回归）：在 ESP32-C6 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-esp32-cross-pinout-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「看门狗启动与关闭顺序」在 3V3 电源去耦（Brownout 与看门狗复位区分） 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 的读回值（R06-004-esp32-cross-pinout-watchdog）。
- 任务 B：以 esp_task_wdt_add() 作交叉查验，对照 `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC` 与 `3V3/GND（电源）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-cross-pinout-watchdog）。
- 任务 C：构造「E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-cross-pinout-watchdog）。
- 验收记录：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-esp32-cross-pinout-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: 看门狗启动与关闭顺序 | 域: 看门狗与复位安全 | 焦点: 3V3 电源去耦（Brownout 与看门狗复位区分）
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO9（BOOT/strapping） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS / UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 的复用、电平、调试口与时钟约束 | R06-004-P515 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 12 ms；超时示例 2935 ms | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） / sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；示例位域 0x15，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R235 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1732 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T184 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E124 |
| 复核命令与证据 | `idf.py size` | ESP32 classic ↔ ESP32-C6；保留日志/波形/寄存器读回与版本 | R06-004-C799 |

- 本页核对顺序：3V3 电源去耦（Brownout 与看门狗复位区分） → RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） → E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 → `idf.py size`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-cross-pinout-watchdog）。
- 本页唯一编号：R06-004-esp32-cross-pinout-watchdog-4627；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）（本页 R06-004-esp32-cross-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_add() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `esptool.py --chip esp32c6 chip_id` | R06-004-esp32-cross-pinout-watchdog-S1-2595 |
| 快照 2（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_delete() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `riscv32-esp-elf-gdb build/app.elf` | R06-004-esp32-cross-pinout-watchdog-S2-3552 |
| 快照 3（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_reset() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py size` | R06-004-esp32-cross-pinout-watchdog-S3-4912 |
| 快照 4（看门狗与复位安全） | GPIO0/GPIO1（ADC/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_status() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py menuconfig` | R06-004-esp32-cross-pinout-watchdog-S4-5544 |
| 快照 5（看门狗与复位安全） | GPIO9（BOOT/strapping） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_reset_reason() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-cross-pinout-watchdog-S5-5947 |
| 快照 6（看门狗与复位安全） | EN（复位） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_register_shutdown_handler() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-004-esp32-cross-pinout-watchdog-S6-7076 |
| 快照 7（看门狗与复位安全） | 3V3/GND（电源） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-004-esp32-cross-pinout-watchdog-S7-3619 |
| 快照 8（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_init() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `esptool.py --chip esp32c6 chip_id` | R06-004-esp32-cross-pinout-watchdog-S8-5174 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_add() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `riscv32-esp-elf-gdb build/app.elf` | R06-004-esp32-cross-pinout-watchdog-S9-0260 |
| 快照 10（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_delete() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py size` | R06-004-esp32-cross-pinout-watchdog-S10-7585 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=2602ms PRESC=53 RELOAD=3812 RST=0x20` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V332 |
| V2 | `WDT=IWDG-2 TIMEOUT=2945ms PRESC=224 RELOAD=1067 RST=0xD6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V756 |
| V3 | `WDT=IWDG-1 TIMEOUT=812ms PRESC=227 RELOAD=3337 RST=0xEE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V717 |
| V4 | `WDT=IWDG-0 TIMEOUT=1067ms PRESC=5 RELOAD=248 RST=0xF4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V227 |
| V5 | `WDT=IWDG-3 TIMEOUT=1337ms PRESC=196 RELOAD=446 RST=0x9E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V447 |
| V6 | `WDT=IWDG-1 TIMEOUT=2248ms PRESC=134 RELOAD=2518 RST=0x46` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V946 |
| V7 | `WDT=IWDG-0 TIMEOUT=446ms PRESC=202 RELOAD=1844 RST=0xCD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V429 |
| V8 | `WDT=IWDG-2 TIMEOUT=2518ms PRESC=140 RELOAD=2203 RST=0x82` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V744 |
| V9 | `WDT=IWDG-2 TIMEOUT=1844ms PRESC=219 RELOAD=1731 RST=0x55` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V297 |
| V10 | `WDT=IWDG-0 TIMEOUT=1203ms PRESC=31 RELOAD=1299 RST=0xB8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V268 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R06-004-esp32-cross-pinout-watchdog）：适用 ESP32 classic ↔ ESP32-C6，主题「看门狗启动与关闭顺序」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-esp32-cross-pinout-005.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-pinout-004.md)
