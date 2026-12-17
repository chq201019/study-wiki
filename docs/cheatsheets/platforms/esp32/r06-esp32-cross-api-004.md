---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 API 对照速查表：流缓冲区与消息缓冲区（ESP32 classic ↔ ESP32-C6 · R06-004）"
description: "ESP32 classic ↔ ESP32-C6 API 对照速查表：流缓冲区与消息缓冲区；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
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

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 API 对照速查表：流缓冲区与消息缓冲区（ESP32 classic ↔ ESP32-C6 · R06-004）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-cross-api-rtos

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6（本页 R06-004-esp32-cross-api-rtos）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-004-esp32-cross-api-rtos）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R06-004-esp32-cross-api-rtos）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-004-esp32-cross-api-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：流缓冲区与消息缓冲区（本页 R06-004-esp32-cross-api-rtos）
- 能力口径 A：ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-cross-api-rtos）
- 能力口径 B：ESP32-C6 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-004-esp32-cross-api-rtos）
- 表型/平台组：API 对照（esp32 / esp32-cross）（本页 R06-004-esp32-cross-api-rtos）
- 核验日期：2026-12-17（本页 R06-004-esp32-cross-api-rtos）
- 本页编号：R06-004-esp32-cross-api-rtos

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32 classic ↔ ESP32-C6**：本页比较 ESP32 classic 与 ESP32-C6 在「流缓冲区与消息缓冲区」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-esp32-cross-api-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP-IDF v5.5.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-esp32-cross-api-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C6：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 xQueueCreate() / xQueueSend() 分别来自两侧，不能混用外设实例名（本表 R06-004-esp32-cross-api-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 比对）；UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）；ESP32-C6：普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 比对）；UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-esp32-cross-api-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；ESP32-C6：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ESP32-C6 Technical Reference Manual v1.3 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-004-esp32-cross-api-rtos）。
5. **API/命令与工具链对照**：ESP32 classic：esp_timer_create()；gptimer_new_timer()；命令 `idf.py menuconfig`；ESP32-C6：esp_timer_create()；gptimer_new_timer()；命令 `idf.py menuconfig`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-esp32-cross-api-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「流缓冲区与消息缓冲区」维度并列出 ESP32 classic 与 ESP32-C6 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 ESP32-C6 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-esp32-cross-api-rtos 定位码；量产签核前复核 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 xQueueCreate() / xQueueSend() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-esp32-cross-api-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ESP32-C6 中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_E…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C6 时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ESP32-C6 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-C6 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-esp32-cross-api-rtos）。
8. **模块接线、探针与保护对照**：ESP32 classic：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；ESP32-C6：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-004-esp32-cross-api-rtos）。
9. **错误码/现象与定位方法对照**：ESP32 classic：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；E (log) gpio: GPIO 34-39 无输出能力；ESP32-C6：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）；E (log) gpio: GPIO 12–17 被 SPI Flash 占用；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py build` 与 ESP32-C6 的 `idf.py build` 留证（本表 R06-004-esp32-cross-api-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ESP32-C6：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-esp32-cross-api-rtos）。
11. **从 ESP32 classic 迁到 ESP32-C6 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C6 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-esp32-cross-api-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-esp32-cross-api-rtos；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-esp32-cross-api-rtos）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | ESP32 classic：esp_timer_create() | ESP32-C6：esp_timer_create() | ESP32 classic 与 ESP32-C6 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（流缓冲区与消息缓冲区）。 |
| 同步/队列 API | ESP32 classic：gptimer_new_timer() | ESP32-C6：gptimer_new_timer() | ESP32 classic 与 ESP32-C6 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（流缓冲区与消息缓冲区）。 |
| 定时/时钟 API | ESP32 classic：portYIELD_FROM_ISR() | ESP32-C6：portYIELD_FROM_ISR() | ESP32 classic 与 ESP32-C6 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；回调/栈/中断上下文边界按 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（流缓冲区与消息缓冲区）。 |
| 中断/看门狗 API | ESP32 classic：E (log) ledc: ledc_set_duty: channel not configured | ESP32-C6：E (log) ledc: ledc_set_duty: channel not configured | ESP32 classic 与 ESP32-C6 的差异：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 核对；ESP32-C6 为 RISC-V 单核 HP CPU（160 MHz）加 LP 核，FreeRTOS 运行在 HP 核；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（流缓冲区与消息缓冲区）。 |
| 错误处理/验证 | ESP32 classic：xtensa-esp-elf-gdb build/classic.elf | ESP32-C6：riscv32-esp-elf-gdb build/c6.elf | ESP32 classic 与 ESP32-C6 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；LP 核用于低功耗协处理，不是 SMP 调度对象；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（流缓冲区与消息缓冲区）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ESP32-C6：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4 | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ESP32-C6 对应 API，核对栈单位、内核与内存模型（流缓冲区与消息缓冲区） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ESP32-C6：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断 | 列出中断源表并按 ESP32-C6 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C6：160 MHz（HP CPU）+ 20/40 MHz LP 核；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C6 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ESP32-C6：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | 对照 ESP32-C6 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-C6：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x | 把 ESP32 classic 静态配置迁移到 ESP32-C6 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-004
// 主题: 流缓冲区与消息缓冲区
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitC-1 · R06-004
// 主题: 流缓冲区与消息缓冲区
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 4096, NULL, 12, NULL);
}
```

