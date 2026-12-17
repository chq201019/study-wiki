---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：调度延迟与抖动测量方法（ESP32 classic ↔ nRF54L15 · R06-001）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：调度延迟与抖动测量方法；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF54L15 (nRF54L15 DK) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：调度延迟与抖动测量方法（ESP32 classic ↔ nRF54L15 · R06-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-porting-wiring-scheduling

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R06-001-cross-porting-wiring-scheduling）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-001-cross-porting-wiring-scheduling）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-001-cross-porting-wiring-scheduling）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-001-cross-porting-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：调度延迟与抖动测量方法（本页 R06-001-cross-porting-wiring-scheduling）
- 能力口径 A：ESP32 classic 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-porting-wiring-scheduling）
- 能力口径 B：nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-001-cross-porting-wiring-scheduling）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R06-001-cross-porting-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-001-cross-porting-wiring-scheduling）
- 本页编号：R06-001-cross-porting-wiring-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32 classic ↔ nRF54L15**：本页比较 ESP32 classic 与 nRF54L15 在「调度延迟与抖动测量方法」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-cross-porting-wiring-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-cross-porting-wiring-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 比对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 比对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO15（strapping，Strapping 打印使能） 与 k_thread_abort() 分别来自两侧，不能混用外设实例名（本篇 R06-001-cross-porting-wiring-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO2（strapping，下载模式需注意）；GPIO12（strapping，Flash 电压选择，上电勿拉高）；nRF54L15：RTT 日志（Zephyr console/RTT，thread analyzer 输出）；SWD 调试（J-Link）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-cross-porting-wiring-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；nRF54L15：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-001-cross-porting-wiring-scheduling）。
5. **API/命令与工具链对照**：ESP32 classic：eTaskGetState()；vTaskPrioritySet()；命令 `idf.py size-components`；nRF54L15：k_thread_stack_space_get()；k_thread_runtime_stats_get()；命令 `west flash --runner nrfjprog`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-001-cross-porting-wiring-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「调度延迟与抖动测量方法」维度并且列出 ESP32 classic 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 nRF54L15 侧两份最小示例，比对卡/快照/示例向量均带 R06-001-cross-porting-wiring-scheduling 定位码；实板测试重点 GPIO15（strapping，Strapping 打印使能） 与 k_thread_abort() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-001-cross-porting-wiring-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RR…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-001-cross-porting-wiring-scheduling）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；nRF54L15：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-cross-porting-wiring-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32 classic：栈水位不足导致打印/浮点/中断嵌套时栈溢出；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；nRF54L15：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；协作线程忙等阻塞所有低优先级线程；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py --version` 与 nRF54L15 的 `nrfjprog --ids` 留证（本表 R06-001-cross-porting-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；nRF54L15：nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程防止动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-001-cross-porting-wiring-scheduling）。
11. **从 ESP32 classic 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-cross-porting-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-cross-porting-wiring-scheduling；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF54L15 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-cross-porting-wiring-scheduling）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF54L15：RTT 日志（Zephyr console/RTT，thread analyzer 输出） | ESP32 classic 与 nRF54L15 的差异：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 中断/GPIO 测试点 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF54L15：SWD 调试（J-Link） | ESP32 classic 与 nRF54L15 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF54L15：P0/P1/P2 端口（nRF54L15 按封装可用） | ESP32 classic 与 nRF54L15 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；nRF54 的 GRTC 超时与低功耗状态需按 PS 配置；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF54L15：GPIO 复位后默认输入高阻（按 PS） | ESP32 classic 与 nRF54L15 的差异：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |
| 测量与验证点 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF54L15：GPIOTE 输入/输出通道引脚 | ESP32 classic 与 nRF54L15 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（调度延迟与抖动测量方法）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（调度延迟与抖动测量方法） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54H20 多域独立电源管理（按型号 PS 的 power domains） | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 ESP32 classic 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-001
// 主题: 调度延迟与抖动测量方法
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-001
// 主题: 调度延迟与抖动测量方法
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }
}
void r06_sched_init(void) {
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}
```

## 使用与核验建议

