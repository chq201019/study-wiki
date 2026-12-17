---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：中断嵌套与优先级屏蔽（ESP32-S2 ↔ ESP32-S3 · R06-003）"
description: "ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：中断嵌套与优先级屏蔽；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：中断嵌套与优先级屏蔽（ESP32-S2 ↔ ESP32-S3 · R06-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-cross-peripheral-interrupt

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3（本页 R06-003-esp32-cross-peripheral-interrupt）
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-003-esp32-cross-peripheral-interrupt）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-003-esp32-cross-peripheral-interrupt）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-003-esp32-cross-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断嵌套与优先级屏蔽（本页 R06-003-esp32-cross-peripheral-interrupt）
- 能力口径 A：ESP32-S2 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-cross-peripheral-interrupt）
- 能力口径 B：ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-cross-peripheral-interrupt）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）（本页 R06-003-esp32-cross-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-003-esp32-cross-peripheral-interrupt）
- 本页编号：R06-003-esp32-cross-peripheral-interrupt

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-S2 ↔ ESP32-S3**：本页比较 ESP32-S2 与 ESP32-S3 在「中断嵌套与优先级屏蔽」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-esp32-cross-peripheral-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-esp32-cross-peripheral-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO19/GPIO20（USB D-/D+） 与 gpio_install_isr_service() 分别来自两侧，不能混用外设实例名（本表 R06-003-esp32-cross-peripheral-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S2：GPIO43/44（UART0 TX/RX 或普通 IO）；GPIO45（strapping，VDD_SPI 电压选择）；ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO）；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-esp32-cross-peripheral-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S2：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；ESP32-S3：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S3 Technical Reference Manual v1.7 和两侧 SDK 头文件比对复位值与保留位（本表 R06-003-esp32-cross-peripheral-interrupt）。
5. **API/命令与工具链对照**：ESP32-S2：esp_intr_alloc()；esp_intr_free()；命令 `xtensa-esp-elf-gdb build/s2.elf`；ESP32-S3：esp_intr_alloc()；esp_intr_free()；命令 `xtensa-esp-elf-gdb build/s3.elf`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-esp32-cross-peripheral-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断嵌套与优先级屏蔽」维度并列出 ESP32-S2 与 ESP32-S3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S2 侧与 ESP32-S3 侧两份最小示例，比对卡/快照/示例向量均带 R06-003-esp32-cross-peripheral-interrupt 定位码；先比对 GPIO19/GPIO20（USB D-/D+） 与 gpio_install_isr_service() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-003-esp32-cross-peripheral-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 采用 ESP-IDF FreeRTOS …；ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；时钟树与定时源（时钟）：ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32-S2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-003-esp32-cross-peripheral-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-S2：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-esp32-cross-peripheral-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-S2：中断反复进入（未清 GPIO_STATUS 或外设中断标志）；Brownout detector was triggered（ISR 大电流/供电跌落）；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；ESP32-S3：中断反复进入（未清 GPIO_STATUS 或外设中断标志）；Brownout detector was triggered（ISR 大电流/供电跌落）；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S2 的 `idf.py size-components` 与 ESP32-S3 的 `idf.py size-components` 留证（本篇 R06-003-esp32-cross-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S2：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-S3：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-esp32-cross-peripheral-interrupt）。
11. **从 ESP32-S2 迁到 ESP32-S3 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-S3 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-esp32-cross-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-esp32-cross-peripheral-interrupt；ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-esp32-cross-peripheral-interrupt）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S2：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | ESP32-S3：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | ESP32-S2 与 ESP32-S3 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（中断嵌套与优先级屏蔽）。 |
| 时钟/复位/定时器寄存器 | ESP32-S2：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | ESP32-S3：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | ESP32-S2 与 ESP32-S3 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（中断嵌套与优先级屏蔽）。 |
| 看门狗/低功耗寄存器 | ESP32-S2：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | ESP32-S3：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | ESP32-S2 与 ESP32-S3 的差异：ESP32-S2 为 Xtensa LX7 单核，FreeRTOS 仅 CPU0 单核运行（CONFIG_FREERTOS_UNICORE=y），不存在双核绑核与核间调度；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（中断嵌套与优先级屏蔽）。 |
| 状态/错误标志 | ESP32-S2：E (log) gpio: GPIO 46 只能作为输入 | ESP32-S3：E (log) gpio: Output is not enabled | ESP32-S2 与 ESP32-S3 的差异：ESP32-S2 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（中断嵌套与优先级屏蔽）。 |
| 配置顺序与回读 | ESP32-S2：FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | ESP32-S3：FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | ESP32-S2 与 ESP32-S3 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（中断嵌套与优先级屏蔽）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S2 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S2：ESP-IDF FreeRTOS（单核）；架构/存储：Xtensa LX7 单核 240 MHz；320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | 把 ESP32-S2 的任务/队列/信号量/定时器调用改写为 ESP32-S3 对应 API，核对栈单位、内核与内存模型（中断嵌套与优先级屏蔽） |
| 中断优先级 | ESP32-S2：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + Xtensa LX7 中断分发 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | 列出中断源表并按 ESP32-S3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S2：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-S3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S2：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1/GPIO 唤醒 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒 | 对照 ESP32-S3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S2：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32-S2 静态配置迁移到 ESP32-S3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-003
// 主题: 中断嵌套与优先级屏蔽
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-003
// 主题: 中断嵌套与优先级屏蔽
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-S3 的「中断嵌套与优先级屏蔽」，先在实板或仿真中复验 GPIO45/GPIO46（strapping，供电/启动），再对照 gpio_install_isr_service() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-003-esp32-cross-peripheral-interrupt）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-esp32-cross-peripheral-interrupt）。

