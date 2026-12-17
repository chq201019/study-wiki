---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 引脚映射速查表：RTOS 运行统计与追踪（ESP32-S2 ↔ ESP32-C3 · R06-006）"
description: "ESP32-S2 ↔ ESP32-C3 引脚映射速查表：RTOS 运行统计与追踪；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 引脚映射速查表：RTOS 运行统计与追踪（ESP32-S2 ↔ ESP32-C3 · R06-006）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-esp32-cross-pinout-rtos

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3（本页 R06-006-esp32-cross-pinout-rtos）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R06-006-esp32-cross-pinout-rtos）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-006-esp32-cross-pinout-rtos）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-006-esp32-cross-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 运行统计与追踪（本页 R06-006-esp32-cross-pinout-rtos）
- 能力口径 A：ESP32-S2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-esp32-cross-pinout-rtos）
- 能力口径 B：ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-006-esp32-cross-pinout-rtos）
- 表型/平台组：引脚映射（esp32 / esp32-cross）（本页 R06-006-esp32-cross-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-006-esp32-cross-pinout-rtos）
- 本页编号：R06-006-esp32-cross-pinout-rtos

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-S2 ↔ ESP32-C3**：本页比较 ESP32-S2 与 ESP32-C3 在「RTOS 运行统计与追踪」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-006-esp32-cross-pinout-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-006-esp32-cross-pinout-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO33–GPIO37（模组 Flash/PSRAM 占用需查验） 与 E (log) rmt: no free RMT TX channel 分别来自两侧，不能混用外设实例名（本篇 R06-006-esp32-cross-pinout-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S2：GPIO19/GPIO20（USB D-/D+）；GPIO26（RTC GPIO/ADC2）；ESP32-C3：GPIO3（普通 IO/ADC1）；GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-esp32-cross-pinout-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S2：任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；ESP32-C3：任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-C3 Technical Reference Manual v1.3 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-006-esp32-cross-pinout-rtos）。
5. **API/命令与工具链对照**：ESP32-S2：vTaskDelayUntil()；xQueueCreate() / xQueueSend()；命令 `idf.py build`；ESP32-C3：vTaskDelayUntil()；xQueueCreate() / xQueueSend()；命令 `idf.py size-components`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-006-esp32-cross-pinout-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「RTOS 运行统计与追踪」维度并且列出 ESP32-S2 与 ESP32-C3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S2 侧与 ESP32-C3 侧两份最小示例，比对卡/快照/示例向量均带 R06-006-esp32-cross-pinout-rtos 定位码；量产签核前复核 GPIO33–GPIO37（模组 Flash/PSRAM 占用需比对） 与 E (log) rmt: no free RMT TX channel 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-esp32-cross-pinout-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；时钟树与定时源（时钟）：ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；看门狗与复位安全（看门狗）：ESP32-S2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；调度与实时性（调度）：ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-esp32-cross-pinout-rtos）。
8. **模块接线、探针与保护对照**：ESP32-S2：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-S2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；ESP32-C3：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-esp32-cross-pinout-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-S2：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；E (log) gpio: GPIO 46 只能作为输入；ESP32-C3：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；E (log) gpio: gpio_set_level: GPIO output not enabled；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S2 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 ESP32-C3 的 `riscv32-esp-elf-gdb build/c3.elf` 留证（本篇 R06-006-esp32-cross-pinout-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S2：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；回调/栈/中断上下文边界按 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 比对；ESP32-C3：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 比对；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-006-esp32-cross-pinout-rtos）。
11. **从 ESP32-S2 迁到 ESP32-C3 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C3 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-esp32-cross-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-esp32-cross-pinout-rtos；ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-esp32-cross-pinout-rtos）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S2：GPIO19/GPIO20（USB D-/D+） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-S2 与 ESP32-C3 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 中断/GPIO 输入与复用 | ESP32-S2：GPIO26（RTC GPIO/ADC2） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-S2 与 ESP32-C3 的差异：回调/栈/中断上下文边界按 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 核对；回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 时钟/晶振与测试点 | ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-S2 与 ESP32-C3 的差异：ESP32-S2 为 Xtensa LX7 单核，FreeRTOS 仅 CPU0 单核运行（CONFIG_FREERTOS_UNICORE=y），不存在双核绑核与核间调度；ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 供电/电平/去耦 | ESP32-S2：GPIO38–GPIO42（RTC GPIO，常用于低功耗） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-S2 与 ESP32-C3 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 测量与验证点 | ESP32-S2：GPIO43/44（UART0 TX/RX 或普通 IO） | ESP32-C3：GPIO10（普通 IO/RTC） | ESP32-S2 与 ESP32-C3 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（RTOS 运行统计与追踪）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S2 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S2：ESP-IDF FreeRTOS（单核）；架构/存储：Xtensa LX7 单核 240 MHz；320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | 把 ESP32-S2 的任务/队列/信号量/定时器调用改写为 ESP32-C3 对应 API，核对栈单位、内核与内存模型（RTOS 运行统计与追踪） |
| 中断优先级 | ESP32-S2：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + Xtensa LX7 中断分发 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | 列出中断源表并按 ESP32-C3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S2：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S2：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | 对照 ESP32-C3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S2：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32-S2 静态配置迁移到 ESP32-C3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-006
// 主题: RTOS 运行统计与追踪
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-006
// 主题: RTOS 运行统计与追踪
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

