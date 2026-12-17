---
title: "跨平台 API 对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：RTOS 中断安全 API 规则（ESP32-S3 ↔ nRF54L15 · R06-005）"
description: "ESP32-S3 ↔ nRF54L15 引脚映射速查表：RTOS 中断安全 API 规则；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF54L15 (nRF54L15 DK) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# 跨平台 API 对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：RTOS 中断安全 API 规则（ESP32-S3 ↔ nRF54L15 · R06-005）

> **适用型号/版本**：ESP32-S3 ↔ nRF54L15（代表：ESP32-S3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-api-pinout-rtos

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54L15（本页 R06-005-cross-api-pinout-rtos）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-005-cross-api-pinout-rtos）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-005-cross-api-pinout-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-005-cross-api-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 中断安全 API 规则（本页 R06-005-cross-api-pinout-rtos）
- 能力口径 A：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-api-pinout-rtos）
- 能力口径 B：nRF54L15 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-005-cross-api-pinout-rtos）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R06-005-cross-api-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-005-cross-api-pinout-rtos）
- 本页编号：R06-005-cross-api-pinout-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-S3 ↔ nRF54L15**：本页比较 ESP32-S3 与 nRF54L15 在「RTOS 中断安全 API 规则」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-005-cross-api-pinout-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-005-cross-api-pinout-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-api-pinout-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）；GPIO10–GPIO14（SPI2 常用）；nRF54L15：UARTE TX/RX 与 SAADC AIN（按 DK/封装）；SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-005-cross-api-pinout-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；nRF54L15：GRTC_MAIN 计数器/比较通道；GRTC_CC[n] 与中断；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件复核复位值与保留位（本表 R06-005-cross-api-pinout-rtos）。
5. **API/命令与工具链对照**：ESP32-S3：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；命令 `idf.py size-components`；nRF54L15：k_timer_start() / k_timer_status_sync()；k_work_submit()；命令 `west flash --runner nrfjprog`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-api-pinout-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「RTOS 中断安全 API 规则」维度并且列出 ESP32-S3 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 nRF54L15 侧两份最小示例，复核卡/快照/示例向量均带 R06-005-cross-api-pinout-rtos 定位码；评审与测试时重点看 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-api-pinout-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RR…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-005-cross-api-pinout-rtos）。
8. **模块接线、探针与保护对照**：ESP32-S3：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；nRF54L15：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-api-pinout-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-S3：configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；nRF54L15：采用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `xtensa-esp-elf-gdb build/s3.elf` 与 nRF54L15 的 `nrfjprog --ids` 留证（本篇 R06-005-cross-api-pinout-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 比对；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；nRF54L15：线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-cross-api-pinout-rtos）。
11. **从 ESP32-S3 迁到 nRF54L15 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-005-cross-api-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-cross-api-pinout-rtos；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，nRF54L15 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-005-cross-api-pinout-rtos）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | nRF54L15：UARTE TX/RX 与 SAADC AIN（按 DK/封装） | ESP32-S3 与 nRF54L15 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（RTOS 中断安全 API 规则）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | nRF54L15：SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | ESP32-S3 与 nRF54L15 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（RTOS 中断安全 API 规则）。 |
| 时钟/晶振与测试点 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | nRF54L15：VDD/VDDH 电源与 DEC 去耦 | ESP32-S3 与 nRF54L15 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（RTOS 中断安全 API 规则）。 |
| 供电/电平/去耦 | ESP32-S3：普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | nRF54L15：nRF54L15 DK 排针映射（查 DK 硬件指南） | ESP32-S3 与 nRF54L15 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（RTOS 中断安全 API 规则）。 |
| 测量与验证点 | ESP32-S3：UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | nRF54L15：SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | ESP32-S3 与 nRF54L15 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（RTOS 中断安全 API 规则）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（RTOS 中断安全 API 规则） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ULP-RISC-V 协处理器可在低功耗域运行 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54H20 多域独立电源管理（按型号 PS 的 power domains） | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 ESP32-S3 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-005
// 主题: RTOS 中断安全 API 规则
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-005
// 主题: RTOS 中断安全 API 规则
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }
        k_msleep(10);
    }
}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);
```

## 使用与核验建议

围绕 ESP32-S3 ↔ nRF54L15 的「RTOS 中断安全 API 规则」，先在实板或仿真中测试 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE，再对照 NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-005-cross-api-pinout-rtos）。 本页为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-api-pinout-rtos）。

## 易错点与边界条件

- 采用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常（本表 R06-005-cross-api-pinout-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-005-cross-api-pinout-rtos 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本表 R06-005-cross-api-pinout-rtos 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-005-cross-api-pinout-rtos）。
- 版本边界：R06-005-cross-api-pinout-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-api-pinout-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-api-pinout-rtos 迁移前先核对「RTOS 中断安全 API 规则」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 与 NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） 的差异（R06-005-cross-api-pinout-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-api-pinout-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 xTaskGetTickCount() 改写为 nRF54L15 的 k_timer_start() / k_timer_status_sync()，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-api-pinout-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） 与 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常，用 `idf.py size-components` 与 `west flash --runner nrfjprog` 留证并定位（R06-005-cross-api-pinout-rtos）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-api-pinout-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-S3 ↔ nRF54L15）：围绕「RTOS 中断安全 API 规则」在 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE 上搭建最小复验，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并查验 `POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）` 的读回值（R06-005-cross-api-pinout-rtos）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） 作交叉查验，对照 `GRTC_MAIN 计数器/比较通道` 与 `普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-api-pinout-rtos）。
- 任务 C：构造「devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-api-pinout-rtos）。
- 验收记录：型号 ESP32-S3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本篇 R06-005-cross-api-pinout-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-S3 ↔ nRF54L15 | ESP32-S3 ↔ nRF54L15
# 主题: RTOS 中断安全 API 规则 | 域: RTOS 内核与并发 | 焦点: Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE
nrfjprog --recover
nrfutil device list
west build -t run
west debug
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）；P0/P1/P2 端口（nRF54L15 按封装可用） | GRTC_MAIN 计数器/比较通道 / UARTE TX/RX 与 SAADC AIN（按 DK/封装） 的复用、电平、调试口与时钟约束 | R06-005-P680 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 10 ms；超时示例 2660 ms | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；示例位域 0x22，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-005-R311 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2347 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T959 |
| 保护/恢复与错误项 | 错误示例：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E063 |
| 复核命令与证据 | `west debug` | ESP32-S3 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-005-C425 |

