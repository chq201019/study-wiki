---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：静态创建任务与内存预算（ESP32-S3 ↔ RP2040 · R06-006）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：静态创建任务与内存预算；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：静态创建任务与内存预算（ESP32-S3 ↔ RP2040 · R06-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-peripheral-pinout-rtos

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040（本页 R06-006-cross-peripheral-pinout-rtos）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-006-cross-peripheral-pinout-rtos）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-006-cross-peripheral-pinout-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-006-cross-peripheral-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：静态创建任务与内存预算（本页 R06-006-cross-peripheral-pinout-rtos）
- 能力口径 A：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-peripheral-pinout-rtos）
- 能力口径 B：RP2040 的 RTOS 内核与并发 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-006-cross-peripheral-pinout-rtos）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）（本页 R06-006-cross-peripheral-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-006-cross-peripheral-pinout-rtos）
- 本页编号：R06-006-cross-peripheral-pinout-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ RP2040**：本页比较 ESP32-S3 与 RP2040 在「静态创建任务与内存预算」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-peripheral-pinout-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-peripheral-pinout-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） 与 xTaskGetTickCount() 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-peripheral-pinout-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；GPIO0（strapping/BOOT）；RP2040：GPIO6–GPIO9（SPI0 常用）；GPIO10–GPIO13（SPI1）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-006-cross-peripheral-pinout-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；RP2040：TIMER_ARMED；FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-006-cross-peripheral-pinout-rtos）。
5. **API/命令与工具链对照**：ESP32-S3：xTaskGetCoreID() / xPortGetCoreID()；xTaskCreatePinnedToCore()；命令 `idf.py size-components`；RP2040：xTaskCreate()；vTaskDelay()；命令 `arm-none-eabi-size build/blink.elf`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-006-cross-peripheral-pinout-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「静态创建任务与内存预算」维度并且列出 ESP32-S3 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 RP2040 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-peripheral-pinout-rtos 定位码；量产签核前复核 TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） 与 xTaskGetTickCount() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-peripheral-pinout-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-006-cross-peripheral-pinout-rtos）。
8. **模块接线、探针与保护对照**：ESP32-S3：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；RP2040：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-peripheral-pinout-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-S3：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；RP2040：hardware_alarm_claim: no free alarms（alarm 池耗尽）；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `xtensa-esp-elf-gdb build/s3.elf` 与 RP2040 的 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证（本篇 R06-006-cross-peripheral-pinout-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 复核；RP2040：RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需并容纳双核栈、FreeRTOS 堆与 SDK 状态；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-006-cross-peripheral-pinout-rtos）。
11. **从 ESP32-S3 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-006-cross-peripheral-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-peripheral-pinout-rtos；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-peripheral-pinout-rtos）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | RP2040：GPIO6–GPIO9（SPI0 常用） | ESP32-S3 与 RP2040 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 状态；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（静态创建任务与内存预算）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：GPIO0（strapping/BOOT） | RP2040：GPIO10–GPIO13（SPI1） | ESP32-S3 与 RP2040 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（静态创建任务与内存预算）。 |
| 时钟/晶振与测试点 | ESP32-S3：GPIO3（strapping，JTAG 选择） | RP2040：GPIO14/GPIO15（UART1/I2C1） | ESP32-S3 与 RP2040 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；SMP 下两核都可运行任务，实时控制可用 xTaskCreatePinnedToCore 或任务亲和性绑定到指定核，并注意 SDK alarm 池、PIO 与 DMA 通道在两核间的共享与互斥；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（静态创建任务与内存预算）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | ESP32-S3 与 RP2040 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 状态；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（静态创建任务与内存预算）。 |
| 测量与验证点 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | RP2040：GPIO22（WS2812 常用 PIO0） | ESP32-S3 与 RP2040 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（静态创建任务与内存预算）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（静态创建任务与内存预算） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 可用 RTC 内存保存状态 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 ESP32-S3 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-006
// 主题: 静态创建任务与内存预算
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-006
// 主题: 静态创建任务与内存预算
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
#include "hardware/sync.h"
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
    int lock_num = spin_lock_claim_unused(true);
    spin_lock_t *lock = spin_lock_instance(lock_num);
    uint32_t save = spin_lock_blocking(lock);
    spin_unlock(lock, save);
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

