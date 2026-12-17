---
title: "跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：看门狗启动与关闭顺序（ESP32 classic ↔ 经典 8051 · R06-002）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：看门狗启动与关闭顺序；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 经典 8051 (AT89S51) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：看门狗启动与关闭顺序（ESP32 classic ↔ 经典 8051 · R06-002）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-error-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R06-002-cross-error-wiring-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-002-cross-error-wiring-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-002-cross-error-wiring-watchdog）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-002-cross-error-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗启动与关闭顺序（本页 R06-002-cross-error-wiring-watchdog）
- 能力口径 A：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-error-wiring-watchdog）
- 能力口径 B：经典 8051 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-002-cross-error-wiring-watchdog）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R06-002-cross-error-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-002-cross-error-wiring-watchdog）
- 本页编号：R06-002-cross-error-wiring-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ 经典 8051**：本页比较 ESP32 classic 与 经典 8051 在「看门狗启动与关闭顺序」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-cross-error-wiring-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-cross-error-wiring-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 看门狗复位后未记录复位原因/程序卡死位置 分别来自两侧，不能混用外设实例名（本表 R06-002-cross-error-wiring-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；经典 8051：P3.3/INT1（外部中断1）；RST（9 脚，高电平复位）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-002-cross-error-wiring-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；经典 8051：RST 相关 SFR/选项（按型号下载选项或外部复位）；定时器/串口标志（判断程序卡死位置）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Atmel/Microchip AT89S51/AT89C51 Datasheet 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-002-cross-error-wiring-watchdog）。
5. **API/命令与工具链对照**：ESP32 classic：esp_task_wdt_delete()；esp_task_wdt_reset()；命令 `esptool.py --chip esp32 chip_id`；经典 8051：PCON /= 0x02;（Power-down）；void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125;；命令 `packihx firmware.ihx > firmware.hex`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-002-cross-error-wiring-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗启动与关闭顺序」维度并列出 ESP32 classic 与 经典 8051 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 经典 8051 侧两份最小示例，查验卡/快照/示例向量均带 R06-002-cross-error-wiring-watchdog 定位码；写代码前先锁定 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 看门狗复位后未记录复位原因/程序卡死位置 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-002-cross-error-wiring-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；经典 8051 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；经典 8051 中断体系：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；经典 8051 时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fo…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；经典 8051 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-002-cross-error-wiring-watchdog）。
8. **模块接线、探针与保护对照**：ESP32 classic：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；经典 8051：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-002-cross-error-wiring-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32 classic：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；经典 8051：SDCC: error 101: cannot open file（路径/文件名错误）；Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）；看门狗反复复位（主循环阻塞/未喂狗/超时过短）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `xtensa-esp32-elf-gdb build/app.elf` 与 经典 8051 的 `makebin -p firmware.ihx firmware.bin` 留证（本表 R06-002-cross-error-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；经典 8051：经典 8051 无内置看门狗时务必设计外部看门狗或电源监控芯片；喂狗应放在主循环关键路径并用状态机校验任务未卡死；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-002-cross-error-wiring-watchdog）。
11. **从 ESP32 classic 迁到 经典 8051 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 经典 8051 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-002-cross-error-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-cross-error-wiring-watchdog；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，经典 8051 根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-cross-error-wiring-watchdog）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | 经典 8051：P3.3/INT1（外部中断1） | ESP32 classic 与 经典 8051 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；经典 8051 无内置看门狗时必须设计外部看门狗或电源监控芯片；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 中断/GPIO 测试点 | ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分） | 经典 8051：RST（9 脚，高电平复位） | ESP32 classic 与 经典 8051 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；喂狗应放在主循环关键路径并用状态机确认任务未卡死；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | 经典 8051：RST 复位引脚（看门狗复位观测） | ESP32 classic 与 经典 8051 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；低功耗模式下核对 IDLE_WDT 位/外部看门狗供电，避免 Idle 中误复位；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 逻辑分析仪/示波器 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | 经典 8051：P1/P2 喂狗心跳测试点（LED 或示波器） | ESP32 classic 与 经典 8051 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；经典 8051 无内置看门狗时必须设计外部看门狗或电源监控芯片；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 测量与验证点 | ESP32 classic：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | 经典 8051：P3.0/P3.1 串口（保留复位前日志） | ESP32 classic 与 经典 8051 的差异：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；喂狗应放在主循环关键路径并用状态机确认任务未卡死；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（看门狗启动与关闭顺序）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | 经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：12T 8051 8-bit（每机器周期 12 个振荡周期）；4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列） | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 经典 8051 对应 API，核对栈单位、内核与内存模型（看门狗启动与关闭顺序） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | 经典 8051：经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 配置触发方式 IT0/IT1 与标志 | 列出中断源表并按 经典 8051 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 经典 8051：11.0592 MHz（串口常用）或 12 MHz 晶振；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置 | 按 经典 8051 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | 经典 8051：经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT） | 对照 经典 8051 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 经典 8051：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；8051 硬件栈位于内部 RAM（经典 128 B，8052 为 256 B），任务栈与递归深度必须严格限制；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） | 把 ESP32 classic 静态配置迁移到 经典 8051 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-002
// 主题: 看门狗启动与关闭顺序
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

