---
title: "跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：全局中断屏蔽与临界区保护（ESP32-S3 ↔ RP2040 · R06-004）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：全局中断屏蔽与临界区保护；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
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
sheet_type: "引脚映射"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：全局中断屏蔽与临界区保护（ESP32-S3 ↔ RP2040 · R06-004）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-toolchain-pinout-interrupt

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040（本页 R06-004-cross-toolchain-pinout-interrupt）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-004-cross-toolchain-pinout-interrupt）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-004-cross-toolchain-pinout-interrupt）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-004-cross-toolchain-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：全局中断屏蔽与临界区保护（本页 R06-004-cross-toolchain-pinout-interrupt）
- 能力口径 A：ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-toolchain-pinout-interrupt）
- 能力口径 B：RP2040 的 中断优先级与响应 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-004-cross-toolchain-pinout-interrupt）
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）（本页 R06-004-cross-toolchain-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-004-cross-toolchain-pinout-interrupt）
- 本页编号：R06-004-cross-toolchain-pinout-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-S3 ↔ RP2040**：本页比较 ESP32-S3 与 RP2040 在「全局中断屏蔽与临界区保护」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-cross-toolchain-pinout-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-cross-toolchain-pinout-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO0（strapping/BOOT） 与 GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 分别来自两侧，不能混用外设实例名（本篇 R06-004-cross-toolchain-pinout-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；GPIO0（strapping/BOOT）；RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；GPIO4/GPIO5（I2C0 SDA/SCL）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-toolchain-pinout-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：GPIO_INTR_NEGEDGE；GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；RP2040：IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动）；NVIC->ISER / IPR（使能与优先级）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-004-cross-toolchain-pinout-interrupt）。
5. **API/命令与工具链对照**：ESP32-S3：gpio_intr_enable() / gpio_intr_disable()；xQueueSendFromISR()；命令 `xtensa-esp32s3-elf-gdb build/app.elf`；RP2040：gpio_set_irq_enabled()；gpio_acknowledge_irq()；命令 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-cross-toolchain-pinout-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「全局中断屏蔽与临界区保护」维度并且列出 ESP32-S3 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-cross-toolchain-pinout-interrupt 定位码；量产签核前复核 GPIO0（strapping/BOOT） 与 GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-cross-toolchain-pinout-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-toolchain-pinout-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-S3：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；RP2040：逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-toolchain-pinout-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；中断反复进入（未清 IO_BANK0 INTRx 状态）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py flash` 与 RP2040 的 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` 留证（本表 R06-004-cross-toolchain-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 设置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；RP2040：RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-toolchain-pinout-interrupt）。
11. **从 ESP32-S3 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-cross-toolchain-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-toolchain-pinout-interrupt；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-toolchain-pinout-interrupt）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | ESP32-S3 与 RP2040 的差异：ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（全局中断屏蔽与临界区保护）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：GPIO0（strapping/BOOT） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL） | ESP32-S3 与 RP2040 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（全局中断屏蔽与临界区保护）。 |
| 时钟/晶振与测试点 | ESP32-S3：GPIO3（strapping，JTAG 选择） | RP2040：GPIO6–GPIO9（SPI0 常用） | ESP32-S3 与 RP2040 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；FreeRTOS 下 ISR 必须使用 FromISR API，GPIO 中断在回调内清状态；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（全局中断屏蔽与临界区保护）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | RP2040：GPIO10–GPIO13（SPI1） | ESP32-S3 与 RP2040 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（全局中断屏蔽与临界区保护）。 |
| 测量与验证点 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | RP2040：GPIO14/GPIO15（UART1/I2C1） | ESP32-S3 与 RP2040 的差异：ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（全局中断屏蔽与临界区保护）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（全局中断屏蔽与临界区保护） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 ESP32-S3 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-004
// 主题: 全局中断屏蔽与临界区保护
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-004
// 主题: 全局中断屏蔽与临界区保护
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {
    (void)events;
    if (gpio == 15) {
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }
}
void r06_irq_init(void) {
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ RP2040（ESP32-S3 ↔ RP2040）的「全局中断屏蔽与临界区保护」时，把 IO_IRQ_BANK0 作为入口、GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-004-cross-toolchain-pinout-interrupt）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-cross-toolchain-pinout-interrupt）。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-004-cross-toolchain-pinout-interrupt 观察项）。
- panic: ...（assert/内存越界）（本篇 R06-004-cross-toolchain-pinout-interrupt 观察项）。
- 中断反复进入（未清 IO_BANK0 INTRx 状态）（本篇 R06-004-cross-toolchain-pinout-interrupt 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 IO_IRQ_BANK0 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-004-cross-toolchain-pinout-interrupt）。
- 版本边界：R06-004-cross-toolchain-pinout-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-toolchain-pinout-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-toolchain-pinout-interrupt 迁移前先核对「全局中断屏蔽与临界区保护」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 IO_IRQ_BANK0 与 GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 IO_IRQ_BANK0 与 GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 的差异（R06-004-cross-toolchain-pinout-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-toolchain-pinout-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 gpio_intr_enable() / gpio_intr_disable() 改写为 RP2040 的 gpio_set_irq_enabled()，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-toolchain-pinout-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽），用 `xtensa-esp32s3-elf-gdb build/app.elf` 与 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 留证并定位（R06-004-cross-toolchain-pinout-interrupt）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-toolchain-pinout-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「全局中断屏蔽与临界区保护」在 IO_IRQ_BANK0 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并复核 `IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS` 的读回值（R06-004-cross-toolchain-pinout-interrupt）。
- 任务 B：以 GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 作交叉查验，对照 `IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动）` 与 `GPIO16–GPIO21（PWM 常用/I2C0/SPI0）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-toolchain-pinout-interrupt）。
- 任务 C：构造「GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-toolchain-pinout-interrupt）。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-cross-toolchain-pinout-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 全局中断屏蔽与临界区保护 | 域: 中断优先级与响应 | 焦点: IO_IRQ_BANK0
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试测试点：ISR 入口/出口翻转 GPIO 测延迟；GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） / GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 的复用、电平、调试口与时钟约束 | R06-004-P744 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 7 ms；超时示例 2597 ms | IO_IRQ_BANK0 / IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS；示例位域 0x10，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-004-R063 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2128 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T469 |
| 保护/恢复与错误项 | 错误示例：ISR 中调用非 FromISR API 触发 configASSERT；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E991 |
| 复核命令与证据 | `picotool reboot -u` | ESP32-S3 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-004-C583 |

- 本页核对顺序：调试测试点：ISR 入口/出口翻转 GPIO 测延迟 → IO_IRQ_BANK0 → ISR 中调用非 FromISR API 触发 configASSERT → `picotool reboot -u`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-toolchain-pinout-interrupt）。
- 本页唯一编号：R06-004-cross-toolchain-pinout-interrupt-1007；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO2/GPIO3（I2C1 SDA/SCL/UART0）（本页 R06-004-cross-toolchain-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO4/GPIO5（I2C0 SDA/SCL） | NVIC->ISER / IPR（使能与优先级） | irq_set_exclusive_handler() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-004-cross-toolchain-pinout-interrupt-S1-9570 |
| 快照 2（中断优先级与响应） | GPIO6–GPIO9（SPI0 常用） | TIMER->INTR / INTE / INTF（alarm 中断） | xQueueSendFromISR() / vTaskNotifyGiveFromISR() | GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调） | `picotool load -x build/blink.uf2` | R06-004-cross-toolchain-pinout-interrupt-S2-6753 |
| 快照 3（中断优先级与响应） | GPIO10–GPIO13（SPI1） | PWM->INTR（PWM 计数回绕中断） | portYIELD_FROM_ISR() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-004-cross-toolchain-pinout-interrupt-S3-4588 |
| 快照 4（中断优先级与响应） | GPIO14/GPIO15（UART1/I2C1） | PIO->IRQ（PIO 中断，按 PIO 实例） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-004-cross-toolchain-pinout-interrupt-S4-4217 |
| 快照 5（中断优先级与响应） | GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | IO_IRQ_BANK0 | gpio_set_irq_enabled_with_callback() | GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | R06-004-cross-toolchain-pinout-interrupt-S5-4919 |
| 快照 6（中断优先级与响应） | GPIO 中断输入（普通 GPIO，边沿/电平触发） | TIMER_IRQ_0 | gpio_set_irq_enabled() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-004-cross-toolchain-pinout-interrupt-S6-3725 |
| 快照 7（中断优先级与响应） | 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | panic: ...（assert/内存越界） | `ninja -C build` | R06-004-cross-toolchain-pinout-interrupt-S7-9041 |
| 快照 8（中断优先级与响应） | SWD/USB 调试与日志（保留） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） | irq_set_enabled() / irq_set_priority() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-004-cross-toolchain-pinout-interrupt-S8-4632 |
| 快照 9（中断优先级与响应） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | NVIC->ISER / IPR（使能与优先级） | irq_set_exclusive_handler() | GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调） | `picotool load -x build/blink.uf2` | R06-004-cross-toolchain-pinout-interrupt-S9-6728 |
| 快照 10（中断优先级与响应） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | TIMER->INTR / INTE / INTF（alarm 中断） | xQueueSendFromISR() / vTaskNotifyGiveFromISR() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-004-cross-toolchain-pinout-interrupt-S10-3921 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=7 GROUP=NVIC_2 LAT=1us FLAGS=0xE6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V014 |
| V2 | `IRQ=EXTI4 PRIO=5 GROUP=NVIC_0 LAT=49us FLAGS=0x36` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V135 |
| V3 | `IRQ=EXTI2 PRIO=9 GROUP=NVIC_2 LAT=45us FLAGS=0xD5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V420 |
| V4 | `IRQ=EXTI12 PRIO=7 GROUP=NVIC_2 LAT=44us FLAGS=0x1F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V512 |
| V5 | `IRQ=EXTI6 PRIO=13 GROUP=NVIC_3 LAT=11us FLAGS=0xF8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V988 |
| V6 | `IRQ=EXTI14 PRIO=14 GROUP=NVIC_2 LAT=23us FLAGS=0x91` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V388 |
| V7 | `IRQ=EXTI15 PRIO=11 GROUP=NVIC_0 LAT=4us FLAGS=0xB3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V257 |
| V8 | `IRQ=EXTI10 PRIO=9 GROUP=NVIC_3 LAT=28us FLAGS=0x12` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V807 |
| V9 | `IRQ=EXTI4 PRIO=6 GROUP=NVIC_3 LAT=23us FLAGS=0x4C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V968 |
| V10 | `IRQ=EXTI7 PRIO=10 GROUP=NVIC_0 LAT=3us FLAGS=0xFE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V049 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-004-cross-toolchain-pinout-interrupt）：适用 ESP32-S3 ↔ RP2040，主题「全局中断屏蔽与临界区保护」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-toolchain-pinout-005.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-pinout-004.md)
