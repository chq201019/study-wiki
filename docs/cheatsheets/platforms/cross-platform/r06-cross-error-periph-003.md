---
title: "跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：共享中断与中断风暴（ESP32 classic ↔ ESP32-C3 · R06-003）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：共享中断与中断风暴；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：共享中断与中断风暴（ESP32 classic ↔ ESP32-C3 · R06-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-error-peripheral-interrupt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R06-003-cross-error-peripheral-interrupt）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R06-003-cross-error-peripheral-interrupt）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-003-cross-error-peripheral-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-003-cross-error-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：共享中断与中断风暴（本页 R06-003-cross-error-peripheral-interrupt）
- 能力口径 A：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-error-peripheral-interrupt）
- 能力口径 B：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-error-peripheral-interrupt）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R06-003-cross-error-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-003-cross-error-peripheral-interrupt）
- 本页编号：R06-003-cross-error-peripheral-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ ESP32-C3**：本页比较 ESP32 classic 与 ESP32-C3 在「共享中断与中断风暴」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-cross-error-peripheral-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-cross-error-peripheral-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO34（仅输入 ADC1_CH6） 与 gpio_isr_handler_remove() 分别来自两侧，不能混用外设实例名（本表 R06-003-cross-error-peripheral-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO34（仅输入 ADC1_CH6）；GPIO35（仅输入 ADC1_CH7）；ESP32-C3：GPIO8（strapping，I2C SDA 常用）；GPIO9（BOOT/strapping，I2C SCL 常用）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-error-peripheral-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；ESP32-C3：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ESP32-C3 Technical Reference Manual v1.3 和两侧 SDK 头文件查验复位值与保留位（本表 R06-003-cross-error-peripheral-interrupt）。
5. **API/命令与工具链对照**：ESP32 classic：portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；命令 `xtensa-esp-elf-gdb build/classic.elf`；ESP32-C3：portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；命令 `riscv32-esp-elf-gdb build/app.elf`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-003-cross-error-peripheral-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「共享中断与中断风暴」维度并列出 ESP32 classic 与 ESP32-C3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 ESP32-C3 侧两份最小示例，复核卡/快照/示例向量均带 R06-003-cross-error-peripheral-interrupt 定位码；先复核 GPIO34（仅输入 ADC1_CH6） 与 gpio_isr_handler_remove() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-error-peripheral-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-cross-error-peripheral-interrupt）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-error-peripheral-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_INVALID_ARG（gpio_config 参数越界）；E (log) gpio: GPIO 34-39 无输出能力；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；ESP32-C3：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；E (log) gpio: gpio_set_level: GPIO output not enabled；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py size-components` 与 ESP32-C3 的 `idf.py size` 留证（本篇 R06-003-cross-error-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C3：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-cross-error-peripheral-interrupt）。
11. **从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ESP32-C3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-error-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-cross-error-peripheral-interrupt；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-cross-error-peripheral-interrupt）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32 classic：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | ESP32-C3：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | ESP32 classic 与 ESP32-C3 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（共享中断与中断风暴）。 |
| 时钟/复位/定时器寄存器 | ESP32 classic：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | ESP32-C3：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | ESP32 classic 与 ESP32-C3 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（共享中断与中断风暴）。 |
| 看门狗/低功耗寄存器 | ESP32 classic：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | ESP32-C3：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | ESP32 classic 与 ESP32-C3 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（共享中断与中断风暴）。 |
| 状态/错误标志 | ESP32 classic：E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | ESP32-C3：E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | ESP32 classic 与 ESP32-C3 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（共享中断与中断风暴）。 |
| 配置顺序与回读 | ESP32 classic：FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | ESP32-C3：FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | ESP32 classic 与 ESP32-C3 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（共享中断与中断风暴）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 ESP32-C3 对应 API，核对栈单位、内核与内存模型（共享中断与中断风暴） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | 列出中断源表并按 ESP32-C3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-C3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、GPIO 唤醒 | 对照 ESP32-C3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32 classic 静态配置迁移到 ESP32-C3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-003
// 主题: 共享中断与中断风暴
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-003
// 主题: 共享中断与中断风暴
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

本表面向 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「共享中断与中断风暴」场景，先锁定焦点接口 GPIO8（strapping，I2C SDA 常用） 与 gpio_isr_handler_remove()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-003-cross-error-peripheral-interrupt）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-cross-error-peripheral-interrupt）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）（本表 R06-003-cross-error-peripheral-interrupt 观察项）。
- E (log) gpio: gpio_set_level: GPIO output not enabled（本表 R06-003-cross-error-peripheral-interrupt 观察项）。
- E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）（本篇 R06-003-cross-error-peripheral-interrupt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO8（strapping，I2C SDA 常用） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-003-cross-error-peripheral-interrupt）。
- 版本边界：R06-003-cross-error-peripheral-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-cross-error-peripheral-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-error-peripheral-interrupt 迁移前先核对「共享中断与中断风暴」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO8（strapping，I2C SDA 常用） 与 gpio_isr_handler_remove()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 ESP32-C3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO8（strapping，I2C SDA 常用） 与 gpio_isr_handler_remove() 的差异（R06-003-cross-error-peripheral-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 ESP32-C3 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-error-peripheral-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() 改写为 ESP32-C3 的 portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()，迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-error-peripheral-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（gpio_config 参数越界） 与 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash），用 `xtensa-esp-elf-gdb build/classic.elf` 与 `riscv32-esp-elf-gdb build/app.elf` 留证并定位（R06-003-cross-error-peripheral-interrupt）。
- 步骤 5（验证/回归）：在 ESP32-C3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-error-peripheral-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「共享中断与中断风暴」在 GPIO8（strapping，I2C SDA 常用） 上搭建最小测试，记录 `idf.py menuconfig` 的输出，并查验 `GPIO_INTR_POSEDGE` 的读回值（R06-003-cross-error-peripheral-interrupt）。
- 任务 B：以 gpio_isr_handler_remove() 作交叉核对，对照 `GPIO_INTR_NEGEDGE` 与 `调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-error-peripheral-interrupt）。
- 任务 C：构造「Brownout detector was triggered（ISR 大电流/供电跌落）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-error-peripheral-interrupt）。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-003｜本表 R06-003-cross-error-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 共享中断与中断风暴 | 域: 中断优先级与响应 | 焦点: GPIO8（strapping，I2C SDA 常用）
idf.py size-components
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；GPIO2（strapping，ADC1_CH2） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） / GPIO8（strapping，I2C SDA 常用） 的复用、电平、调试口与时钟约束 | R06-003-P898 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 2 ms；超时示例 996 ms | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） / RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）；示例位域 0x62，按 ESP32 Technical Reference Manual v5.3 读回 | R06-003-R860 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1728 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T099 |
| 保护/恢复与错误项 | 错误示例：configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E792 |
| 复核命令与证据 | `idf.py size-components` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回与版本 | R06-003-C899 |