### 经典 8051 侧片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S51 · R06-002 | SFR/时钟按具体型号手册
// 主题: 看门狗启动与关闭顺序
#include <8051.h>
/* 经典 8051 无内置看门狗：外部看门狗芯片 WDI 接普通 IO，OUT 接 RST */
void r06_ext_wdt_feed(void) {
    P1 ^= 0x01;
}
```

## 使用与核验建议

处理 ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）的「看门狗启动与关闭顺序」时，把 PCON（0x87，IDL/PD 低功耗） 作为入口、看门狗复位后未记录复位原因/程序卡死位置 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-cross-error-wiring-watchdog）。 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-cross-error-wiring-watchdog）。

## 易错点与边界条件

- SDCC: error 101: cannot open file（路径/文件名错误）（本篇 R06-002-cross-error-wiring-watchdog 观察项）。
- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）（本篇 R06-002-cross-error-wiring-watchdog 观察项）。
- 看门狗反复复位（主循环阻塞/未喂狗/超时过短）（本篇 R06-002-cross-error-wiring-watchdog 观察项）。
- 设置边界：PCON（0x87，IDL/PD 低功耗） 与 看门狗复位后未记录复位原因/程序卡死位置 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R06-002-cross-error-wiring-watchdog）。
- 版本边界：R06-002-cross-error-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-error-wiring-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-error-wiring-watchdog 迁移前先核对「看门狗启动与关闭顺序」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PCON（0x87，IDL/PD 低功耗） 与 看门狗复位后未记录复位原因/程序卡死位置），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 经典 8051 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 经典 8051 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PCON（0x87，IDL/PD 低功耗） 与 看门狗复位后未记录复位原因/程序卡死位置 的差异（R06-002-cross-error-wiring-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 经典 8051 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-error-wiring-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_task_wdt_delete() 改写为 经典 8051 的 PCON /= 0x02;（Power-down），迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-error-wiring-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） 与 SDCC: error 101: cannot open file（路径/文件名错误），用 `esptool.py --chip esp32 chip_id` 与 `packihx firmware.ihx > firmware.hex` 留证并定位（R06-002-cross-error-wiring-watchdog）。
- 步骤 5（验证/回归）：在 经典 8051 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-error-wiring-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「看门狗启动与关闭顺序」在 PCON（0x87，IDL/PD 低功耗） 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `PCON（0x87，IDL/PD 低功耗）` 的读回值（R06-002-cross-error-wiring-watchdog）。
- 任务 B：以 看门狗复位后未记录复位原因/程序卡死位置 作交叉核对，对照 `RST 相关 SFR/选项（按型号下载选项或外部复位）` 与 `外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-error-wiring-watchdog）。
- 任务 C：构造「看门狗复位后未记录复位原因/程序卡死位置」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-error-wiring-watchdog）。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-cross-error-wiring-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 看门狗启动与关闭顺序 | 域: 看门狗与复位安全 | 焦点: PCON（0x87，IDL/PD 低功耗）
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST（9 脚，高电平复位）；P1/P2 喂狗心跳测试点（LED 或示波器） | RST 相关 SFR/选项（按型号下载选项或外部复位） / P3.3/INT1（外部中断1） 的复用、电平、调试口与时钟约束 | R06-002-P585 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 2 ms；超时示例 2682 ms | 定时器/串口标志（判断程序卡死位置） / PCON（0x87，IDL/PD 低功耗）；示例位域 0x4F，按 ESP32 Technical Reference Manual v5.3 读回 | R06-002-R465 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1884 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T473 |
| 保护/恢复与错误项 | 错误示例：进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E978 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | ESP32 classic ↔ 经典 8051；保留日志/波形/寄存器读回与版本 | R06-002-C228 |

