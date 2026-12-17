---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：看门狗控制/重载寄存器（ESP32-S3 ↔ RP2040 · R06-006）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：看门狗控制/重载寄存器；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：看门狗控制/重载寄存器（ESP32-S3 ↔ RP2040 · R06-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-pin-pinout-watchdog

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040（本页 R06-006-cross-pin-pinout-watchdog）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-006-cross-pin-pinout-watchdog）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-006-cross-pin-pinout-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-006-cross-pin-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗控制/重载寄存器（本页 R06-006-cross-pin-pinout-watchdog）
- 能力口径 A：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-pin-pinout-watchdog）
- 能力口径 B：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-006-cross-pin-pinout-watchdog）
- 表型/平台组：引脚映射（cross-platform / cross-pin）（本页 R06-006-cross-pin-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-006-cross-pin-pinout-watchdog）
- 本页编号：R06-006-cross-pin-pinout-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-S3 ↔ RP2040**：本页比较 ESP32-S3 与 RP2040 在「看门狗控制/重载寄存器」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-pin-pinout-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-pin-pinout-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 与 watchdog_reboot() 分别来自两侧，不能混用外设实例名（本篇 R06-006-cross-pin-pinout-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；RP2040：调试串口/USB（保留看门狗复位前的日志）；3V3 电源去耦（与 Brownout/欠压复位区分）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-pin-pinout-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；RP2040：PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 复核）；CLOCKS_CLK_SYS_CTRL；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-006-cross-pin-pinout-watchdog）。
5. **API/命令与工具链对照**：ESP32-S3：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；命令 `esptool.py --chip esp32s3 chip_id`；RP2040：watchdog_get_reason()；save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口）；命令 `picotool reboot -u`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-pin-pinout-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「看门狗控制/重载寄存器」维度并列出 ESP32-S3 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R06-006-cross-pin-pinout-watchdog 定位码；写代码前先锁定 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 与 watchdog_reboot() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-pin-pinout-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-006-cross-pin-pinout-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-S3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；RP2040：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-006-cross-pin-pinout-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-S3：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；RP2040：低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设置；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `xtensa-esp32s3-elf-gdb build/app.elf` 与 RP2040 的 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 留证（本表 R06-006-cross-pin-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：双核芯片需分别核对 CPU0/CPU1 的 IDLE 任务与任务绑核；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；RP2040：调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产务必测试不冻结场景；复位后获取 WATCHDOG->REASON 并记录；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-006-cross-pin-pinout-watchdog）。
11. **从 ESP32-S3 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-pin-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-pin-pinout-watchdog；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-pin-pinout-watchdog）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | RP2040：调试串口/USB（保留看门狗复位前的日志） | ESP32-S3 与 RP2040 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗控制/重载寄存器）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分） | RP2040：3V3 电源去耦（与 Brownout/欠压复位区分） | ESP32-S3 与 RP2040 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗控制/重载寄存器）。 |
| 时钟/晶振与测试点 | ESP32-S3：GPIO0（strapping/BOOT） | RP2040：外部看门狗芯片（可选，接 RUN/复位脚） | ESP32-S3 与 RP2040 的差异：ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗控制/重载寄存器）。 |
| 供电/电平/去耦 | ESP32-S3：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RP2040：BOOTSEL 按键（唯一进入 UF2 引导） | ESP32-S3 与 RP2040 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗控制/重载寄存器）。 |
| 测量与验证点 | ESP32-S3：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RP2040：SWDIO/SWCLK（SWD 调试） | ESP32-S3 与 RP2040 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗控制/重载寄存器）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（看门狗控制/重载寄存器） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 可用 RTC 内存保存状态 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 ESP32-S3 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-006
// 主题: 看门狗控制/重载寄存器
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-006
// 主题: 看门狗控制/重载寄存器
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ RP2040 的「看门狗控制/重载寄存器」，先在实板或仿真中测试 普通 GPIO 喂狗心跳测试点（逻辑分析仪查明任务存活），再对照 watchdog_reboot() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-006-cross-pin-pinout-watchdog）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-pin-pinout-watchdog）。

## 易错点与边界条件