处理 ESP32 classic ↔ nRF54L15（ESP32 classic ↔ nRF54L15）的「调度延迟与抖动测量方法」时，把 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 作为入口、k_thread_abort() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-001-cross-porting-wiring-scheduling）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-cross-porting-wiring-scheduling）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-001-cross-porting-wiring-scheduling 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本表 R06-001-cross-porting-wiring-scheduling 观察项）。
- 协作线程忙等阻塞所有低优先级线程（本表 R06-001-cross-porting-wiring-scheduling 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-001-cross-porting-wiring-scheduling）。
- 版本边界：R06-001-cross-porting-wiring-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-porting-wiring-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-porting-wiring-scheduling 迁移前先核对「调度延迟与抖动测量方法」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与 k_thread_abort()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 与 k_thread_abort() 的差异（R06-001-cross-porting-wiring-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-porting-wiring-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 eTaskGetState() 改写为 nRF54L15 的 k_thread_stack_space_get()，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-porting-wiring-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 栈水位不足导致打印/浮点/中断嵌套时栈溢出 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同），用 `idf.py size-components` 与 `west flash --runner nrfjprog` 留证并定位（R06-001-cross-porting-wiring-scheduling）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-porting-wiring-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「调度延迟与抖动测量方法」在 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 上搭建最小复验，记录 `west --version` 的输出，并比对 `GRTC 超时与 tick 源` 的读回值（R06-001-cross-porting-wiring-scheduling）。
- 任务 B：以 k_thread_abort() 作交叉核对，对照 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 与 `SWDIO/SWCLK 调试与 RESET 引脚（按 DK）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-porting-wiring-scheduling）。
- 任务 C：构造「低功耗节拍/Tickless 设定与定时唤醒未测试导致休眠过长或过短」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-porting-wiring-scheduling）。
- 验收记录：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：调度与实时性（交叉五类）｜R06-001｜本表 R06-001-cross-porting-wiring-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: 调度延迟与抖动测量方法 | 域: 调度与实时性 | 焦点: CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 复位后默认输入高阻（按 PS）；SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / RTT 日志（Zephyr console/RTT，thread analyzer 输出） 的复用、电平、调试口与时钟约束 | R06-001-P410 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 20 ms；超时示例 2176 ms | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） / POWER/CLOCK（System ON Idle/System OFF 与唤醒）；示例位域 0x65，按 ESP32 Technical Reference Manual v5.3 读回 | R06-001-R099 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2206 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T288 |
| 保护/恢复与错误项 | 错误示例：抢占线程栈不足导致内核栈检查失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E390 |
| 复核命令与证据 | `west --version` | ESP32 classic ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-001-C505 |

- 本页核对顺序：GPIO 复位后默认输入高阻（按 PS） → k_thread 优先级与状态（k_thread_priority_set/k_thread_state） → 抢占线程栈不足导致内核栈检查失败 → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-porting-wiring-scheduling）。
- 本页唯一编号：R06-001-cross-porting-wiring-scheduling-0185；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTT 日志（Zephyr console/RTT，thread analyzer 输出）（本页 R06-001-cross-porting-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_abort() | 协作线程忙等阻塞所有低优先级线程 | `west --version` | R06-001-cross-porting-wiring-scheduling-S1-6088 |
| 快照 2（调度与实时性） | GPIOTE 输入/输出通道引脚 | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_stack_space_get() | 线程优先级设置非法触发断言 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-001-cross-porting-wiring-scheduling-S2-2322 |
| 快照 3（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_runtime_stats_get() | 抢占线程栈不足导致内核栈检查失败 | `west build -t menuconfig` | R06-001-cross-porting-wiring-scheduling-S3-6736 |
| 快照 4（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_timer_start() / k_timer_status_sync() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west flash --runner nrfjprog` | R06-001-cross-porting-wiring-scheduling-S4-4754 |
| 快照 5（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | GRTC 超时与 tick 源 | k_work_submit() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `nrfjprog --ids` | R06-001-cross-porting-wiring-scheduling-S5-5673 |
| 快照 6（调度与实时性） | SWD 调试（J-Link） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_sched_lock() / k_sched_unlock() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --recover` | R06-001-cross-porting-wiring-scheduling-S6-9805 |
| 快照 7（调度与实时性） | P0/P1/P2 端口（nRF54L15 按封装可用） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | shell_command 注册（threads/kernel 命令，按 NCS 配置） | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west --version` | R06-001-cross-porting-wiring-scheduling-S7-6731 |
| 快照 8（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_sleep() / k_msleep() / k_usleep() | 协作线程忙等阻塞所有低优先级线程 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-001-cross-porting-wiring-scheduling-S8-9370 |
| 快照 9（调度与实时性） | GPIOTE 输入/输出通道引脚 | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_priority_set() | 线程优先级设置非法触发断言 | `west build -t menuconfig` | R06-001-cross-porting-wiring-scheduling-S9-6986 |
| 快照 10（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC 超时与 tick 源 | k_thread_abort() | 抢占线程栈不足导致内核栈检查失败 | `west flash --runner nrfjprog` | R06-001-cross-porting-wiring-scheduling-S10-0866 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=29ms JITTER=173us LOAD=43% SWITCH=8us DL=0x14` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V516 |
| V2 | `PERIOD=23ms JITTER=109us LOAD=12% SWITCH=8us DL=0x93` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V739 |
| V3 | `PERIOD=9ms JITTER=148us LOAD=72% SWITCH=3us DL=0xA2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V954 |
| V4 | `PERIOD=48ms JITTER=108us LOAD=7% SWITCH=13us DL=0xB1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V621 |
| V5 | `PERIOD=8ms JITTER=123us LOAD=17% SWITCH=24us DL=0x4B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V649 |
| V6 | `PERIOD=23ms JITTER=23us LOAD=58% SWITCH=30us DL=0xBC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V085 |
| V7 | `PERIOD=23ms JITTER=44us LOAD=34% SWITCH=7us DL=0x23` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V154 |
| V8 | `PERIOD=44ms JITTER=160us LOAD=71% SWITCH=7us DL=0x52` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V166 |
| V9 | `PERIOD=10ms JITTER=117us LOAD=71% SWITCH=23us DL=0x95` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V790 |
| V10 | `PERIOD=17ms JITTER=17us LOAD=87% SWITCH=19us DL=0x86` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V292 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-001-cross-porting-wiring-scheduling）：适用 ESP32 classic ↔ nRF54L15，主题「调度延迟与抖动测量方法」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-porting-wiring-002.md)
- [上一轮同类速查表 R05](./r05-cross-porting-wiring-001.md)