- 本页核对顺序：普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） → GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） → 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） → `west debug`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-api-pinout-rtos）。
- 本页唯一编号：R06-005-cross-api-pinout-rtos-3278；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UARTE TX/RX 与 SAADC AIN（按 DK/封装）（本页 R06-005-cross-api-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0/P1/P2 端口（nRF54L15 按封装可用） | GRTC_CC[n] 与中断 | k_msgq_put() / k_msgq_get() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -t ram_report` | R06-005-cross-api-pinout-rtos-S1-7805 |
| 快照 2（RTOS 内核与并发） | GPIO 复位后默认输入高阻（按 PS） | TIMER_MODE | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west build -t rom_report` | R06-005-cross-api-pinout-rtos-S2-2871 |
| 快照 3（RTOS 内核与并发） | GPIOTE 输入/输出通道引脚 | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_work_submit() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west --version` | R06-005-cross-api-pinout-rtos-S3-2012 |
| 快照 4（RTOS 内核与并发） | GRTC 相关外部事件引脚（按 PS） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-005-cross-api-pinout-rtos-S4-8061 |
| 快照 5（RTOS 内核与并发） | TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_stack_space_get() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -t menuconfig` | R06-005-cross-api-pinout-rtos-S5-2885 |
| 快照 6（RTOS 内核与并发） | UARTE TX/RX 与 SAADC AIN（按 DK/封装） | GRTC 全局实时计数与 TIMER 比较通道 | irq_connect_static() / IRQ_CONNECT() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `west flash --runner nrfjprog` | R06-005-cross-api-pinout-rtos-S6-5417 |
| 快照 7（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --ids` | R06-005-cross-api-pinout-rtos-S7-3703 |
| 快照 8（RTOS 内核与并发） | VDD/VDDH 电源与 DEC 去耦 | GRTC_MAIN 计数器/比较通道 | ipc_service_open_instance() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `nrfjprog --recover` | R06-005-cross-api-pinout-rtos-S8-7213 |
| 快照 9（RTOS 内核与并发） | nRF54L15 DK 排针映射（查 DK 硬件指南） | GRTC_CC[n] 与中断 | k_thread_create() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `nrfutil device list` | R06-005-cross-api-pinout-rtos-S9-7519 |
| 快照 10（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER_MODE | K_THREAD_DEFINE() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t run` | R06-005-cross-api-pinout-rtos-S10-6574 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-916 PRIO=12 STACK=771 QUEUE=27 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V542 |
| V2 | `TASK=ctrl-451 PRIO=4 STACK=1333 QUEUE=4 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V778 |
| V3 | `TASK=ctrl-743 PRIO=6 STACK=2166 QUEUE=2 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V517 |
| V4 | `TASK=ctrl-545 PRIO=3 STACK=310 QUEUE=4 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V604 |
| V5 | `TASK=ctrl-462 PRIO=11 STACK=1224 QUEUE=23 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V556 |
| V6 | `TASK=ctrl-730 PRIO=13 STACK=1331 QUEUE=23 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V450 |
| V7 | `TASK=ctrl-492 PRIO=12 STACK=1127 QUEUE=8 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V009 |
| V8 | `TASK=ctrl-811 PRIO=12 STACK=1502 QUEUE=16 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V643 |
| V9 | `TASK=ctrl-571 PRIO=7 STACK=3774 QUEUE=24 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V436 |
| V10 | `TASK=ctrl-706 PRIO=15 STACK=1834 QUEUE=3 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V304 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-005-cross-api-pinout-rtos）：适用 ESP32-S3 ↔ nRF54L15，主题「RTOS 中断安全 API 规则」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-api-pinout-006.md)
- [上一轮同类速查表 R05](./r05-cross-api-pinout-005.md)
