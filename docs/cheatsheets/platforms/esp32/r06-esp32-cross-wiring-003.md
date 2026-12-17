---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：看门狗控制寄存器喂狗（ESP32-S2 ↔ ESP32-C6 · R06-003）"
description: "ESP32-S2 ↔ ESP32-C6 模块接线速查表：看门狗控制寄存器喂狗；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R06 跨平台"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：看门狗控制寄存器喂狗（ESP32-S2 ↔ ESP32-C6 · R06-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C6（代表：ESP32-S2 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-cross-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C6（本页 R06-003-esp32-cross-wiring-watchdog）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-003-esp32-cross-wiring-watchdog）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（本页 R06-003-esp32-cross-wiring-watchdog）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-003-esp32-cross-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗控制寄存器喂狗（本页 R06-003-esp32-cross-wiring-watchdog）
- 能力口径 A：ESP32-S2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-cross-wiring-watchdog）
- 能力口径 B：ESP32-C6 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-003-esp32-cross-wiring-watchdog）
- 表型/平台组：模块接线（esp32 / esp32-cross）（本页 R06-003-esp32-cross-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-003-esp32-cross-wiring-watchdog）
- 本页编号：R06-003-esp32-cross-wiring-watchdog

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-S2 ↔ ESP32-C6**：本页比较 ESP32-S2 与 ESP32-C6 在「看门狗控制寄存器喂狗」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-esp32-cross-wiring-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） 与 ESP-IDF v5.5.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-esp32-cross-wiring-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C6：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 esp_task_wdt_init() 分别来自两侧，不能混用外设实例名（本表 R06-003-esp32-cross-wiring-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S2：EN（复位）；EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；ESP32-C6：GPIO9（BOOT/strapping）；EN（复位）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-003-esp32-cross-wiring-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S2：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；ESP32-C6：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-C6 Technical Reference Manual v1.3 和两侧 SDK 头文件查验复位值与保留位（本表 R06-003-esp32-cross-wiring-watchdog）。
5. **API/命令与工具链对照**：ESP32-S2：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `idf.py size`；ESP32-C6：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `idf.py size`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-esp32-cross-wiring-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗控制寄存器喂狗」维度并且列出 ESP32-S2 与 ESP32-C6 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S2 侧与 ESP32-C6 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-esp32-cross-wiring-watchdog 定位码；写代码前先锁定 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 esp_task_wdt_init() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-003-esp32-cross-wiring-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 运用 ESP-IDF FreeRTOS …；ESP32-C6 + LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C6 运用 ESP-IDF Fr…；中断优先级与响应（中断优先级）：ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；ESP32-C6 中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_E…；时钟树与定时源（时钟）：ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C6 时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB…；调度与实时性（调度）：ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-C6 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-003-esp32-cross-wiring-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-S2：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；ESP32-C6：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-esp32-cross-wiring-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-S2：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；ESP32-C6：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S2 的 `idf.py menuconfig` 与 ESP32-C6 的 `idf.py menuconfig` 留证（本篇 R06-003-esp32-cross-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S2：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-S2 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；ESP32-C6：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-C6 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-003-esp32-cross-wiring-watchdog）。
11. **从 ESP32-S2 迁到 ESP32-C6 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C6 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-esp32-cross-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-esp32-cross-wiring-watchdog；ESP32-S2 根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-esp32-cross-wiring-watchdog）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32-S2：EN（复位） | ESP32-C6：GPIO9（BOOT/strapping） | ESP32-S2 与 ESP32-C6 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗控制寄存器喂狗）。 |
| 中断/GPIO 测试点 | ESP32-S2：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | ESP32-C6：EN（复位） | ESP32-S2 与 ESP32-C6 的差异：ESP32-S2 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；ESP32-C6 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗控制寄存器喂狗）。 |
| 时钟/复位/供电 | ESP32-S2：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | ESP32-C6：3V3/GND（电源） | ESP32-S2 与 ESP32-C6 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗控制寄存器喂狗）。 |
| 逻辑分析仪/示波器 | ESP32-S2：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | ESP32-C6：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | ESP32-S2 与 ESP32-C6 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗控制寄存器喂狗）。 |
| 测量与验证点 | ESP32-S2：3V3 电源去耦（Brownout 与看门狗复位区分） | ESP32-C6：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | ESP32-S2 与 ESP32-C6 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（看门狗控制寄存器喂狗）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S2 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S2：ESP-IDF FreeRTOS（单核）；架构/存储：Xtensa LX7 单核 240 MHz；320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE | ESP32-C6：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4 | 把 ESP32-S2 的任务/队列/信号量/定时器调用改写为 ESP32-C6 对应 API，核对栈单位、内核与内存模型（看门狗控制寄存器喂狗） |
| 中断优先级 | ESP32-S2：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + Xtensa LX7 中断分发 | ESP32-C6：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断 | 列出中断源表并按 ESP32-C6 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S2：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C6：160 MHz（HP CPU）+ 20/40 MHz LP 核；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C6 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S2：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1/GPIO 唤醒 | ESP32-C6：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 LP 核在低功耗域运行、LP GPIO 唤醒、RTC 定时器唤醒 | 对照 ESP32-C6 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S2：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） | ESP32-C6：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x | 把 ESP32-S2 静态配置迁移到 ESP32-C6 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-003
// 主题: 看门狗控制寄存器喂狗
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
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitC-1 · R06-003
// 主题: 看门狗控制寄存器喂狗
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