联调 ESP32-S3 ↔ RP2040（ESP32-S3 ↔ RP2040）的「静态创建任务与内存预算」前，先读清 GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） 与 xTaskGetTickCount() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-006-cross-peripheral-pinout-rtos）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-peripheral-pinout-rtos）。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm 池耗尽）（本表 R06-006-cross-peripheral-pinout-rtos 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-006-cross-peripheral-pinout-rtos 观察项）。
- panic: ...（assert/内存越界）（本表 R06-006-cross-peripheral-pinout-rtos 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-006-cross-peripheral-pinout-rtos）。
- 版本边界：R06-006-cross-peripheral-pinout-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-peripheral-pinout-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-peripheral-pinout-rtos 迁移前先核对「静态创建任务与内存预算」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） 与 xTaskGetTickCount()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） 与 xTaskGetTickCount() 的差异（R06-006-cross-peripheral-pinout-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-peripheral-pinout-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 xTaskGetCoreID() / xPortGetCoreID() 改写为 RP2040 的 xTaskCreate()，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-peripheral-pinout-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 vApplicationStackOverflowHook（任务栈溢出钩子） 与 hardware_alarm_claim: no free alarms（alarm 池耗尽），用 `idf.py size-components` 与 `arm-none-eabi-size build/blink.elf` 留证并定位（R06-006-cross-peripheral-pinout-rtos）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-peripheral-pinout-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「静态创建任务与内存预算」在 GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） 上搭建最小测试，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并比对 `TIMER_TIMEHW/TIMER_TIMELW` 的读回值（R06-006-cross-peripheral-pinout-rtos）。
- 任务 B：以 xTaskGetTickCount() 作交叉查验，对照 `TIMER_ALARM0–3` 与 `GPIO23（PWM5B）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-peripheral-pinout-rtos）。
- 任务 C：构造「硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-peripheral-pinout-rtos）。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-cross-peripheral-pinout-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 静态创建任务与内存预算 | 域: RTOS 内核与并发 | 焦点: GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO22（WS2812 常用 PIO0）；GPIO24（PWM5A） | TIMER_ARMED / GPIO6–GPIO9（SPI0 常用） 的复用、电平、调试口与时钟约束 | R06-006-P183 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 14 ms；超时示例 231 ms | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） / TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3；示例位域 0x27，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-006-R452 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1880 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T804 |
| 保护/恢复与错误项 | 错误示例：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E487 |
| 复核命令与证据 | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | ESP32-S3 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-006-C737 |

- 本页核对顺序：GPIO22（WS2812 常用 PIO0） → SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） → hardware_alarm_claim: no free alarms（alarm_pool 用尽） → `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-peripheral-pinout-rtos）。
- 本页唯一编号：R06-006-cross-peripheral-pinout-rtos-6812；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO6–GPIO9（SPI0 常用）（本页 R06-006-cross-peripheral-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO23（PWM5B） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | vTaskDelayUntil() | panic: ...（assert/内存越界/硬 fault） | `minicom -D /dev/ttyACM0 -b 115200` | R06-006-cross-peripheral-pinout-rtos-S1-7203 |
| 快照 2（RTOS 内核与并发） | GPIO24（PWM5A） | TIMER_TIMEHW/TIMER_TIMELW | xQueueCreate() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `arm-none-eabi-size build/blink.elf` | R06-006-cross-peripheral-pinout-rtos-S2-9014 |
| 快照 3（RTOS 内核与并发） | GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） | TIMER_ALARM0–3 | xSemaphoreCreateMutex() | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-cross-peripheral-pinout-rtos-S3-5328 |
| 快照 4（RTOS 内核与并发） | SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | TIMER_ARMED | xSemaphoreCreateBinary() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `ninja -C build` | R06-006-cross-peripheral-pinout-rtos-S4-2491 |
| 快照 5（RTOS 内核与并发） | 3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xTaskGetTickCount() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-006-cross-peripheral-pinout-rtos-S5-9778 |
| 快照 6（RTOS 内核与并发） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） | uxTaskGetStackHighWaterMark() | panic: ...（assert/内存越界） | `picotool load -x build/blink.uf2` | R06-006-cross-peripheral-pinout-rtos-S6-5105 |
| 快照 7（RTOS 内核与并发） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | multicore_fifo_push_blocking() / multicore_fifo_pop_blocking() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `picotool reboot -u` | R06-006-cross-peripheral-pinout-rtos-S7-1242 |
| 快照 8（RTOS 内核与并发） | GPIO4/GPIO5（I2C0 SDA/SCL） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | spin_lock_claim() / spin_lock_blocking() / spin_unlock() | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-006-cross-peripheral-pinout-rtos-S8-0114 |
| 快照 9（RTOS 内核与并发） | GPIO6–GPIO9（SPI0 常用） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | panic: ...（assert/内存越界/硬 fault） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R06-006-cross-peripheral-pinout-rtos-S9-2244 |
| 快照 10（RTOS 内核与并发） | GPIO10–GPIO13（SPI1） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | xTaskCreate() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R06-006-cross-peripheral-pinout-rtos-S10-2339 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-558 PRIO=12 STACK=3939 QUEUE=14 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V330 |
| V2 | `TASK=ctrl-451 PRIO=20 STACK=4322 QUEUE=10 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V944 |
| V3 | `TASK=ctrl-659 PRIO=3 STACK=3372 QUEUE=10 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V985 |
| V4 | `TASK=ctrl-862 PRIO=9 STACK=2124 QUEUE=4 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V983 |
| V5 | `TASK=ctrl-948 PRIO=9 STACK=3340 QUEUE=30 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V549 |
| V6 | `TASK=ctrl-168 PRIO=13 STACK=3850 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V676 |
| V7 | `TASK=ctrl-792 PRIO=19 STACK=1007 QUEUE=12 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V240 |
| V8 | `TASK=ctrl-818 PRIO=16 STACK=2108 QUEUE=23 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V677 |
| V9 | `TASK=ctrl-475 PRIO=1 STACK=3819 QUEUE=19 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V304 |
| V10 | `TASK=ctrl-200 PRIO=12 STACK=925 QUEUE=18 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V875 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-006-cross-peripheral-pinout-rtos）：适用 ESP32-S3 ↔ RP2040，主题「静态创建任务与内存预算」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-peripheral-pinout-007.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-pinout-006.md)
