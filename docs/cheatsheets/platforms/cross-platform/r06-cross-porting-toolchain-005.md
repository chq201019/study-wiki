---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：上下文切换时间测量（ESP32-C3 ↔ nRF5340 · R06-005）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：上下文切换时间测量；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF5340 (nRF5340-DK) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：上下文切换时间测量（ESP32-C3 ↔ nRF5340 · R06-005）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-porting-toolchain-scheduling

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页 R06-005-cross-porting-toolchain-scheduling）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-005-cross-porting-toolchain-scheduling）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-005-cross-porting-toolchain-scheduling）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-005-cross-porting-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：上下文切换时间测量（本页 R06-005-cross-porting-toolchain-scheduling）
- 能力口径 A：ESP32-C3 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-porting-toolchain-scheduling）
- 能力口径 B：nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-005-cross-porting-toolchain-scheduling）
- 表型/平台组：工具链命令（cross-platform / cross-porting）（本页 R06-005-cross-porting-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-005-cross-porting-toolchain-scheduling）
- 本页编号：R06-005-cross-porting-toolchain-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32-C3 ↔ nRF5340**：本页比较 ESP32-C3 与 nRF5340 在「上下文切换时间测量」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-005-cross-porting-toolchain-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-005-cross-porting-toolchain-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） 与 k_sleep() / k_msleep() / k_usleep() 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-porting-toolchain-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；nRF5340：SWD 调试（J-Link）；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-005-cross-porting-toolchain-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；nRF5340：POWER/CLOCK（System ON Idle/System OFF 与唤醒）；Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-005-cross-porting-toolchain-scheduling）。
5. **API/命令与工具链对照**：ESP32-C3：xPortGetCoreID()；esp_timer_get_time()；命令 `idf.py size-components`；nRF5340：k_work_submit()；k_sched_lock() / k_sched_unlock()；命令 `west flash --runner nrfjprog`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-porting-toolchain-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「上下文切换时间测量」维度并列出 ESP32-C3 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 nRF5340 侧两份最小示例，比对卡/快照/示例向量均带 R06-005-cross-porting-toolchain-scheduling 定位码；记录与复现时保留 UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） 与 k_sleep() / k_msleep() / k_usleep() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-porting-toolchain-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-005-cross-porting-toolchain-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；nRF5340：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-porting-toolchain-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-C3：单核任务优先级/时间片设置不当导致任务饥饿或周期抖动；栈水位不足导致打印/浮点/中断嵌套时栈溢出；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；nRF5340：低功耗节拍/Tickless 设置与定时唤醒未复验导致休眠过长或过短；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py --version` 与 nRF5340 的 `nrfjprog --ids` 留证（本表 R06-005-cross-porting-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；nRF5340：nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-cross-porting-toolchain-scheduling）。
11. **从 ESP32-C3 迁到 nRF5340 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-005-cross-porting-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-cross-porting-toolchain-scheduling；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-005-cross-porting-toolchain-scheduling）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py size-components | nRF5340：west flash --runner nrfjprog | ESP32-C3 与 nRF5340 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（上下文切换时间测量）。 |
| 目标配置/编译 | ESP32-C3：idf.py --version | nRF5340：nrfjprog --ids | ESP32-C3 与 nRF5340 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（上下文切换时间测量）。 |
| 烧录/固件下载 | ESP32-C3：idf.py set-target esp32c3 | nRF5340：nrfjprog --recover | ESP32-C3 与 nRF5340 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；nRF5340 需分别评估应用核与网络核负载；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（上下文切换时间测量）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py menuconfig | nRF5340：west --version | ESP32-C3 与 nRF5340 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（上下文切换时间测量）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py build | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | ESP32-C3 与 nRF5340 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（上下文切换时间测量）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（上下文切换时间测量） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；GPIOTE 通道有限（按实例） | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；C3 低功耗电流与 GPIO 保持配置需按 TRM 设置 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 ESP32-C3 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-005 · ESP32-C3 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 上下文切换时间测量 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-005 scheduling esp32-c3 done'
```

### nRF5340 侧片段