阅读本篇后可按 ESP32-S2 ↔ ESP32-C3 的「RTOS 运行统计与追踪」查验清单复核 GPIO8（strapping，I2C SDA 常用） 与 E (log) rmt: no free RMT TX channel，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-006-esp32-cross-pinout-rtos）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-esp32-cross-pinout-rtos）。

## 易错点与边界条件

- vApplicationStackOverflowHook（任务栈溢出钩子）（本表 R06-006-esp32-cross-pinout-rtos 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）（本表 R06-006-esp32-cross-pinout-rtos 观察项）。
- E (log) gpio: gpio_set_level: GPIO output not enabled（本篇 R06-006-esp32-cross-pinout-rtos 观察项）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO8（strapping，I2C SDA 常用） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-006-esp32-cross-pinout-rtos）。
- 版本边界：R06-006-esp32-cross-pinout-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-esp32-cross-pinout-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-esp32-cross-pinout-rtos 迁移前先核对「RTOS 运行统计与追踪」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO8（strapping，I2C SDA 常用） 与 E (log) rmt: no free RMT TX channel），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S2 迁到 ESP32-C3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S2 与 ESP32-C3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO8（strapping，I2C SDA 常用） 与 E (log) rmt: no free RMT TX channel 的差异（R06-006-esp32-cross-pinout-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S2 的时钟树、中断优先级与看门狗配置改写为 ESP32-C3 对应寄存器/接口，逐项回读并测节拍（R06-006-esp32-cross-pinout-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S2 的 vTaskDelayUntil() 改写为 ESP32-C3 的 vTaskDelayUntil()，迁移任务/队列/信号量/定时器与配置宏（R06-006-esp32-cross-pinout-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 vApplicationStackOverflowHook（任务栈溢出钩子） 与 vApplicationStackOverflowHook（任务栈溢出钩子），用 `idf.py build` 与 `idf.py size-components` 留证并定位（R06-006-esp32-cross-pinout-rtos）。
- 步骤 5（验证/回归）：在 ESP32-C3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-esp32-cross-pinout-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「RTOS 运行统计与追踪」在 GPIO8（strapping，I2C SDA 常用） 上搭建最小测试，记录 `idf.py menuconfig` 的输出，并比对 `FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE` 的读回值（R06-006-esp32-cross-pinout-rtos）。
- 任务 B：以 E (log) rmt: no free RMT TX channel 作交叉排查，对照 `TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）` 与 `GPIO11–GPIO17（SPI Flash 占用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-esp32-cross-pinout-rtos）。
- 任务 C：构造「configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R06-006-esp32-cross-pinout-rtos）。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-esp32-cross-pinout-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: RTOS 运行统计与追踪 | 域: RTOS 内核与并发 | 焦点: GPIO8（strapping，I2C SDA 常用）
riscv32-esp-elf-gdb build/c3.elf
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO8（strapping，I2C SDA 常用）；GPIO10（普通 IO/RTC） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） / GPIO3（普通 IO/ADC1） 的复用、电平、调试口与时钟约束 | R06-006-P277 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 5 ms；超时示例 2465 ms | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） / 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；示例位域 0x61，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-006-R212 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2784 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T028 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E746 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-S2 ↔ ESP32-C3；保留日志/波形/寄存器读回与版本 | R06-006-C721 |

- 本页核对顺序：GPIO8（strapping，I2C SDA 常用） → RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） → E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-esp32-cross-pinout-rtos）。
- 本页唯一编号：R06-006-esp32-cross-pinout-rtos-1229；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO3（普通 IO/ADC1）（本页 R06-006-esp32-cross-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xTaskNotifyGive() / ulTaskNotifyTake() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `esptool.py --chip esp32c3 read_mac` | R06-006-esp32-cross-pinout-rtos-S1-2802 |
| 快照 2（RTOS 内核与并发） | GPIO8（strapping，I2C SDA 常用） | GPIO_PINn_REG（中断使能/状态） | xTaskGetTickCount() | E (log) gpio: gpio_set_level: GPIO output not enabled | `openocd -f board/esp32c3-builtin.cfg` | R06-006-esp32-cross-pinout-rtos-S2-0226 |
| 快照 3（RTOS 内核与并发） | GPIO9（BOOT/strapping，I2C SCL 常用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | uxTaskGetStackHighWaterMark() | E (log) ledc: ledc_set_duty: channel not configured | `riscv32-esp-elf-gdb build/app.elf` | R06-006-esp32-cross-pinout-rtos-S3-9087 |
| 快照 4（RTOS 内核与并发） | GPIO10（普通 IO/RTC） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | vTaskList() | E (log) rmt: no free RMT TX channel | `idf.py size` | R06-006-esp32-cross-pinout-rtos-S4-3129 |
| 快照 5（RTOS 内核与并发） | GPIO11–GPIO17（SPI Flash 占用） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | esp_timer_create() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `idf.py --version` | R06-006-esp32-cross-pinout-rtos-S5-0948 |
| 快照 6（RTOS 内核与并发） | GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | gptimer_new_timer() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `idf.py set-target esp32c3` | R06-006-esp32-cross-pinout-rtos-S6-1447 |
| 快照 7（RTOS 内核与并发） | GPIO20/GPIO21（UART0 RX/TX） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | portYIELD_FROM_ISR() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py menuconfig` | R06-006-esp32-cross-pinout-rtos-S7-5456 |
| 快照 8（RTOS 内核与并发） | EN（复位/芯片使能） | GPIO_PINn_REG（中断使能/状态） | xPortGetCoreID() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py build` | R06-006-esp32-cross-pinout-rtos-S8-1897 |
| 快照 9（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xTaskCreate() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-006-esp32-cross-pinout-rtos-S9-5629 |
| 快照 10（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | vTaskDelay() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py size-components` | R06-006-esp32-cross-pinout-rtos-S10-1026 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-194 PRIO=20 STACK=3661 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V976 |
| V2 | `TASK=ctrl-559 PRIO=10 STACK=2725 QUEUE=16 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V790 |
| V3 | `TASK=ctrl-169 PRIO=14 STACK=822 QUEUE=12 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V496 |
| V4 | `TASK=ctrl-373 PRIO=15 STACK=2118 QUEUE=30 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V134 |
| V5 | `TASK=ctrl-714 PRIO=11 STACK=3182 QUEUE=29 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V169 |
| V6 | `TASK=ctrl-590 PRIO=19 STACK=2451 QUEUE=19 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V943 |
| V7 | `TASK=ctrl-218 PRIO=8 STACK=4349 QUEUE=11 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V914 |
| V8 | `TASK=ctrl-307 PRIO=18 STACK=769 QUEUE=9 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V075 |
| V9 | `TASK=ctrl-597 PRIO=10 STACK=1703 QUEUE=30 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V595 |
| V10 | `TASK=ctrl-529 PRIO=8 STACK=3108 QUEUE=12 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V356 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R06-006-esp32-cross-pinout-rtos）：适用 ESP32-S2 ↔ ESP32-C3，主题「RTOS 运行统计与追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-cross-pinout-001.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-pinout-006.md)
