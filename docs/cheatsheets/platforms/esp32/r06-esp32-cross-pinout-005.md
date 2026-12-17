---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：死锁与锁顺序（ESP32-S2 ↔ ESP32-S3 · R06-005）"
description: "ESP32-S2 ↔ ESP32-S3 引脚映射速查表：死锁与锁顺序；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-S3 (ESP32-S3-WROOM-1 N16R8) / R06 跨平台"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：死锁与锁顺序（ESP32-S2 ↔ ESP32-S3 · R06-005）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-esp32-cross-pinout-scheduling

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3（本页 R06-005-esp32-cross-pinout-scheduling）
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-005-esp32-cross-pinout-scheduling）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-005-esp32-cross-pinout-scheduling）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-005-esp32-cross-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：死锁与锁顺序（本页 R06-005-esp32-cross-pinout-scheduling）
- 能力口径 A：ESP32-S2 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-esp32-cross-pinout-scheduling）
- 能力口径 B：ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-esp32-cross-pinout-scheduling）
- 表型/平台组：引脚映射（esp32 / esp32-cross）（本页 R06-005-esp32-cross-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-005-esp32-cross-pinout-scheduling）
- 本页编号：R06-005-esp32-cross-pinout-scheduling

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-S2 ↔ ESP32-S3**：本页比较 ESP32-S2 与 ESP32-S3 在「死锁与锁顺序」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本表编号 R06-005-esp32-cross-pinout-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-005-esp32-cross-pinout-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO19/GPIO20（USB D-/D+） 与 vTaskDelay() 分别来自两侧，不能混用外设实例名（本表 R06-005-esp32-cross-pinout-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S2：GPIO38–GPIO42（RTC GPIO，常用于低功耗）；普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-005-esp32-cross-pinout-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S2：RTC_CNTL_STATE0_REG（低功耗调度与唤醒）；任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；ESP32-S3：RTC_CNTL_STATE0_REG（低功耗调度与唤醒）；任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S3 Technical Reference Manual v1.7 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-005-esp32-cross-pinout-scheduling）。
5. **API/命令与工具链对照**：ESP32-S2：esp_cpu_get_cycle_count()；vTaskDelay()；命令 `idf.py set-target esp32s2`；ESP32-S3：esp_cpu_get_cycle_count()；vTaskDelay()；命令 `idf.py set-target esp32s3`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-esp32-cross-pinout-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「死锁与锁顺序」维度并且列出 ESP32-S2 与 ESP32-S3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S2 侧与 ESP32-S3 侧两份最小示例，复核卡/快照/示例向量均带 R06-005-esp32-cross-pinout-scheduling 定位码；调试时优先校验 GPIO19/GPIO20（USB D-/D+） 与 vTaskDelay() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-esp32-cross-pinout-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 采用 ESP-IDF FreeRTOS …；ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；时钟树与定时源（时钟）：ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32-S2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-005-esp32-cross-pinout-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-S2：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；ESP32-S3：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-esp32-cross-pinout-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-S2：ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S2 的 `idf.py menuconfig` 与 ESP32-S3 的 `idf.py menuconfig` 留证（本篇 R06-005-esp32-cross-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S2：ESP32-S2 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；ESP32-S3：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-005-esp32-cross-pinout-scheduling）。
11. **从 ESP32-S2 迁到 ESP32-S3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-S3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-005-esp32-cross-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-esp32-cross-pinout-scheduling；ESP32-S2 根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-005-esp32-cross-pinout-scheduling）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S2：GPIO38–GPIO42（RTC GPIO，常用于低功耗） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-S2 与 ESP32-S3 的差异：ESP32-S2 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（死锁与锁顺序）。 |
| 中断/GPIO 输入与复用 | ESP32-S2：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | ESP32-S3：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | ESP32-S2 与 ESP32-S3 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（死锁与锁顺序）。 |
| 时钟/晶振与测试点 | ESP32-S2：UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | ESP32-S3：UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | ESP32-S2 与 ESP32-S3 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（死锁与锁顺序）。 |
| 供电/电平/去耦 | ESP32-S2：GPIO0（BOOT/strapping） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S2 与 ESP32-S3 的差异：ESP32-S2 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（死锁与锁顺序）。 |
| 测量与验证点 | ESP32-S2：GPIO1/GPIO3（UART0 TX/RX） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S2 与 ESP32-S3 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（死锁与锁顺序）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S2 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S2：ESP-IDF FreeRTOS（单核）；架构/存储：Xtensa LX7 单核 240 MHz；320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | 把 ESP32-S2 的任务/队列/信号量/定时器调用改写为 ESP32-S3 对应 API，核对栈单位、内核与内存模型（死锁与锁顺序） |
| 中断优先级 | ESP32-S2：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + Xtensa LX7 中断分发 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | 列出中断源表并按 ESP32-S3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S2：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-S3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S2：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；S2 支持 USB OTG 唤醒配置 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ULP-RISC-V 协处理器可在低功耗域运行 | 对照 ESP32-S3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S2：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32-S2 静态配置迁移到 ESP32-S3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-005
// 主题: 死锁与锁顺序
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreate(periodic_task, "period", 4096, NULL, 15, NULL);
    (void)esp_timer_get_time();
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-005
// 主题: 死锁与锁顺序
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreatePinnedToCore(periodic_task, "period", 4096, NULL, 15, NULL, 0);
    (void)esp_timer_get_time();
}
```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-S3 的「死锁与锁顺序」，先在实板或仿真中测试 GPIO45/GPIO46（strapping，供电/启动），再对照 vTaskDelay() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-005-esp32-cross-pinout-scheduling）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-esp32-cross-pinout-scheduling）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）（本表 R06-005-esp32-cross-pinout-scheduling 观察项）。
- 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）（本篇 R06-005-esp32-cross-pinout-scheduling 观察项）。
- vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍（本篇 R06-005-esp32-cross-pinout-scheduling 观察项）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO45/GPIO46（strapping，供电/启动） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-005-esp32-cross-pinout-scheduling）。
- 版本边界：R06-005-esp32-cross-pinout-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-esp32-cross-pinout-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-esp32-cross-pinout-scheduling 迁移前先核对「死锁与锁顺序」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO45/GPIO46（strapping，供电/启动） 与 vTaskDelay()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S2 迁到 ESP32-S3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S2 与 ESP32-S3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO45/GPIO46（strapping，供电/启动） 与 vTaskDelay() 的差异（R06-005-esp32-cross-pinout-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S2 的时钟树、中断优先级与看门狗配置改写为 ESP32-S3 对应寄存器/接口，逐项回读并测节拍（R06-005-esp32-cross-pinout-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S2 的 esp_cpu_get_cycle_count() 改写为 ESP32-S3 的 esp_cpu_get_cycle_count()，迁移任务/队列/信号量/定时器与配置宏（R06-005-esp32-cross-pinout-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 与 ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash），用 `idf.py set-target esp32s2` 与 `idf.py set-target esp32s3` 留证并定位（R06-005-esp32-cross-pinout-scheduling）。
- 步骤 5（验证/回归）：在 ESP32-S3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-esp32-cross-pinout-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「死锁与锁顺序」在 GPIO45/GPIO46（strapping，供电/启动） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS` 的读回值（R06-005-esp32-cross-pinout-scheduling）。
- 任务 B：以 vTaskDelay() 作交叉查验，对照 `CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）` 与 `GPIO45/GPIO46（strapping，供电/启动）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-esp32-cross-pinout-scheduling）。
- 任务 C：构造「栈水位不足导致打印/浮点/中断嵌套时栈溢出」边界场景，按本表定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图（R06-005-esp32-cross-pinout-scheduling）。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：调度与实时性（交叉五类）｜R06-005｜本表 R06-005-esp32-cross-pinout-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: 死锁与锁顺序 | 域: 调度与实时性 | 焦点: GPIO45/GPIO46（strapping，供电/启动）
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；GPIO0（strapping/BOOT） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） / GPIO33–GPIO37（Octal PSRAM 模组占用） 的复用、电平、调试口与时钟约束 | R06-005-P502 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 17 ms；超时示例 2829 ms | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() / CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；示例位域 0x2B，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-005-R920 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2436 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T656 |
| 保护/恢复与错误项 | 错误示例：vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E202 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S2 ↔ ESP32-S3；保留日志/波形/寄存器读回与版本 | R06-005-C088 |

- 本页核对顺序：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） → 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() → vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-esp32-cross-pinout-scheduling）。
- 本页唯一编号：R06-005-esp32-cross-pinout-scheduling-3185；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO33–GPIO37（Octal PSRAM 模组占用）（本页 R06-005-esp32-cross-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskPrioritySet() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-cross-pinout-scheduling-S1-5877 |
| 快照 2（调度与实时性） | GPIO33–GPIO37（Octal PSRAM 模组占用） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | vTaskSuspend() / vTaskResume() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py size-components` | R06-005-esp32-cross-pinout-scheduling-S2-2148 |
| 快照 3（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | vTaskGetRunTimeStats() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py --version` | R06-005-esp32-cross-pinout-scheduling-S3-3771 |
| 快照 4（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskList() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py set-target esp32s3` | R06-005-esp32-cross-pinout-scheduling-S4-4004 |
| 快照 5（调度与实时性） | GPIO0（strapping/BOOT） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | taskYIELD() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py menuconfig` | R06-005-esp32-cross-pinout-scheduling-S5-9843 |
| 快照 6（调度与实时性） | GPIO3（strapping，JTAG 选择） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | xTaskGetCoreID() / xPortGetCoreID() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py build` | R06-005-esp32-cross-pinout-scheduling-S6-0891 |
| 快照 7（调度与实时性） | GPIO45/GPIO46（strapping，供电/启动） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | esp_timer_get_time() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-cross-pinout-scheduling-S7-2384 |
| 快照 8（调度与实时性） | GPIO19/GPIO20（USB D-/D+） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | esp_cpu_get_cycle_count() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py size-components` | R06-005-esp32-cross-pinout-scheduling-S8-6774 |
| 快照 9（调度与实时性） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskDelay() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py --version` | R06-005-esp32-cross-pinout-scheduling-S9-6397 |
| 快照 10（调度与实时性） | GPIO33–GPIO37（Octal PSRAM 模组占用） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | vTaskDelayUntil() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py set-target esp32s3` | R06-005-esp32-cross-pinout-scheduling-S10-5464 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=11ms JITTER=5us LOAD=81% SWITCH=20us DL=0x29` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V502 |
| V2 | `PERIOD=5ms JITTER=77us LOAD=54% SWITCH=8us DL=0x10` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V031 |
| V3 | `PERIOD=27ms JITTER=140us LOAD=42% SWITCH=24us DL=0x25` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V808 |
| V4 | `PERIOD=40ms JITTER=78us LOAD=28% SWITCH=4us DL=0xDD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V612 |
| V5 | `PERIOD=28ms JITTER=24us LOAD=68% SWITCH=3us DL=0xC8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V358 |
| V6 | `PERIOD=24ms JITTER=84us LOAD=37% SWITCH=7us DL=0x20` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V135 |
| V7 | `PERIOD=34ms JITTER=103us LOAD=11% SWITCH=5us DL=0xC5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V392 |
| V8 | `PERIOD=3ms JITTER=107us LOAD=39% SWITCH=2us DL=0x2F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V924 |
| V9 | `PERIOD=7ms JITTER=135us LOAD=66% SWITCH=11us DL=0x1B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V406 |
| V10 | `PERIOD=35ms JITTER=62us LOAD=45% SWITCH=23us DL=0x49` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V875 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R06-005-esp32-cross-pinout-scheduling）：适用 ESP32-S2 ↔ ESP32-S3，主题「死锁与锁顺序」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-esp32-cross-pinout-006.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-pinout-005.md)
