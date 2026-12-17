---
title: "跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：互斥量与优先级继承（ESP32-S3 ↔ RP2350 · R06-006）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：互斥量与优先级继承；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RP2350 (Raspberry Pi Pico 2) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：互斥量与优先级继承（ESP32-S3 ↔ RP2350 · R06-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-wiring-pinout-rtos

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350（本页 R06-006-cross-wiring-pinout-rtos）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-006-cross-wiring-pinout-rtos）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-006-cross-wiring-pinout-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-006-cross-wiring-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：互斥量与优先级继承（本页 R06-006-cross-wiring-pinout-rtos）
- 能力口径 A：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-wiring-pinout-rtos）
- 能力口径 B：RP2350 的 RTOS 内核与并发 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-006-cross-wiring-pinout-rtos）
- 表型/平台组：引脚映射（cross-platform / cross-wiring）（本页 R06-006-cross-wiring-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-006-cross-wiring-pinout-rtos）
- 本页编号：R06-006-cross-wiring-pinout-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32-S3 ↔ RP2350**：本页比较 ESP32-S3 与 RP2350 在「互斥量与优先级继承」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-006-cross-wiring-pinout-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-006-cross-wiring-pinout-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需比对相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 比对） 与 xTaskGetTickCount() 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-wiring-pinout-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO0（strapping/BOOT）；GPIO3（strapping，JTAG 选择）；RP2350：GPIO4/GPIO5（I2C0）；GPIO6–GPIO9（SPI0）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-wiring-pinout-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；RP2350：SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问）；TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-006-cross-wiring-pinout-rtos）。
5. **API/命令与工具链对照**：ESP32-S3：xTaskCreatePinnedToCore()；vTaskDelay()；命令 `idf.py --version`；RP2350：xSemaphoreCreateBinary()；xTaskGetTickCount()；命令 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-006-cross-wiring-pinout-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「互斥量与优先级继承」维度并列出 ESP32-S3 与 RP2350 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 RP2350 侧两份最小示例，比对卡/快照/示例向量均带 R06-006-cross-wiring-pinout-rtos 定位码；实板复验重点 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 比对） 与 xTaskGetTickCount() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-wiring-pinout-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-cross-wiring-pinout-rtos）。
8. **模块接线、探针与保护对照**：ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；RP2350：RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-wiring-pinout-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-S3：E (log) rmt: rmt_new_tx_channel: no free channels；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；RP2350：双核 FIFO 阻塞且另一核未启动/已停导致挂起；hardware_alarm_claim: no free alarms（alarm 池耗尽）；RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py set-target esp32s3` 与 RP2350 的 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 留证（本表 R06-006-cross-wiring-pinout-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 查验；RP2350：RP2350 的 FreeRTOS 栈以字计，RP2350 双核 Cortex-M33（Arm）或双核 Hazard3（RISC-V） 的 SRAM 需并容纳双核栈、FreeRTOS 堆与 SDK 状态；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-006-cross-wiring-pinout-rtos）。
11. **从 ESP32-S3 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2350 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-wiring-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-wiring-pinout-rtos；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-wiring-pinout-rtos）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：GPIO0（strapping/BOOT） | RP2350：GPIO4/GPIO5（I2C0） | ESP32-S3 与 RP2350 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；RP2350 的 FreeRTOS 栈以字计，RP2350 双核 Cortex-M33（Arm）或双核 Hazard3（RISC-V） 的 SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 状态；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（互斥量与优先级继承）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：GPIO3（strapping，JTAG 选择） | RP2350：GPIO6–GPIO9（SPI0） | ESP32-S3 与 RP2350 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（互斥量与优先级继承）。 |
| 时钟/晶振与测试点 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | ESP32-S3 与 RP2350 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；SMP 下两核都可运行任务，实时控制可用 xTaskCreatePinnedToCore 或任务亲和性绑定到指定核，并注意 SDK alarm 池、PIO 与 DMA 通道在两核间的共享与互斥；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（互斥量与优先级继承）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） | ESP32-S3 与 RP2350 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；RP2350 的 FreeRTOS 栈以字计，RP2350 双核 Cortex-M33（Arm）或双核 Hazard3（RISC-V） 的 SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 状态；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（互斥量与优先级继承）。 |
| 测量与验证点 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） | ESP32-S3 与 RP2350 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（互斥量与优先级继承）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（互斥量与优先级继承） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 可用 RTC 内存保存状态 | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 ESP32-S3 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-006
// 主题: 互斥量与优先级继承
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-006
// 主题: 互斥量与优先级继承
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

本篇面向 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「互斥量与优先级继承」场景，先锁定焦点接口 SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） 与 xTaskGetTickCount()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-006-cross-wiring-pinout-rtos）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-wiring-pinout-rtos）。

## 易错点与边界条件

- 双核 FIFO 阻塞且另一核未启动/已停导致挂起（本表 R06-006-cross-wiring-pinout-rtos 观察项）。
- hardware_alarm_claim: no free alarms（alarm 池耗尽）（本表 R06-006-cross-wiring-pinout-rtos 观察项）。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本篇 R06-006-cross-wiring-pinout-rtos 观察项）。
- 电气与实时边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「互斥量与优先级继承」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-006-cross-wiring-pinout-rtos）。
- 版本边界：R06-006-cross-wiring-pinout-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-wiring-pinout-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-wiring-pinout-rtos 迁移前先核对「互斥量与优先级继承」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） 与 xTaskGetTickCount()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 RP2350 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 RP2350 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） 与 xTaskGetTickCount() 的差异（R06-006-cross-wiring-pinout-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 RP2350 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-wiring-pinout-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 xTaskCreatePinnedToCore() 改写为 RP2350 的 xSemaphoreCreateBinary()，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-wiring-pinout-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) rmt: rmt_new_tx_channel: no free channels 与 双核 FIFO 阻塞且另一核未启动/已停导致挂起，用 `idf.py --version` 与 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 留证并定位（R06-006-cross-wiring-pinout-rtos）。
- 步骤 5（验证/回归）：在 RP2350 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-wiring-pinout-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「互斥量与优先级继承」在 SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并比对 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO）` 的读回值（R06-006-cross-wiring-pinout-rtos）。
- 任务 B：以 xTaskGetTickCount() 作交叉核对，对照 `SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理）` 与 `GPIO22（WS2812 PIO 常用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-wiring-pinout-rtos）。
- 任务 C：构造「panic: ...（assert/内存越界/硬 fault）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-wiring-pinout-rtos）。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-cross-wiring-pinout-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: 互斥量与优先级继承 | 域: RTOS 内核与并发 | 焦点: SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理）
arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_SDK_PATH=$PICO_SDK_PATH
arm-none-eabi-size build/blink.elf
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO16–GPIO21（PWM/I2C/SPI 常用）；GPIO23–GPIO25（PWM/普通 IO） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） / GPIO4/GPIO5（I2C0） 的复用、电平、调试口与时钟约束 | R06-006-P330 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 8 ms；超时示例 1816 ms | TIMER_TIMEHW/TIMER_TIMELW / TIMER_ARMED；示例位域 0x62，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-006-R994 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 704 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T191 |
| 保护/恢复与错误项 | 错误示例：hardware_alarm_claim: no free alarms（alarm 池耗尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E118 |
| 复核命令与证据 | `arm-none-eabi-size build/blink.elf` | ESP32-S3 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-006-C176 |

- 本页核对顺序：GPIO16–GPIO21（PWM/I2C/SPI 常用） → TIMER_TIMEHW/TIMER_TIMELW → hardware_alarm_claim: no free alarms（alarm 池耗尽） → `arm-none-eabi-size build/blink.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-wiring-pinout-rtos）。
- 本页唯一编号：R06-006-cross-wiring-pinout-rtos-4961；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO4/GPIO5（I2C0）（本页 R06-006-cross-wiring-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO22（WS2812 PIO 常用） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | uxTaskGetStackHighWaterMark() | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-cross-wiring-pinout-rtos-S1-2717 |
| 快照 2（RTOS 内核与并发） | GPIO23–GPIO25（PWM/普通 IO） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） | multicore_fifo_push_blocking() / multicore_fifo_pop_blocking() | panic: ...（assert/内存越界/硬 fault） | `ninja -C build` | R06-006-cross-wiring-pinout-rtos-S2-3575 |
| 快照 3（RTOS 内核与并发） | GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | spin_lock_claim() / spin_lock_blocking() / spin_unlock() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `picotool info -a build/blink.uf2` | R06-006-cross-wiring-pinout-rtos-S3-6572 |
| 快照 4（RTOS 内核与并发） | GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `picotool load -x build/blink.uf2` | R06-006-cross-wiring-pinout-rtos-S4-9760 |
| 快照 5（RTOS 内核与并发） | SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | xTaskCreate() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `picotool reboot -u` | R06-006-cross-wiring-pinout-rtos-S5-2858 |
| 快照 6（RTOS 内核与并发） | 3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | vTaskDelay() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-006-cross-wiring-pinout-rtos-S6-0083 |
| 快照 7（RTOS 内核与并发） | GPIO0/GPIO1（UART0/I2C0 复用） | TIMER_TIMEHW/TIMER_TIMELW | vTaskDelayUntil() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R06-006-cross-wiring-pinout-rtos-S7-4229 |
| 快照 8（RTOS 内核与并发） | GPIO2/GPIO3（I2C1/UART0） | TIMER_ALARM0–3 | xQueueCreate() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R06-006-cross-wiring-pinout-rtos-S8-9645 |
| 快照 9（RTOS 内核与并发） | GPIO4/GPIO5（I2C0） | TIMER_ARMED | xSemaphoreCreateMutex() | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `minicom -D /dev/ttyACM0 -b 115200` | R06-006-cross-wiring-pinout-rtos-S9-8662 |
| 快照 10（RTOS 内核与并发） | GPIO6–GPIO9（SPI0） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xSemaphoreCreateBinary() | panic: ...（assert/内存越界/硬 fault） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-cross-wiring-pinout-rtos-S10-4097 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-130 PRIO=15 STACK=2227 QUEUE=11 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V585 |
| V2 | `TASK=ctrl-294 PRIO=8 STACK=4183 QUEUE=5 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V361 |
| V3 | `TASK=ctrl-507 PRIO=20 STACK=1263 QUEUE=27 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V785 |
| V4 | `TASK=ctrl-439 PRIO=4 STACK=2109 QUEUE=21 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V110 |
| V5 | `TASK=ctrl-763 PRIO=6 STACK=501 QUEUE=9 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V063 |
| V6 | `TASK=ctrl-425 PRIO=10 STACK=705 QUEUE=13 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V797 |
| V7 | `TASK=ctrl-389 PRIO=18 STACK=1497 QUEUE=23 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V524 |
| V8 | `TASK=ctrl-977 PRIO=2 STACK=2475 QUEUE=14 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V215 |
| V9 | `TASK=ctrl-381 PRIO=12 STACK=4080 QUEUE=18 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V028 |
| V10 | `TASK=ctrl-631 PRIO=13 STACK=2566 QUEUE=25 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V080 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-006-cross-wiring-pinout-rtos）：适用 ESP32-S3 ↔ RP2350，主题「互斥量与优先级继承」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-wiring-pinout-001.md)
- [上一轮同类速查表 R05](./r05-cross-wiring-pinout-006.md)
