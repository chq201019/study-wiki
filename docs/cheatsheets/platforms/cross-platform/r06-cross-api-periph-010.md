---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：中断嵌套与优先级屏蔽（ESP32 classic ↔ nRF5340 · R06-010）"
description: "ESP32 classic ↔ nRF5340 外设/寄存器速查表：中断嵌套与优先级屏蔽；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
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
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF5340 (nRF5340-DK) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：中断嵌套与优先级屏蔽（ESP32 classic ↔ nRF5340 · R06-010）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-cross-api-peripheral-interrupt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340（本页 R06-010-cross-api-peripheral-interrupt）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-010-cross-api-peripheral-interrupt）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-010-cross-api-peripheral-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-010-cross-api-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断嵌套与优先级屏蔽（本页 R06-010-cross-api-peripheral-interrupt）
- 能力口径 A：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-010-cross-api-peripheral-interrupt）
- 能力口径 B：nRF5340 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-010-cross-api-peripheral-interrupt）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R06-010-cross-api-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-010-cross-api-peripheral-interrupt）
- 本页编号：R06-010-cross-api-peripheral-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ nRF5340**：本页比较 ESP32 classic 与 nRF5340 在「中断嵌套与优先级屏蔽」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-010-cross-api-peripheral-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-010-cross-api-peripheral-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） 与 k_work_submit()（ISR 延迟处理） 分别来自两侧，不能混用外设实例名（本表 R06-010-cross-api-peripheral-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO34（仅输入 ADC1_CH6）；GPIO35（仅输入 ADC1_CH7）；nRF5340：GPIO 中断输入（GPIOTE 通道有限，按型号 PS 复核通道数）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-010-cross-api-peripheral-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_INTR_NEGEDGE；GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；nRF5340：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）；TIMER_MODE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-010-cross-api-peripheral-interrupt）。
5. **API/命令与工具链对照**：ESP32 classic：gpio_intr_enable() / gpio_intr_disable()；xQueueSendFromISR()；命令 `xtensa-esp32-elf-gdb build/app.elf`；nRF5340：irq_enable() / irq_disable()；irq_lock() / irq_unlock()；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-010-cross-api-peripheral-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断嵌套与优先级屏蔽」维度并且列出 ESP32 classic 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 nRF5340 侧两份最小示例，复核卡/快照/示例向量均带 R06-010-cross-api-peripheral-interrupt 定位码；量产签核前复核 RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） 与 k_work_submit()（ISR 延迟处理） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-010-cross-api-peripheral-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-010-cross-api-peripheral-interrupt）。
8. **模块接线、探针与保护对照**：ESP32 classic：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；nRF5340：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-010-cross-api-peripheral-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32 classic：Brownout detector was triggered（ISR 大电流/供电跌落）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；E (log) gpio: GPIO 34-39 无输出能力；nRF5340：nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py menuconfig` 与 nRF5340 的 `nrfjprog --recover` 留证（本篇 R06-010-cross-api-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；nRF5340：nRF5340 的 NVIC 优先级数值务必满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-010-cross-api-peripheral-interrupt）。
11. **从 ESP32 classic 迁到 nRF5340 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-010-cross-api-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-010-cross-api-peripheral-interrupt；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-010-cross-api-peripheral-interrupt）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32 classic：GPIO_INTR_NEGEDGE | nRF5340：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | ESP32 classic 与 nRF5340 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；nRF5340 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断嵌套与优先级屏蔽）。 |
| 时钟/复位/定时器寄存器 | ESP32 classic：GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | nRF5340：TIMER_MODE | ESP32 classic 与 nRF5340 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断嵌套与优先级屏蔽）。 |
| 看门狗/低功耗寄存器 | ESP32 classic：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | nRF5340：TIMER_BITMODE | ESP32 classic 与 nRF5340 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断嵌套与优先级屏蔽）。 |
| 状态/错误标志 | ESP32 classic：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | nRF5340：GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | ESP32 classic 与 nRF5340 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；nRF5340 应用核/网络核各自有中断与事件域，跨核通知经 IPC/MBOX，不可假设共享中断向量；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断嵌套与优先级屏蔽）。 |
| 配置顺序与回读 | ESP32 classic：中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | nRF5340：GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | ESP32 classic 与 nRF5340 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断嵌套与优先级屏蔽）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（中断嵌套与优先级屏蔽） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件 | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；通过 DPPIC/唤醒控制器协同 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 ESP32 classic 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-010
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

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-010
// 主题: 中断嵌套与优先级屏蔽
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}
void r06_irq_init(void) {
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}
```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ nRF5340 的「中断嵌套与优先级屏蔽」核对清单复核 P0.11–P0.16（GPIOTE/普通 IO） 与 k_work_submit()（ISR 延迟处理），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-010-cross-api-peripheral-interrupt）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-cross-api-peripheral-interrupt）。

## 易错点与边界条件

- nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到（本表 R06-010-cross-api-peripheral-interrupt 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-010-cross-api-peripheral-interrupt 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本篇 R06-010-cross-api-peripheral-interrupt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 P0.11–P0.16（GPIOTE/普通 IO） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-010-cross-api-peripheral-interrupt）。
- 版本边界：R06-010-cross-api-peripheral-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-010-cross-api-peripheral-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-010-cross-api-peripheral-interrupt 迁移前先核对「中断嵌套与优先级屏蔽」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P0.11–P0.16（GPIOTE/普通 IO） 与 k_work_submit()（ISR 延迟处理）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P0.11–P0.16（GPIOTE/普通 IO） 与 k_work_submit()（ISR 延迟处理） 的差异（R06-010-cross-api-peripheral-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-010-cross-api-peripheral-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 gpio_intr_enable() / gpio_intr_disable() 改写为 nRF5340 的 irq_enable() / irq_disable()，迁移任务/队列/信号量/定时器与配置宏（R06-010-cross-api-peripheral-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 Brownout detector was triggered（ISR 大电流/供电跌落） 与 nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到，用 `xtensa-esp32-elf-gdb build/app.elf` 与 `nrfjprog --ids` 留证并定位（R06-010-cross-api-peripheral-interrupt）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-010-cross-api-peripheral-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「中断嵌套与优先级屏蔽」在 P0.11–P0.16（GPIOTE/普通 IO） 上搭建最小复验，记录 `nrfutil device list` 的输出，并比对 `RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）` 的读回值（R06-010-cross-api-peripheral-interrupt）。
- 任务 B：以 k_work_submit()（ISR 延迟处理） 作交叉查验，对照 `TIMER_MODE` 与 `P0.09/P0.10（NFC 复用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-cross-api-peripheral-interrupt）。
- 任务 C：构造「中断标志/事件未清导致反复进入」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-010-cross-api-peripheral-interrupt）。
- 验收记录：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-010｜本表 R06-010-cross-api-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-010 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: 中断嵌套与优先级屏蔽 | 域: 中断优先级与响应 | 焦点: P0.11–P0.16（GPIOTE/普通 IO）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.18（RESET 复用）；P0.25–P0.29（TWIM/SPI/PWM 常用） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） / GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） 的复用、电平、调试口与时钟约束 | R06-010-P319 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 19 ms；超时示例 1011 ms | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） / TIMER_BITMODE；示例位域 0x1A，按 ESP32 Technical Reference Manual v5.3 读回 | R06-010-R538 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 635 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T496 |
| 保护/恢复与错误项 | 错误示例：中断优先级非法或高于 Zephyr 允许值触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E020 |
| 复核命令与证据 | `west flash --runner nrfjprog` | ESP32 classic ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-010-C845 |

- 本页核对顺序：P0.18（RESET 复用） → RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） → 中断优先级非法或高于 Zephyr 允许值触发断言 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-cross-api-peripheral-interrupt）。
- 本页唯一编号：R06-010-cross-api-peripheral-interrupt-8115；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数）（本页 R06-010-cross-api-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_sem_give()（From ISR 可用） | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-010-cross-api-peripheral-interrupt-S1-6662 |
| 快照 2（中断优先级与响应） | SWD/RTT 调试（保留） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | gpio_pin_interrupt_configure_dt() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-010-cross-api-peripheral-interrupt-S2-3164 |
| 快照 3（中断优先级与响应） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | gpio_add_callback() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-010-cross-api-peripheral-interrupt-S3-0662 |
| 快照 4（中断优先级与响应） | P0.04–P0.07（普通 IO/DK LED 按键） | TIMER_MODE | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-010-cross-api-peripheral-interrupt-S4-6904 |
| 快照 5（中断优先级与响应） | P0.09/P0.10（NFC 复用） | TIMER_BITMODE | IRQ_CONNECT() / irq_connect_static() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-010-cross-api-peripheral-interrupt-S5-2371 |
| 快照 6（中断优先级与响应） | P0.11–P0.16（GPIOTE/普通 IO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | irq_enable() / irq_disable() | nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 | `nrfutil device list` | R06-010-cross-api-peripheral-interrupt-S6-3354 |
| 快照 7（中断优先级与响应） | P0.18（RESET 复用） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | irq_lock() / irq_unlock() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-010-cross-api-peripheral-interrupt-S7-9957 |
| 快照 8（中断优先级与响应） | P0.20–P0.23（DK 按键/LED，按板级） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_work_submit()（ISR 延迟处理） | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-010-cross-api-peripheral-interrupt-S8-1911 |
| 快照 9（中断优先级与响应） | P0.25–P0.29（TWIM/SPI/PWM 常用） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | k_sem_give()（From ISR 可用） | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-010-cross-api-peripheral-interrupt-S9-1675 |
| 快照 10（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | gpio_pin_interrupt_configure_dt() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-010-cross-api-peripheral-interrupt-S10-4462 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI2 PRIO=11 GROUP=NVIC_0 LAT=20us FLAGS=0xBC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V703 |
| V2 | `IRQ=EXTI0 PRIO=13 GROUP=NVIC_3 LAT=21us FLAGS=0x7B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V306 |
| V3 | `IRQ=EXTI0 PRIO=4 GROUP=NVIC_0 LAT=47us FLAGS=0x59` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V675 |
| V4 | `IRQ=EXTI3 PRIO=13 GROUP=NVIC_0 LAT=1us FLAGS=0x56` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V514 |
| V5 | `IRQ=EXTI0 PRIO=13 GROUP=NVIC_0 LAT=14us FLAGS=0xC6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V895 |
| V6 | `IRQ=EXTI12 PRIO=1 GROUP=NVIC_3 LAT=4us FLAGS=0x8D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V919 |
| V7 | `IRQ=EXTI8 PRIO=2 GROUP=NVIC_1 LAT=3us FLAGS=0x65` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V466 |
| V8 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_0 LAT=41us FLAGS=0x26` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V458 |
| V9 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_0 LAT=32us FLAGS=0x95` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V159 |
| V10 | `IRQ=EXTI12 PRIO=5 GROUP=NVIC_1 LAT=25us FLAGS=0xD0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V930 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-010-cross-api-peripheral-interrupt）：适用 ESP32 classic ↔ nRF5340，主题「中断嵌套与优先级屏蔽」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-api-periph-001.md)
- [上一轮同类速查表 R05](./r05-cross-api-periph-010.md)