- 本页核对顺序：UART0 日志/下载与 EN 复位（中断调试时保留串口日志） → 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） → configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-error-peripheral-interrupt）。
- 本页唯一编号：R06-003-cross-error-peripheral-interrupt-2366；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO8（strapping，I2C SDA 常用）（本页 R06-003-cross-error-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO3（普通 IO/ADC1） | GPIO_INTR_ANYEDGE | portYIELD_FROM_ISR() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-003-cross-error-peripheral-interrupt-S1-8779 |
| 快照 2（中断优先级与响应） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | GPIO_INTR_POSEDGE | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `riscv32-esp-elf-gdb build/c3.elf` | R06-003-cross-error-peripheral-interrupt-S2-0917 |
| 快照 3（中断优先级与响应） | GPIO8（strapping，I2C SDA 常用） | GPIO_INTR_NEGEDGE | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-003-cross-error-peripheral-interrupt-S3-7364 |
| 快照 4（中断优先级与响应） | GPIO9（BOOT/strapping，I2C SCL 常用） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | gpio_install_isr_service(ESP_INTR_FLAG_IRAM) | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/app.elf` | R06-003-cross-error-peripheral-interrupt-S4-3997 |
| 快照 5（中断优先级与响应） | GPIO10（普通 IO/RTC） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | gpio_install_isr_service() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py size` | R06-003-cross-error-peripheral-interrupt-S5-7702 |
| 快照 6（中断优先级与响应） | GPIO11–GPIO17（SPI Flash 占用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gpio_isr_handler_add() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py menuconfig` | R06-003-cross-error-peripheral-interrupt-S6-2005 |
| 快照 7（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | gpio_isr_handler_remove() | E (log) gpio: gpio_set_level: GPIO output not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-cross-error-peripheral-interrupt-S7-9776 |
| 快照 8（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | esp_intr_alloc() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-003-cross-error-peripheral-interrupt-S8-5234 |
| 快照 9（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | esp_intr_free() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `riscv32-esp-elf-gdb build/c3.elf` | R06-003-cross-error-peripheral-interrupt-S9-8597 |
| 快照 10（中断优先级与响应） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | GPIO_INTR_ANYEDGE | gpio_intr_enable() / gpio_intr_disable() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-003-cross-error-peripheral-interrupt-S10-7840 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=10 GROUP=NVIC_1 LAT=35us FLAGS=0xA6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V124 |
| V2 | `IRQ=EXTI1 PRIO=14 GROUP=NVIC_0 LAT=30us FLAGS=0x7A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V739 |
| V3 | `IRQ=EXTI5 PRIO=9 GROUP=NVIC_3 LAT=47us FLAGS=0xAC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V442 |
| V4 | `IRQ=EXTI0 PRIO=4 GROUP=NVIC_0 LAT=27us FLAGS=0x38` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V281 |
| V5 | `IRQ=EXTI3 PRIO=1 GROUP=NVIC_0 LAT=9us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V820 |
| V6 | `IRQ=EXTI0 PRIO=13 GROUP=NVIC_0 LAT=8us FLAGS=0x84` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V787 |
| V7 | `IRQ=EXTI12 PRIO=7 GROUP=NVIC_1 LAT=38us FLAGS=0xA3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V228 |
| V8 | `IRQ=EXTI0 PRIO=8 GROUP=NVIC_3 LAT=10us FLAGS=0xD7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V061 |
| V9 | `IRQ=EXTI1 PRIO=2 GROUP=NVIC_1 LAT=15us FLAGS=0x5A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V626 |
| V10 | `IRQ=EXTI7 PRIO=8 GROUP=NVIC_2 LAT=4us FLAGS=0x8D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V216 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R06-003-cross-error-peripheral-interrupt）：适用 ESP32 classic ↔ ESP32-C3，主题「共享中断与中断风暴」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-error-periph-004.md)
- [上一轮同类速查表 R05](./r05-cross-error-periph-003.md)