## 易错点与边界条件

- 中断反复进入（未清 GPIO_STATUS 或外设中断标志）（本篇 R06-003-esp32-cross-peripheral-interrupt 观察项）。
- Brownout detector was triggered（ISR 大电流/供电跌落）（本表 R06-003-esp32-cross-peripheral-interrupt 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）（本表 R06-003-esp32-cross-peripheral-interrupt 观察项）。
- 复现边界：R06-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-esp32-cross-peripheral-interrupt）。
- 版本边界：R06-003-esp32-cross-peripheral-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-esp32-cross-peripheral-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-esp32-cross-peripheral-interrupt 迁移前先核对「中断嵌套与优先级屏蔽」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO45/GPIO46（strapping，供电/启动） 与 gpio_install_isr_service()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S2 迁到 ESP32-S3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S2 与 ESP32-S3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO45/GPIO46（strapping，供电/启动） 与 gpio_install_isr_service() 的差异（R06-003-esp32-cross-peripheral-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S2 的时钟树、中断优先级与看门狗配置改写为 ESP32-S3 对应寄存器/接口，逐项回读并测节拍（R06-003-esp32-cross-peripheral-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S2 的 esp_intr_alloc() 改写为 ESP32-S3 的 esp_intr_alloc()，迁移任务/队列/信号量/定时器与配置宏（R06-003-esp32-cross-peripheral-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 中断反复进入（未清 GPIO_STATUS 或外设中断标志） 与 中断反复进入（未清 GPIO_STATUS 或外设中断标志），用 `xtensa-esp-elf-gdb build/s2.elf` 与 `xtensa-esp-elf-gdb build/s3.elf` 留证并定位（R06-003-esp32-cross-peripheral-interrupt）。
- 步骤 5（验证/回归）：在 ESP32-S3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-esp32-cross-peripheral-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「中断嵌套与优先级屏蔽」在 GPIO45/GPIO46（strapping，供电/启动） 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `GPIO_INTR_POSEDGE` 的读回值（R06-003-esp32-cross-peripheral-interrupt）。
- 任务 B：以 gpio_install_isr_service() 作交叉查验，对照 `GPIO_INTR_NEGEDGE` 与 `GPIO0（strapping/BOOT）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-cross-peripheral-interrupt）。
- 任务 C：构造「configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-cross-peripheral-interrupt）。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：中断优先级与响应（交叉五类）｜R06-003｜本表 R06-003-esp32-cross-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: 中断嵌套与优先级屏蔽 | 域: 中断优先级与响应 | 焦点: GPIO45/GPIO46（strapping，供电/启动）
idf.py build
xtensa-esp-elf-gdb build/s3.elf
idf.py size-components
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO3（strapping，JTAG 选择）；GPIO19/GPIO20（USB D-/D+） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） / GPIO1/GPIO2（ADC1/普通 IO） 的复用、电平、调试口与时钟约束 | R06-003-P016 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 1 ms；超时示例 1706 ms | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） / RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）；示例位域 0x11，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-003-R980 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2001 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T569 |
| 保护/恢复与错误项 | 错误示例：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E959 |
| 复核命令与证据 | `idf.py build` | ESP32-S2 ↔ ESP32-S3；保留日志/波形/寄存器读回与版本 | R06-003-C608 |

- 本页核对顺序：GPIO3（strapping，JTAG 选择） → 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） → E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-cross-peripheral-interrupt）。
- 本页唯一编号：R06-003-esp32-cross-peripheral-interrupt-3910；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO1/GPIO2（ADC1/普通 IO）（本页 R06-003-esp32-cross-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | GPIO_INTR_ANYEDGE | gpio_isr_handler_remove() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py menuconfig` | R06-003-esp32-cross-peripheral-interrupt-S1-3011 |
| 快照 2（中断优先级与响应） | GPIO33–GPIO37（Octal PSRAM 模组占用） | GPIO_INTR_POSEDGE | esp_intr_alloc() | E (log) gpio: Output is not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-cross-peripheral-interrupt-S2-3508 |
| 快照 3（中断优先级与响应） | GPIO1/GPIO2（ADC1/普通 IO） | GPIO_INTR_NEGEDGE | esp_intr_free() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-003-esp32-cross-peripheral-interrupt-S3-1911 |
| 快照 4（中断优先级与响应） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | gpio_intr_enable() / gpio_intr_disable() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `xtensa-esp-elf-gdb build/s3.elf` | R06-003-esp32-cross-peripheral-interrupt-S4-6030 |
| 快照 5（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | xQueueSendFromISR() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-003-esp32-cross-peripheral-interrupt-S5-2753 |
| 快照 6（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-003-esp32-cross-peripheral-interrupt-S6-7786 |
| 快照 7（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | portYIELD_FROM_ISR() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py flash` | R06-003-esp32-cross-peripheral-interrupt-S7-1016 |
| 快照 8（中断优先级与响应） | GPIO0（strapping/BOOT） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py menuconfig` | R06-003-esp32-cross-peripheral-interrupt-S8-0572 |
| 快照 9（中断优先级与响应） | GPIO3（strapping，JTAG 选择） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | E (log) gpio: Output is not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-cross-peripheral-interrupt-S9-7527 |
| 快照 10（中断优先级与响应） | GPIO45/GPIO46（strapping，供电/启动） | GPIO_INTR_ANYEDGE | gpio_install_isr_service(ESP_INTR_FLAG_IRAM) | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-003-esp32-cross-peripheral-interrupt-S10-9560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI3 PRIO=11 GROUP=NVIC_1 LAT=16us FLAGS=0xFE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V338 |
| V2 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_1 LAT=47us FLAGS=0x69` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V820 |
| V3 | `IRQ=EXTI9 PRIO=2 GROUP=NVIC_0 LAT=49us FLAGS=0x13` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V012 |
| V4 | `IRQ=EXTI5 PRIO=7 GROUP=NVIC_2 LAT=15us FLAGS=0x9E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V583 |
| V5 | `IRQ=EXTI0 PRIO=3 GROUP=NVIC_0 LAT=3us FLAGS=0x59` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V567 |
| V6 | `IRQ=EXTI6 PRIO=9 GROUP=NVIC_2 LAT=43us FLAGS=0x7F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V779 |
| V7 | `IRQ=EXTI12 PRIO=11 GROUP=NVIC_0 LAT=48us FLAGS=0x03` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V645 |
| V8 | `IRQ=EXTI14 PRIO=1 GROUP=NVIC_3 LAT=30us FLAGS=0x9A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V001 |
| V9 | `IRQ=EXTI12 PRIO=4 GROUP=NVIC_1 LAT=44us FLAGS=0x62` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V400 |
| V10 | `IRQ=EXTI7 PRIO=8 GROUP=NVIC_1 LAT=46us FLAGS=0xF8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V014 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R06-003-esp32-cross-peripheral-interrupt）：适用 ESP32-S2 ↔ ESP32-S3，主题「中断嵌套与优先级屏蔽」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-esp32-cross-periph-004.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-periph-003.md)
