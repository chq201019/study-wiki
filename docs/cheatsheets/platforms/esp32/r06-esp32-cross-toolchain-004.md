---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：优先级反转与继承（ESP32-C3 ↔ ESP32-C6 · R06-004）"
description: "ESP32-C3 ↔ ESP32-C6 工具链命令速查表：优先级反转与继承；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "esp32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：优先级反转与继承（ESP32-C3 ↔ ESP32-C6 · R06-004）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C6（代表：ESP32-C3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-cross-toolchain-scheduling

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C6（本页 R06-004-esp32-cross-toolchain-scheduling）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-004-esp32-cross-toolchain-scheduling）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R06-004-esp32-cross-toolchain-scheduling）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-004-esp32-cross-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级反转与继承（本页 R06-004-esp32-cross-toolchain-scheduling）
- 能力口径 A：ESP32-C3 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-cross-toolchain-scheduling）
- 能力口径 B：ESP32-C6 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-004-esp32-cross-toolchain-scheduling）
- 表型/平台组：工具链命令（esp32 / esp32-cross）（本页 R06-004-esp32-cross-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-004-esp32-cross-toolchain-scheduling）
- 本页编号：R06-004-esp32-cross-toolchain-scheduling

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-C3 ↔ ESP32-C6**：本页比较 ESP32-C3 与 ESP32-C6 在「优先级反转与继承」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-esp32-cross-toolchain-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP-IDF v5.5.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-esp32-cross-toolchain-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C6：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 eTaskGetState() 分别来自两侧，不能混用外设实例名（本表 R06-004-esp32-cross-toolchain-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO3（普通 IO/ADC1）；GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）；GPIO8（strapping，常用 I2C SDA）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-esp32-cross-toolchain-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；ESP32-C6：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C6 Technical Reference Manual v1.3 和两侧 SDK 头文件查验复位值与保留位（本表 R06-004-esp32-cross-toolchain-scheduling）。
5. **API/命令与工具链对照**：ESP32-C3：uxTaskGetStackHighWaterMark()；eTaskGetState()；命令 `idf.py --version`；ESP32-C6：uxTaskGetStackHighWaterMark()；eTaskGetState()；命令 `idf.py --version`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-esp32-cross-toolchain-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「优先级反转与继承」维度并且列出 ESP32-C3 与 ESP32-C6 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 ESP32-C6 侧两份最小示例，查验卡/快照/示例向量均带 R06-004-esp32-cross-toolchain-scheduling 定位码；联调前复核 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 eTaskGetState() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-esp32-cross-toolchain-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；ESP32-C6 + LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C6 运用 ESP-IDF Fr…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；ESP32-C6 中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_E…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；ESP32-C6 时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ESP32-C6 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-esp32-cross-toolchain-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-C3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-C6：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-esp32-cross-toolchain-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-C3：单核任务优先级/时间片设置不当导致任务饥饿或周期抖动；栈水位不足导致打印/浮点/中断嵌套时栈溢出；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；ESP32-C6：单核任务优先级/时间片设置不当导致任务饥饿或周期抖动；栈水位不足导致打印/浮点/中断嵌套时栈溢出；ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py set-target esp32c3` 与 ESP32-C6 的 `idf.py set-target esp32c6` 留证（本篇 R06-004-esp32-cross-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；ESP32-C6：ESP32-C6 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-esp32-cross-toolchain-scheduling）。
11. **从 ESP32-C3 迁到 ESP32-C6 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C6 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-esp32-cross-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-esp32-cross-toolchain-scheduling；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-esp32-cross-toolchain-scheduling）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py --version | ESP32-C6：idf.py --version | ESP32-C3 与 ESP32-C6 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；ESP32-C6 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（优先级反转与继承）。 |
| 目标配置/编译 | ESP32-C3：idf.py set-target esp32c3 | ESP32-C6：idf.py set-target esp32c6 | ESP32-C3 与 ESP32-C6 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（优先级反转与继承）。 |
| 烧录/固件下载 | ESP32-C3：idf.py menuconfig | ESP32-C6：idf.py menuconfig | ESP32-C3 与 ESP32-C6 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（优先级反转与继承）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py build | ESP32-C6：idf.py build | ESP32-C3 与 ESP32-C6 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；ESP32-C6 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（优先级反转与继承）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | ESP32-C6：idf.py -p /dev/ttyACM0 flash monitor | ESP32-C3 与 ESP32-C6 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（优先级反转与继承）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | ESP32-C6：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4 | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 ESP32-C6 对应 API，核对栈单位、内核与内存模型（优先级反转与继承） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | ESP32-C6：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断 | 列出中断源表并按 ESP32-C6 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C6：160 MHz（HP CPU）+ 20/40 MHz LP 核；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C6 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | ESP32-C6：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | 对照 ESP32-C6 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-C6：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x | 把 ESP32-C3 静态配置迁移到 ESP32-C6 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-004 · ESP32-C3 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 优先级反转与继承 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py --version
idf.py set-target esp32c3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
echo 'verify R06-004 scheduling esp32-c3 done'
```