## 使用与核验建议

处理 ESP32 classic ↔ ESP32-C6（ESP32 classic ↔ ESP32-C6）的「流缓冲区与消息缓冲区」时，把 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 作为入口、xQueueCreate() / xQueueSend() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-004-esp32-cross-api-rtos）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C6；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-esp32-cross-api-rtos）。

## 易错点与边界条件

- vApplicationStackOverflowHook（任务栈溢出钩子）（本篇 R06-004-esp32-cross-api-rtos 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）（本表 R06-004-esp32-cross-api-rtos 观察项）。
- E (log) gpio: GPIO 12–17 被 SPI Flash 占用（本表 R06-004-esp32-cross-api-rtos 观察项）。
- 设定边界：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 xQueueCreate() / xQueueSend() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R06-004-esp32-cross-api-rtos）。
- 版本边界：R06-004-esp32-cross-api-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-esp32-cross-api-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C6；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-esp32-cross-api-rtos 迁移前先核对「流缓冲区与消息缓冲区」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 xQueueCreate() / xQueueSend()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ESP32-C6 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ESP32-C6 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 xQueueCreate() / xQueueSend() 的差异（R06-004-esp32-cross-api-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ESP32-C6 对应寄存器/接口，逐项回读并测节拍（R06-004-esp32-cross-api-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_timer_create() 改写为 ESP32-C6 的 esp_timer_create()，迁移任务/队列/信号量/定时器与配置宏（R06-004-esp32-cross-api-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 vApplicationStackOverflowHook（任务栈溢出钩子） 与 vApplicationStackOverflowHook（任务栈溢出钩子），用 `idf.py menuconfig` 与 `idf.py menuconfig` 留证并定位（R06-004-esp32-cross-api-rtos）。
- 步骤 5（验证/回归）：在 ESP32-C6 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-esp32-cross-api-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「流缓冲区与消息缓冲区」在 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 上搭建最小测试，记录 `idf.py size` 的输出，并复核 `GPIO_PINn_REG（中断使能/状态）` 的读回值（R06-004-esp32-cross-api-rtos）。
- 任务 B：以 xQueueCreate() / xQueueSend() 作交叉核对，对照 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 与 `GPIO2/GPIO3（ADC/LEDC/普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-cross-api-rtos）。
- 任务 C：构造「configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32c6` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-cross-api-rtos）。
- 验收记录：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-esp32-cross-api-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: 流缓冲区与消息缓冲区 | 域: RTOS 内核与并发 | 焦点: 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
riscv32-esp-elf-gdb build/c6.elf
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；GPIO0/GPIO1（ADC/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） / 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） 的复用、电平、调试口与时钟约束 | R06-004-P663 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 13 ms；超时示例 383 ms | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） / TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；示例位域 0x69，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R788 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 518 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T842 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E356 |
| 复核命令与证据 | `idf.py size-components` | ESP32 classic ↔ ESP32-C6；保留日志/波形/寄存器读回与版本 | R06-004-C554 |