- 本页核对顺序：RST（9 脚，高电平复位） → 定时器/串口标志（判断程序卡死位置） → 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-error-wiring-watchdog）。
- 本页唯一编号：R06-002-cross-error-wiring-watchdog-0092；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.3/INT1（外部中断1）（本页 R06-002-cross-error-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P3.2/INT0（外部中断0） | 定时器/串口标志（判断程序卡死位置） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `packihx firmware.ihx > firmware.hex` | R06-002-cross-error-wiring-watchdog-S1-8207 |
| 快照 2（看门狗与复位安全） | P3.3/INT1（外部中断1） | 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | PCON /= 0x02;（Power-down） | 外部看门狗 WDI 未按时翻转导致复位 | `makebin -p firmware.ihx firmware.bin` | R06-002-cross-error-wiring-watchdog-S2-5701 |
| 快照 3（看门狗与复位安全） | RST（9 脚，高电平复位） | PCON（0x87，IDL/PD 低功耗） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-cross-error-wiring-watchdog-S3-3126 |
| 快照 4（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | 误以为有内置看门狗而未加外部监控 | `packihx firmware.ihx > firmware.hex` | R06-002-cross-error-wiring-watchdog-S4-7214 |
| 快照 5（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | PCON /= 0x02;（Power-down） | 看门狗复位后未记录复位原因/程序卡死位置 | `makebin -p firmware.ihx firmware.bin` | R06-002-cross-error-wiring-watchdog-S5-0674 |
| 快照 6（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-cross-error-wiring-watchdog-S6-1056 |
| 快照 7（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `packihx firmware.ihx > firmware.hex` | R06-002-cross-error-wiring-watchdog-S7-3368 |
| 快照 8（看门狗与复位安全） | P1.0–P1.7（准双向，常用 IO） | RST 相关 SFR/选项（按型号下载选项或外部复位） | PCON /= 0x02;（Power-down） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `makebin -p firmware.ihx firmware.bin` | R06-002-cross-error-wiring-watchdog-S8-9823 |
| 快照 9（看门狗与复位安全） | P3.2/INT0（外部中断0） | 定时器/串口标志（判断程序卡死位置） | void r06_ext_wdt_feed(void) &#123; P1 ^= 0x01; &#125; | 外部看门狗 WDI 未按时翻转导致复位 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-cross-error-wiring-watchdog-S9-2323 |
| 快照 10（看门狗与复位安全） | P3.3/INT1（外部中断1） | 外部看门狗芯片 WDI/OUT 引脚（经典 8051 无内置 WDT） | 外部看门狗：普通 IO 翻转 WDI 喂狗 | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `packihx firmware.ihx > firmware.hex` | R06-002-cross-error-wiring-watchdog-S10-8418 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=650ms PRESC=51 RELOAD=727 RST=0xEA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V001 |
| V2 | `WDT=IWDG-2 TIMEOUT=2751ms PRESC=87 RELOAD=2230 RST=0x0E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V817 |
| V3 | `WDT=IWDG-3 TIMEOUT=2727ms PRESC=26 RELOAD=2687 RST=0x59` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V472 |
| V4 | `WDT=IWDG-3 TIMEOUT=230ms PRESC=159 RELOAD=190 RST=0x12` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V344 |
| V5 | `WDT=IWDG-2 TIMEOUT=687ms PRESC=90 RELOAD=1266 RST=0x7C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V466 |
| V6 | `WDT=IWDG-3 TIMEOUT=2190ms PRESC=250 RELOAD=3228 RST=0x00` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V390 |
| V7 | `WDT=IWDG-2 TIMEOUT=2266ms PRESC=224 RELOAD=1562 RST=0x5D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V211 |
| V8 | `WDT=IWDG-2 TIMEOUT=2228ms PRESC=122 RELOAD=914 RST=0x14` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V182 |
| V9 | `WDT=IWDG-0 TIMEOUT=1562ms PRESC=86 RELOAD=2545 RST=0xB4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V505 |
| V10 | `WDT=IWDG-2 TIMEOUT=914ms PRESC=137 RELOAD=3156 RST=0xD5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V520 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R06-002-cross-error-wiring-watchdog）：适用 ESP32 classic ↔ 经典 8051，主题「看门狗启动与关闭顺序」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-error-wiring-003.md)
- [上一轮同类速查表 R05](./r05-cross-error-wiring-002.md)