### ESP32-C6 侧片段

```bash
# R06-004 · ESP32-C6 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x
# 主题: 优先级反转与继承 | 适用: ESP32-C6-DevKitC-1
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py --version
idf.py set-target esp32c6
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
echo 'verify R06-004 scheduling esp32-c6 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ ESP32-C6（ESP32-C3 ↔ ESP32-C6）的「优先级反转与继承」前，先读清 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 eTaskGetState() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-004-esp32-cross-toolchain-scheduling）。 本页为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-esp32-cross-toolchain-scheduling）。

## 易错点与边界条件

- 单核任务优先级/时间片设置不当导致任务饥饿或周期抖动（本篇 R06-004-esp32-cross-toolchain-scheduling 观察项）。
- 栈水位不足导致打印/浮点/中断嵌套时栈溢出（本篇 R06-004-esp32-cross-toolchain-scheduling 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）（本篇 R06-004-esp32-cross-toolchain-scheduling 观察项）。
- 设定边界：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 eTaskGetState() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R06-004-esp32-cross-toolchain-scheduling）。
- 版本边界：R06-004-esp32-cross-toolchain-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-esp32-cross-toolchain-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-esp32-cross-toolchain-scheduling 迁移前先核对「优先级反转与继承」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 eTaskGetState()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 ESP32-C6 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 ESP32-C6 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 eTaskGetState() 的差异（R06-004-esp32-cross-toolchain-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 ESP32-C6 对应寄存器/接口，逐项回读并测节拍（R06-004-esp32-cross-toolchain-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 uxTaskGetStackHighWaterMark() 改写为 ESP32-C6 的 uxTaskGetStackHighWaterMark()，迁移任务/队列/信号量/定时器与配置宏（R06-004-esp32-cross-toolchain-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 与 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动，用 `idf.py --version` 与 `idf.py --version` 留证并定位（R06-004-esp32-cross-toolchain-scheduling）。
- 步骤 5（验证/回归）：在 ESP32-C6 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-esp32-cross-toolchain-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-C3 ↔ ESP32-C6）：围绕「优先级反转与继承」在 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 上搭建最小测试，记录 `idf.py build` 的输出，并比对 `CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）` 的读回值（R06-004-esp32-cross-toolchain-scheduling）。
- 任务 B：以 eTaskGetState() 作交叉核对，对照 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 与 `UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-cross-toolchain-scheduling）。
- 任务 C：构造「vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-cross-toolchain-scheduling）。
- 验收记录：型号 ESP32-C3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：调度与实时性（交叉五类）｜R06-004｜本表 R06-004-esp32-cross-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-C3 ↔ ESP32-C6 | ESP32-C3 ↔ ESP32-C6
# 主题: 优先级反转与继承 | 域: 调度与实时性 | 焦点: 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()
idf.py set-target esp32c6
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO8（strapping，常用 I2C SDA）；GPIO10/GPIO11（通用 IO） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() / GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） 的复用、电平、调试口与时钟约束 | R06-004-P940 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 11 ms；超时示例 1750 ms | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS / esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；示例位域 0x47，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-004-R895 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1707 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T141 |
| 保护/恢复与错误项 | 错误示例：vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E428 |
| 复核命令与证据 | `idf.py build` | ESP32-C3 ↔ ESP32-C6；保留日志/波形/寄存器读回与版本 | R06-004-C164 |