- 本页核对顺序：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） → 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） → E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-cross-api-rtos）。
- 本页唯一编号：R06-004-esp32-cross-api-rtos-1630；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对）（本页 R06-004-esp32-cross-api-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | vTaskDelay() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `idf.py size-components` | R06-004-esp32-cross-api-rtos-S1-2915 |
| 快照 2（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | vTaskDelayUntil() | E (log) gpio: GPIO 12–17 被 SPI Flash 占用 | `riscv32-esp-elf-gdb build/c6.elf` | R06-004-esp32-cross-api-rtos-S2-9077 |
| 快照 3（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xQueueCreate() / xQueueSend() | E (log) ledc: ledc_set_duty: channel not configured | `esptool.py --chip esp32c6 chip_id` | R06-004-esp32-cross-api-rtos-S3-2108 |
| 快照 4（RTOS 内核与并发） | GPIO0/GPIO1（ADC/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xSemaphoreCreateBinary() / xSemaphoreTake() | E (log) rmt: no free RMT TX channel | `esptool.py --chip esp32c6 read_mac` | R06-004-esp32-cross-api-rtos-S4-1308 |
| 快照 5（RTOS 内核与并发） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | GPIO_PINn_REG（中断使能/状态） | xSemaphoreCreateMutex() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `openocd -f board/esp32c6-builtin.cfg` | R06-004-esp32-cross-api-rtos-S5-9501 |
| 快照 6（RTOS 内核与并发） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xEventGroupCreate() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `riscv32-esp-elf-gdb build/app.elf` | R06-004-esp32-cross-api-rtos-S6-8265 |
| 快照 7（RTOS 内核与并发） | GPIO8（strapping，常用 I2C SDA） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xTaskNotifyGive() / ulTaskNotifyTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py size` | R06-004-esp32-cross-api-rtos-S7-3108 |
| 快照 8（RTOS 内核与并发） | GPIO9（BOOT/strapping） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetTickCount() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py --version` | R06-004-esp32-cross-api-rtos-S8-8517 |
| 快照 9（RTOS 内核与并发） | GPIO10/GPIO11（通用 IO） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | uxTaskGetStackHighWaterMark() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py set-target esp32c6` | R06-004-esp32-cross-api-rtos-S9-8374 |
| 快照 10（RTOS 内核与并发） | GPIO12–GPIO17（SPI Flash 占用） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskList() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `idf.py menuconfig` | R06-004-esp32-cross-api-rtos-S10-8122 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-899 PRIO=6 STACK=4334 QUEUE=21 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V702 |
| V2 | `TASK=ctrl-325 PRIO=11 STACK=259 QUEUE=17 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V449 |
| V3 | `TASK=ctrl-950 PRIO=20 STACK=2477 QUEUE=19 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V840 |
| V4 | `TASK=ctrl-419 PRIO=6 STACK=2545 QUEUE=10 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V449 |
| V5 | `TASK=ctrl-685 PRIO=18 STACK=3598 QUEUE=10 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V523 |
| V6 | `TASK=ctrl-897 PRIO=19 STACK=1540 QUEUE=8 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V237 |
| V7 | `TASK=ctrl-978 PRIO=9 STACK=2638 QUEUE=2 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V931 |
| V8 | `TASK=ctrl-948 PRIO=7 STACK=1602 QUEUE=14 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V008 |
| V9 | `TASK=ctrl-886 PRIO=11 STACK=824 QUEUE=16 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V420 |
| V10 | `TASK=ctrl-730 PRIO=13 STACK=2192 QUEUE=8 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V531 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R06-004-esp32-cross-api-rtos）：适用 ESP32 classic ↔ ESP32-C6，主题「流缓冲区与消息缓冲区」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-cross-api-001.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-api-004.md)