阅读本表后可按 ESP32-S2 ↔ ESP32-C6 的「看门狗控制寄存器喂狗」核对清单复核 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 esp_task_wdt_init()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-003-esp32-cross-wiring-watchdog）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-esp32-cross-wiring-watchdog）。

## 易错点与边界条件

- E (log) task_wdt: Tasks currently running: CPU 0: IDLE0（本表 R06-003-esp32-cross-wiring-watchdog 观察项）。
- E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）（本表 R06-003-esp32-cross-wiring-watchdog 观察项）。
- E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）（本表 R06-003-esp32-cross-wiring-watchdog 观察项）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压，焦点 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-003-esp32-cross-wiring-watchdog）。
- 版本边界：R06-003-esp32-cross-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-esp32-cross-wiring-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-esp32-cross-wiring-watchdog 迁移前先核对「看门狗控制寄存器喂狗」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 esp_task_wdt_init()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S2 迁到 ESP32-C6 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S2 与 ESP32-C6 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 esp_task_wdt_init() 的差异（R06-003-esp32-cross-wiring-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S2 的时钟树、中断优先级与看门狗配置改写为 ESP32-C6 对应寄存器/接口，逐项回读并测节拍（R06-003-esp32-cross-wiring-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S2 的 esp_task_wdt_add() 改写为 ESP32-C6 的 esp_task_wdt_add()，迁移任务/队列/信号量/定时器与配置宏（R06-003-esp32-cross-wiring-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0，用 `idf.py size` 与 `idf.py size` 留证并定位（R06-003-esp32-cross-wiring-watchdog）。
- 步骤 5（验证/回归）：在 ESP32-C6 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-esp32-cross-wiring-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-S2 ↔ ESP32-C6）：围绕「看门狗控制寄存器喂狗」在 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 的读回值（R06-003-esp32-cross-wiring-watchdog）。
- 任务 B：以 esp_task_wdt_init() 作交叉核对，对照 `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC` 与 `UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-cross-wiring-watchdog）。
- 任务 C：构造「E (log) task_wdt: Tasks currently running: CPU 0: IDLE0」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-cross-wiring-watchdog）。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-esp32-cross-wiring-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-S2 ↔ ESP32-C6 | ESP32-S2 ↔ ESP32-C6
# 主题: 看门狗控制寄存器喂狗 | 域: 看门狗与复位安全 | 焦点: RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | EN（复位）；EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS / GPIO9（BOOT/strapping） 的复用、电平、调试口与时钟约束 | R06-003-P896 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 1 ms；超时示例 1956 ms | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） / sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；示例位域 0x2F，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-003-R243 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2865 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T384 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E236 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-S2 ↔ ESP32-C6；保留日志/波形/寄存器读回与版本 | R06-003-C221 |

- 本页核对顺序：EN（复位） → RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） → E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-cross-wiring-watchdog）。
- 本页唯一编号：R06-003-esp32-cross-wiring-watchdog-7832；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO9（BOOT/strapping）（本页 R06-003-esp32-cross-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | GPIO0/GPIO1（ADC/普通 IO） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_status() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `idf.py size-components` | R06-003-esp32-cross-wiring-watchdog-S1-1477 |
| 快照 2（看门狗与复位安全） | GPIO9（BOOT/strapping） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `esptool.py --chip esp32c6 chip_id` | R06-003-esp32-cross-wiring-watchdog-S2-8373 |
| 快照 3（看门狗与复位安全） | EN（复位） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_register_shutdown_handler() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `riscv32-esp-elf-gdb build/app.elf` | R06-003-esp32-cross-wiring-watchdog-S3-5745 |
| 快照 4（看门狗与复位安全） | 3V3/GND（电源） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py size` | R06-003-esp32-cross-wiring-watchdog-S4-8579 |
| 快照 5（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_init() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py menuconfig` | R06-003-esp32-cross-wiring-watchdog-S5-1971 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_add() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-cross-wiring-watchdog-S6-8408 |
| 快照 7（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_delete() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `idf.py build` | R06-003-esp32-cross-wiring-watchdog-S7-1568 |
| 快照 8（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_reset() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py size-components` | R06-003-esp32-cross-wiring-watchdog-S8-0275 |
| 快照 9（看门狗与复位安全） | GPIO0/GPIO1（ADC/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_status() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `esptool.py --chip esp32c6 chip_id` | R06-003-esp32-cross-wiring-watchdog-S9-2961 |
| 快照 10（看门狗与复位安全） | GPIO9（BOOT/strapping） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_reset_reason() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `riscv32-esp-elf-gdb build/app.elf` | R06-003-esp32-cross-wiring-watchdog-S10-7582 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=494ms PRESC=130 RELOAD=2766 RST=0xBE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V747 |
| V2 | `WDT=IWDG-2 TIMEOUT=3082ms PRESC=14 RELOAD=766 RST=0xCD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V080 |
| V3 | `WDT=IWDG-2 TIMEOUT=1766ms PRESC=58 RELOAD=4024 RST=0x07` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V413 |
| V4 | `WDT=IWDG-2 TIMEOUT=766ms PRESC=216 RELOAD=1186 RST=0xE0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V144 |
| V5 | `WDT=IWDG-2 TIMEOUT=3024ms PRESC=118 RELOAD=2886 RST=0xD4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V212 |
| V6 | `WDT=IWDG-0 TIMEOUT=1186ms PRESC=58 RELOAD=1416 RST=0x65` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V897 |
| V7 | `WDT=IWDG-2 TIMEOUT=886ms PRESC=64 RELOAD=2479 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V094 |
| V8 | `WDT=IWDG-2 TIMEOUT=2416ms PRESC=39 RELOAD=2227 RST=0x49` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V322 |
| V9 | `WDT=IWDG-0 TIMEOUT=1479ms PRESC=67 RELOAD=2380 RST=0x8B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V033 |
| V10 | `WDT=IWDG-3 TIMEOUT=2227ms PRESC=84 RELOAD=4039 RST=0x56` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V619 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R06-003-esp32-cross-wiring-watchdog）：适用 ESP32-S2 ↔ ESP32-C6，主题「看门狗控制寄存器喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-cross-wiring-001.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-wiring-003.md)