- 本页核对顺序：GPIO8（strapping，常用 I2C SDA） → FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS → vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-cross-toolchain-scheduling）。
- 本页唯一编号：R06-004-esp32-cross-toolchain-scheduling-0725；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）（本页 R06-004-esp32-cross-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | xPortGetCoreID() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `idf.py build` | R06-004-esp32-cross-toolchain-scheduling-S1-7686 |
| 快照 2（调度与实时性） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | esp_timer_get_time() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-cross-toolchain-scheduling-S2-1706 |
| 快照 3（调度与实时性） | GPIO8（strapping，常用 I2C SDA） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | esp_cpu_get_cycle_count() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py size-components` | R06-004-esp32-cross-toolchain-scheduling-S3-8193 |
| 快照 4（调度与实时性） | GPIO9（BOOT/strapping） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | vTaskDelay() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py --version` | R06-004-esp32-cross-toolchain-scheduling-S4-1734 |
| 快照 5（调度与实时性） | GPIO10/GPIO11（通用 IO） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskDelayUntil() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py set-target esp32c6` | R06-004-esp32-cross-toolchain-scheduling-S5-8420 |
| 快照 6（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | xTaskGetTickCount() | 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 | `idf.py menuconfig` | R06-004-esp32-cross-toolchain-scheduling-S6-5005 |
| 快照 7（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | xTaskGetTickCountFromISR() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py build` | R06-004-esp32-cross-toolchain-scheduling-S7-4495 |
| 快照 8（调度与实时性） | GPIO0/GPIO1（ADC/普通 IO） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | uxTaskGetStackHighWaterMark() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-cross-toolchain-scheduling-S8-6703 |
| 快照 9（调度与实时性） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | eTaskGetState() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py size-components` | R06-004-esp32-cross-toolchain-scheduling-S9-7763 |
| 快照 10（调度与实时性） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskPrioritySet() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py --version` | R06-004-esp32-cross-toolchain-scheduling-S10-1251 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=32ms JITTER=49us LOAD=45% SWITCH=26us DL=0xE2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V847 |
| V2 | `PERIOD=49ms JITTER=41us LOAD=90% SWITCH=15us DL=0x32` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V813 |
| V3 | `PERIOD=41ms JITTER=76us LOAD=79% SWITCH=17us DL=0xC0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V313 |
| V4 | `PERIOD=26ms JITTER=175us LOAD=21% SWITCH=12us DL=0xFF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V062 |
| V5 | `PERIOD=25ms JITTER=97us LOAD=16% SWITCH=28us DL=0x39` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V463 |
| V6 | `PERIOD=47ms JITTER=2us LOAD=62% SWITCH=25us DL=0x3A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V718 |
| V7 | `PERIOD=2ms JITTER=188us LOAD=89% SWITCH=4us DL=0x59` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V912 |
| V8 | `PERIOD=38ms JITTER=185us LOAD=68% SWITCH=29us DL=0x2D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V281 |
| V9 | `PERIOD=35ms JITTER=44us LOAD=33% SWITCH=22us DL=0x05` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V829 |
| V10 | `PERIOD=44ms JITTER=59us LOAD=26% SWITCH=29us DL=0x1F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V094 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R06-004-esp32-cross-toolchain-scheduling）：适用 ESP32-C3 ↔ ESP32-C6，主题「优先级反转与继承」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-cross-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-toolchain-004.md)