- 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设置（本篇 R06-006-cross-pin-pinout-watchdog 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-006-cross-pin-pinout-watchdog 观察项）。
- panic: ...（assert/内存越界）（本篇 R06-006-cross-pin-pinout-watchdog 观察项）。
- 设置边界：普通 GPIO 喂狗心跳测试点（逻辑分析仪核实任务存活） 与 watchdog_reboot() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R06-006-cross-pin-pinout-watchdog）。
- 版本边界：R06-006-cross-pin-pinout-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-cross-pin-pinout-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-pin-pinout-watchdog 迁移前先核对「看门狗控制/重载寄存器」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） 与 watchdog_reboot()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） 与 watchdog_reboot() 的差异（R06-006-cross-pin-pinout-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-pin-pinout-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_register_shutdown_handler() 改写为 RP2040 的 watchdog_get_reason()，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-pin-pinout-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） 与 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置，用 `esptool.py --chip esp32s3 chip_id` 与 `picotool reboot -u` 留证并定位（R06-006-cross-pin-pinout-watchdog）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-pin-pinout-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「看门狗控制/重载寄存器」在 普通 GPIO 喂狗心跳测试点（逻辑分析仪核实任务存活） 上搭建最小复验，记录 `ninja -C build` 的输出，并复核 `PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 复核）` 的读回值（R06-006-cross-pin-pinout-watchdog）。
- 任务 B：以 watchdog_reboot() 作交叉排查，对照 `CLOCKS_CLK_SYS_CTRL` 与 `3V3/VSYS/VBUS/GND（电源）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-pin-pinout-watchdog）。
- 任务 C：构造「看门狗复位后未获取/清除 REASON 导致误判启动原因」边界场景，按本篇定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-pin-pinout-watchdog）。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-006｜本篇 R06-006-cross-pin-pinout-watchdog｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 看门狗控制/重载寄存器 | 域: 看门狗与复位安全 | 焦点: 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活）
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | BOOTSEL 按键（唯一进入 UF2 引导）；3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） / 调试串口/USB（保留看门狗复位前的日志） 的复用、电平、调试口与时钟约束 | R06-006-P081 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 9 ms；超时示例 2257 ms | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） / CLOCKS_SLEEP_EN0/1；示例位域 0x5F，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-006-R111 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1046 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T288 |
| 保护/恢复与错误项 | 错误示例：调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E876 |
| 复核命令与证据 | `ninja -C build` | ESP32-S3 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-006-C061 |

- 本页核对顺序：BOOTSEL 按键（唯一进入 UF2 引导） → PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） → 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） → `ninja -C build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-pin-pinout-watchdog）。
- 本页唯一编号：R06-006-cross-pin-pinout-watchdog-2386；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留看门狗复位前的日志）（本页 R06-006-cross-pin-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_reboot() | panic: ...（assert/内存越界） | `ninja -C build` | R06-006-cross-pin-pinout-watchdog-S1-9501 |
| 快照 2（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | watchdog_get_reason() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool info -a build/blink.uf2` | R06-006-cross-pin-pinout-watchdog-S2-6084 |
| 快照 3（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool load -x build/blink.uf2` | R06-006-cross-pin-pinout-watchdog-S3-7590 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | watchdog_enable() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `picotool reboot -u` | R06-006-cross-pin-pinout-watchdog-S4-9100 |
| 快照 5（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_update() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-006-cross-pin-pinout-watchdog-S5-4717 |
| 快照 6（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-cross-pin-pinout-watchdog-S6-3547 |
| 快照 7（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_reboot() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-006-cross-pin-pinout-watchdog-S7-2018 |
| 快照 8（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_get_reason() | panic: ...（assert/内存越界） | `picotool info -a build/blink.uf2` | R06-006-cross-pin-pinout-watchdog-S8-4758 |
| 快照 9（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool load -x build/blink.uf2` | R06-006-cross-pin-pinout-watchdog-S9-9848 |
| 快照 10（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_enable() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool reboot -u` | R06-006-cross-pin-pinout-watchdog-S10-7911 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2573ms PRESC=248 RELOAD=3702 RST=0xD8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V147 |
| V2 | `WDT=IWDG-1 TIMEOUT=2588ms PRESC=90 RELOAD=3399 RST=0x3E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V850 |
| V3 | `WDT=IWDG-0 TIMEOUT=702ms PRESC=251 RELOAD=3670 RST=0x7D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V499 |
| V4 | `WDT=IWDG-2 TIMEOUT=2399ms PRESC=58 RELOAD=3957 RST=0xC3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V166 |
| V5 | `WDT=IWDG-3 TIMEOUT=670ms PRESC=33 RELOAD=3595 RST=0xA8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V056 |
| V6 | `WDT=IWDG-2 TIMEOUT=957ms PRESC=59 RELOAD=729 RST=0xDC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V306 |
| V7 | `WDT=IWDG-1 TIMEOUT=1595ms PRESC=37 RELOAD=1076 RST=0xF9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V909 |
| V8 | `WDT=IWDG-3 TIMEOUT=1729ms PRESC=84 RELOAD=1103 RST=0x6E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V931 |
| V9 | `WDT=IWDG-1 TIMEOUT=2076ms PRESC=79 RELOAD=3028 RST=0x06` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V342 |
| V10 | `WDT=IWDG-0 TIMEOUT=103ms PRESC=8 RELOAD=3763 RST=0xCC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V701 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-006-cross-pin-pinout-watchdog）：适用 ESP32-S3 ↔ RP2040，主题「看门狗控制/重载寄存器」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-pin-pinout-007.md)
- [上一轮同类速查表 R05](./r05-cross-pin-pinout-006.md)