```bash
# R06-005 · nRF5340 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 上下文切换时间测量 | 适用: nRF5340-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
echo 'verify R06-005 scheduling nrf53 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「上下文切换时间测量」前，先读清 SWD 调试（J-Link） 与 k_sleep() / k_msleep() / k_usleep() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-005-cross-porting-toolchain-scheduling）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-cross-porting-toolchain-scheduling）。

## 易错点与边界条件

- 低功耗节拍/Tickless 设置与定时唤醒未复验导致休眠过长或过短（本篇 R06-005-cross-porting-toolchain-scheduling 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本篇 R06-005-cross-porting-toolchain-scheduling 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本篇 R06-005-cross-porting-toolchain-scheduling 观察项）。
- 复现边界：R06-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-005-cross-porting-toolchain-scheduling）。
- 版本边界：R06-005-cross-porting-toolchain-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-cross-porting-toolchain-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-porting-toolchain-scheduling 迁移前先核对「上下文切换时间测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SWD 调试（J-Link） 与 k_sleep() / k_msleep() / k_usleep()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SWD 调试（J-Link） 与 k_sleep() / k_msleep() / k_usleep() 的差异（R06-005-cross-porting-toolchain-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-porting-toolchain-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 xPortGetCoreID() 改写为 nRF5340 的 k_work_submit()，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-porting-toolchain-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 与 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短，用 `idf.py size-components` 与 `west flash --runner nrfjprog` 留证并定位（R06-005-cross-porting-toolchain-scheduling）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-porting-toolchain-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「上下文切换时间测量」在 SWD 调试（J-Link） 上搭建最小测试，记录 `west --version` 的输出，并查验 `CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）` 的读回值（R06-005-cross-porting-toolchain-scheduling）。
- 任务 B：以 k_sleep() / k_msleep() / k_usleep() 作交叉排查，对照 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 与 `P0.18（RESET 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-porting-toolchain-scheduling）。
- 任务 C：构造「k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-porting-toolchain-scheduling）。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：调度与实时性（交叉五类）｜R06-005｜本表 R06-005-cross-porting-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: 上下文切换时间测量 | 域: 调度与实时性 | 焦点: SWD 调试（J-Link）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；P0.09/P0.10（NFC 复用） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） / SWD 调试（J-Link） 的复用、电平、调试口与时钟约束 | R06-005-P713 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 4 ms；超时示例 2404 ms | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；示例位域 0x3F，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-005-R555 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1949 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T734 |
| 保护/恢复与错误项 | 错误示例：线程优先级设置非法触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E363 |
| 复核命令与证据 | `west --version` | ESP32-C3 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-005-C985 |

- 本页核对顺序：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） → Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES → 线程优先级设置非法触发断言 → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-porting-toolchain-scheduling）。
- 本页唯一编号：R06-005-cross-porting-toolchain-scheduling-7585；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD 调试（J-Link）（本页 R06-005-cross-porting-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_timer_start() / k_timer_status_sync() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west --version` | R06-005-cross-porting-toolchain-scheduling-S1-1701 |
| 快照 2（调度与实时性） | SWD 调试（J-Link） | TIMER/RTC 超时与 tick 源 | k_work_submit() | 协作线程忙等阻塞所有低优先级线程 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-005-cross-porting-toolchain-scheduling-S2-3073 |
| 快照 3（调度与实时性） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_sched_lock() / k_sched_unlock() | 线程优先级设置非法触发断言 | `west build -t menuconfig` | R06-005-cross-porting-toolchain-scheduling-S3-4507 |
| 快照 4（调度与实时性） | P0.04–P0.07（普通 IO/DK LED 按键） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 抢占线程栈不足导致内核栈检查失败 | `west flash --runner nrfjprog` | R06-005-cross-porting-toolchain-scheduling-S4-8679 |
| 快照 5（调度与实时性） | P0.09/P0.10（NFC 复用） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_sleep() / k_msleep() / k_usleep() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `nrfjprog --ids` | R06-005-cross-porting-toolchain-scheduling-S5-3612 |
| 快照 6（调度与实时性） | P0.11–P0.16（GPIOTE/普通 IO） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_priority_set() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `nrfjprog --recover` | R06-005-cross-porting-toolchain-scheduling-S6-9133 |
| 快照 7（调度与实时性） | P0.18（RESET 复用） | TIMER/RTC 超时与 tick 源 | k_thread_abort() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-005-cross-porting-toolchain-scheduling-S7-1541 |
| 快照 8（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_stack_space_get() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-005-cross-porting-toolchain-scheduling-S8-6404 |
| 快照 9（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_runtime_stats_get() | 协作线程忙等阻塞所有低优先级线程 | `west build -t menuconfig` | R06-005-cross-porting-toolchain-scheduling-S9-4538 |
| 快照 10（调度与实时性） | SWD 调试（J-Link） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_timer_start() / k_timer_status_sync() | 线程优先级设置非法触发断言 | `west flash --runner nrfjprog` | R06-005-cross-porting-toolchain-scheduling-S10-7229 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=11ms JITTER=156us LOAD=37% SWITCH=7us DL=0x05` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V799 |
| V2 | `PERIOD=6ms JITTER=193us LOAD=11% SWITCH=21us DL=0x3C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V568 |
| V3 | `PERIOD=43ms JITTER=67us LOAD=55% SWITCH=23us DL=0x6C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V883 |
| V4 | `PERIOD=17ms JITTER=151us LOAD=87% SWITCH=24us DL=0x96` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V947 |
| V5 | `PERIOD=1ms JITTER=13us LOAD=58% SWITCH=12us DL=0x8A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V432 |
| V6 | `PERIOD=13ms JITTER=94us LOAD=16% SWITCH=10us DL=0x36` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V243 |
| V7 | `PERIOD=44ms JITTER=12us LOAD=74% SWITCH=24us DL=0x14` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V817 |
| V8 | `PERIOD=12ms JITTER=140us LOAD=88% SWITCH=2us DL=0xF7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V905 |
| V9 | `PERIOD=40ms JITTER=24us LOAD=66% SWITCH=14us DL=0xD4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V122 |
| V10 | `PERIOD=24ms JITTER=132us LOAD=78% SWITCH=23us DL=0xBB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V890 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-005-cross-porting-toolchain-scheduling）：适用 ESP32-C3 ↔ nRF5340，主题「上下文切换时间测量」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-porting-toolchain-006.md)
- [上一轮同类速查表 R05](./r05-cross-porting-toolchain-005.md)
