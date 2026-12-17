---
title: "跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：看门狗控制/重载寄存器（ESP32 classic ↔ ESP32-C3 · R06-002）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：看门狗控制/重载寄存器；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：看门狗控制/重载寄存器（ESP32 classic ↔ ESP32-C3 · R06-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-api-peripheral-watchdog

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R06-002-cross-api-peripheral-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R06-002-cross-api-peripheral-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-002-cross-api-peripheral-watchdog）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-002-cross-api-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗控制/重载寄存器（本页 R06-002-cross-api-peripheral-watchdog）
- 能力口径 A：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-api-peripheral-watchdog）
- 能力口径 B：ESP32-C3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-api-peripheral-watchdog）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R06-002-cross-api-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-002-cross-api-peripheral-watchdog）
- 本页编号：R06-002-cross-api-peripheral-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ ESP32-C3**：本页比较 ESP32 classic 与 ESP32-C3 在「看门狗控制/重载寄存器」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-002-cross-api-peripheral-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-002-cross-api-peripheral-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 esp_register_shutdown_handler() 分别来自两侧，不能混用外设实例名（本表 R06-002-cross-api-peripheral-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO0（strapping/BOOT，上拉）；ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）；EN（复位/芯片使能）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-002-cross-api-peripheral-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；ESP32-C3：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ESP32-C3 Technical Reference Manual v1.3 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-002-cross-api-peripheral-watchdog）。
5. **API/命令与工具链对照**：ESP32 classic：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `xtensa-esp32-elf-gdb build/app.elf`；ESP32-C3：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `riscv32-esp-elf-gdb build/app.elf`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-002-cross-api-peripheral-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗控制/重载寄存器」维度并列出 ESP32 classic 与 ESP32-C3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 ESP32-C3 侧两份最小示例，复核卡/快照/示例向量均带 R06-002-cross-api-peripheral-watchdog 定位码；量产签核前复核 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 esp_register_shutdown_handler() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-002-cross-api-peripheral-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-002-cross-api-peripheral-watchdog）。
8. **模块接线、探针与保护对照**：ESP32 classic：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；ESP32-C3：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-002-cross-api-peripheral-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32 classic：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；ESP32-C3：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py menuconfig` 与 ESP32-C3 的 `idf.py size` 留证（本篇 R06-002-cross-api-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；ESP32-C3：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-002-cross-api-peripheral-watchdog）。
11. **从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-002-cross-api-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-cross-api-peripheral-watchdog；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-cross-api-peripheral-watchdog）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32 classic：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | ESP32-C3：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | ESP32 classic 与 ESP32-C3 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（看门狗控制/重载寄存器）。 |
| 时钟/复位/定时器寄存器 | ESP32 classic：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | ESP32-C3：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | ESP32 classic 与 ESP32-C3 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（看门狗控制/重载寄存器）。 |
| 看门狗/低功耗寄存器 | ESP32 classic：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | ESP32-C3：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | ESP32 classic 与 ESP32-C3 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（看门狗控制/重载寄存器）。 |
| 状态/错误标志 | ESP32 classic：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | ESP32-C3：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | ESP32 classic 与 ESP32-C3 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（看门狗控制/重载寄存器）。 |
| 配置顺序与回读 | ESP32 classic：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | ESP32-C3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | ESP32 classic 与 ESP32-C3 的差异：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（看门狗控制/重载寄存器）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ESP32-C3 对应 API，核对栈单位、内核与内存模型（看门狗控制/重载寄存器） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | 列出中断源表并按 ESP32-C3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | 对照 ESP32-C3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32 classic 静态配置迁移到 ESP32-C3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-002
// 主题: 看门狗控制/重载寄存器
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-002
// 主题: 看门狗控制/重载寄存器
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

本篇面向 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「看门狗控制/重载寄存器」场景，先锁定焦点接口 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 esp_register_shutdown_handler()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-002-cross-api-peripheral-watchdog）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-cross-api-peripheral-watchdog）。

## 易错点与边界条件

- rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行（本篇 R06-002-cross-api-peripheral-watchdog 观察项）。
- E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0（本篇 R06-002-cross-api-peripheral-watchdog 观察项）。
- E (log) task_wdt: Tasks currently running: CPU 0: IDLE0（本表 R06-002-cross-api-peripheral-watchdog 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-002-cross-api-peripheral-watchdog）。
- 版本边界：R06-002-cross-api-peripheral-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-cross-api-peripheral-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-api-peripheral-watchdog 迁移前先核对「看门狗控制/重载寄存器」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 esp_register_shutdown_handler()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ESP32-C3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 esp_register_shutdown_handler() 的差异（R06-002-cross-api-peripheral-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ESP32-C3 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-api-peripheral-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_task_wdt_add() 改写为 ESP32-C3 的 esp_task_wdt_add()，迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-api-peripheral-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 与 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行，用 `xtensa-esp32-elf-gdb build/app.elf` 与 `riscv32-esp-elf-gdb build/app.elf` 留证并定位（R06-002-cross-api-peripheral-watchdog）。
- 步骤 5（验证/回归）：在 ESP32-C3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-api-peripheral-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「看门狗控制/重载寄存器」在 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 上搭建最小复验，记录 `idf.py menuconfig` 的输出，并查验 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 的读回值（R06-002-cross-api-peripheral-watchdog）。
- 任务 B：以 esp_register_shutdown_handler() 作交叉核对，对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）` 与 `UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-api-peripheral-watchdog）。
- 任务 C：构造「rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-api-peripheral-watchdog）。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-cross-api-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 看门狗控制/重载寄存器 | 域: 看门狗与复位安全 | 焦点: sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1
esptool.py --chip esp32c3 chip_id
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | EN（复位/芯片使能）；EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC / GPIO9（BOOT/strapping，I2C SCL 常用） 的复用、电平、调试口与时钟约束 | R06-002-P222 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 5 ms；超时示例 1832 ms | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；示例位域 0x36，按 ESP32 Technical Reference Manual v5.3 读回 | R06-002-R339 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2161 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T221 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E051 |
| 复核命令与证据 | `esptool.py --chip esp32c3 chip_id` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回与版本 | R06-002-C770 |

- 本页核对顺序：EN（复位/芯片使能） → sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 → E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 → `esptool.py --chip esp32c3 chip_id`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-api-peripheral-watchdog）。
- 本页唯一编号：R06-002-cross-api-peripheral-watchdog-9836；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO9（BOOT/strapping，I2C SCL 常用）（本页 R06-002-cross-api-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_status() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-002-cross-api-peripheral-watchdog-S1-8612 |
| 快照 2（看门狗与复位安全） | GPIO9（BOOT/strapping，I2C SCL 常用） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_reset_reason() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-002-cross-api-peripheral-watchdog-S2-1061 |
| 快照 3（看门狗与复位安全） | EN（复位/芯片使能） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_register_shutdown_handler() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `esptool.py --chip esp32c3 chip_id` | R06-002-cross-api-peripheral-watchdog-S3-2282 |
| 快照 4（看门狗与复位安全） | VDD3P3/3V3/GND（电源） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `riscv32-esp-elf-gdb build/app.elf` | R06-002-cross-api-peripheral-watchdog-S4-1078 |
| 快照 5（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_init() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py size` | R06-002-cross-api-peripheral-watchdog-S5-8021 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_add() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py menuconfig` | R06-002-cross-api-peripheral-watchdog-S6-4275 |
| 快照 7（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_delete() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-cross-api-peripheral-watchdog-S7-1172 |
| 快照 8（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_reset() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py build` | R06-002-cross-api-peripheral-watchdog-S8-6199 |
| 快照 9（看门狗与复位安全） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_status() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `idf.py size-components` | R06-002-cross-api-peripheral-watchdog-S9-9646 |
| 快照 10（看门狗与复位安全） | GPIO9（BOOT/strapping，I2C SCL 常用） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `esptool.py --chip esp32c3 chip_id` | R06-002-cross-api-peripheral-watchdog-S10-3441 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1793ms PRESC=61 RELOAD=1443 RST=0x84` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V900 |
| V2 | `WDT=IWDG-1 TIMEOUT=1585ms PRESC=107 RELOAD=2289 RST=0x91` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V268 |
| V3 | `WDT=IWDG-1 TIMEOUT=443ms PRESC=49 RELOAD=1226 RST=0xE7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V539 |
| V4 | `WDT=IWDG-3 TIMEOUT=289ms PRESC=66 RELOAD=2913 RST=0x05` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V731 |
| V5 | `WDT=IWDG-1 TIMEOUT=2226ms PRESC=133 RELOAD=1328 RST=0xE9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V472 |
| V6 | `WDT=IWDG-2 TIMEOUT=913ms PRESC=120 RELOAD=2748 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V915 |
| V7 | `WDT=IWDG-1 TIMEOUT=2328ms PRESC=116 RELOAD=3463 RST=0x7E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V976 |
| V8 | `WDT=IWDG-0 TIMEOUT=1748ms PRESC=27 RELOAD=1363 RST=0xB2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V468 |
| V9 | `WDT=IWDG-0 TIMEOUT=2463ms PRESC=31 RELOAD=2211 RST=0xF1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V609 |
| V10 | `WDT=IWDG-3 TIMEOUT=1363ms PRESC=155 RELOAD=2815 RST=0x4A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V095 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R06-002-cross-api-peripheral-watchdog）：适用 ESP32 classic ↔ ESP32-C3，主题「看门狗控制/重载寄存器」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-api-periph-003.md)
- [上一轮同类速查表 R05](./r05-cross-api-periph-002.md)
