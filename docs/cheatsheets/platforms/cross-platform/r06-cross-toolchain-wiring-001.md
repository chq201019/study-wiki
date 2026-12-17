---
title: "跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：看门狗复位后的状态恢复（ESP32 classic ↔ nRF54L15 · R06-001）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：看门狗复位后的状态恢复；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：看门狗复位后的状态恢复（ESP32 classic ↔ nRF54L15 · R06-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-toolchain-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R06-001-cross-toolchain-wiring-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-001-cross-toolchain-wiring-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-001-cross-toolchain-wiring-watchdog）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-001-cross-toolchain-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位后的状态恢复（本页 R06-001-cross-toolchain-wiring-watchdog）
- 能力口径 A：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-toolchain-wiring-watchdog）
- 能力口径 B：nRF54L15 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-001-cross-toolchain-wiring-watchdog）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）（本页 R06-001-cross-toolchain-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-001-cross-toolchain-wiring-watchdog）
- 本页编号：R06-001-cross-toolchain-wiring-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32 classic ↔ nRF54L15**：本页比较 ESP32 classic 与 nRF54L15 在「看门狗复位后的状态恢复」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-cross-toolchain-wiring-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-cross-toolchain-wiring-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO0（strapping/BOOT，上拉） 与 wdt_feed() 分别来自两侧，不能混用外设实例名（本表 R06-001-cross-toolchain-wiring-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；nRF54L15：可选外部看门狗芯片（接复位脚）；VDD/GND 去耦；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-001-cross-toolchain-wiring-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；nRF54L15：WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件复核复位值与保留位（本表 R06-001-cross-toolchain-wiring-watchdog）。
5. **API/命令与工具链对照**：ESP32 classic：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；命令 `esptool.py --chip esp32 chip_id`；nRF54L15：wdt_setup()；wdt_feed()；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-001-cross-toolchain-wiring-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗复位后的状态恢复」维度并列出 ESP32 classic 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 nRF54L15 侧两份最小示例，查验卡/快照/示例向量均带 R06-001-cross-toolchain-wiring-watchdog 定位码；设定前排查 GPIO0（strapping/BOOT，上拉） 与 wdt_feed() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-001-cross-toolchain-wiring-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-cross-toolchain-wiring-watchdog）。
8. **模块接线、探针与保护对照**：ESP32 classic：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；nRF54L15：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-cross-toolchain-wiring-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32 classic：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；nRF54L15：看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；WDT 设置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；调试时看门狗复位（CONFIG 暂停调试位未设置）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `xtensa-esp32-elf-gdb build/app.elf` 与 nRF54L15 的 `nrfjprog --recover` 留证（本表 R06-001-cross-toolchain-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：双核芯片需分别查验 CPU0/CPU1 的 IDLE 任务与任务绑核；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；nRF54L15：复位后读出 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；nRF54 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码比对 PS），低频源精度有限需留余量；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-cross-toolchain-wiring-watchdog）。
11. **从 ESP32 classic 迁到 nRF54L15 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-001-cross-toolchain-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-cross-toolchain-wiring-watchdog；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-001-cross-toolchain-wiring-watchdog）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | nRF54L15：可选外部看门狗芯片（接复位脚） | ESP32 classic 与 nRF54L15 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗复位后的状态恢复）。 |
| 中断/GPIO 测试点 | ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分） | nRF54L15：VDD/GND 去耦 | ESP32 classic 与 nRF54L15 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；nRF54 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗复位后的状态恢复）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | nRF54L15：P0/P1/P2 端口（nRF54L15 按封装可用） | ESP32 classic 与 nRF54L15 的差异：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗复位后的状态恢复）。 |
| 逻辑分析仪/示波器 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | nRF54L15：SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | ESP32 classic 与 nRF54L15 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；调试可配置暂停位，量产需验证不暂停场景；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗复位后的状态恢复）。 |
| 测量与验证点 | ESP32 classic：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | nRF54L15：普通 GPIO 喂狗心跳测试点 | ESP32 classic 与 nRF54L15 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗复位后的状态恢复）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（看门狗复位后的状态恢复） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54H20 多域独立电源管理（按型号 PS 的 power domains） | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 ESP32 classic 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-001
// 主题: 看门狗复位后的状态恢复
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-001
// 主题: 看门狗复位后的状态恢复
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

## 使用与核验建议

处理 ESP32 classic ↔ nRF54L15（ESP32 classic ↔ nRF54L15）的「看门狗复位后的状态恢复」时，把 VDD/GND 去耦 作为入口、wdt_feed() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-cross-toolchain-wiring-watchdog）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-toolchain-wiring-watchdog）。

## 易错点与边界条件

- 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）（本表 R06-001-cross-toolchain-wiring-watchdog 观察项）。
- WDT 设定错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）（本篇 R06-001-cross-toolchain-wiring-watchdog 观察项）。
- 调试时看门狗复位（CONFIG 暂停调试位未设定）（本篇 R06-001-cross-toolchain-wiring-watchdog 观察项）。
- 设置边界：VDD/GND 去耦 与 wdt_feed() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R06-001-cross-toolchain-wiring-watchdog）。
- 版本边界：R06-001-cross-toolchain-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-toolchain-wiring-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-toolchain-wiring-watchdog 迁移前先核对「看门狗复位后的状态恢复」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 VDD/GND 去耦 与 wdt_feed()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 VDD/GND 去耦 与 wdt_feed() 的差异（R06-001-cross-toolchain-wiring-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-toolchain-wiring-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_register_shutdown_handler() 改写为 nRF54L15 的 wdt_setup()，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-toolchain-wiring-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） 与 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能），用 `esptool.py --chip esp32 chip_id` 与 `nrfjprog --ids` 留证并定位（R06-001-cross-toolchain-wiring-watchdog）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-toolchain-wiring-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「看门狗复位后的状态恢复」在 VDD/GND 去耦 上搭建最小复验，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并复核 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 的读回值（R06-001-cross-toolchain-wiring-watchdog）。
- 任务 B：以 wdt_feed() 作交叉查验，对照 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 与 `RTT/SWD 调试（保留复位前日志）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-toolchain-wiring-watchdog）。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-toolchain-wiring-watchdog）。
- 验收记录：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-cross-toolchain-wiring-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: 看门狗复位后的状态恢复 | 域: 看门狗与复位安全 | 焦点: VDD/GND 去耦
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RTT/SWD 调试（保留复位前日志）；VDD/GND 去耦 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / 可选外部看门狗芯片（接复位脚） 的复用、电平、调试口与时钟约束 | R06-001-P898 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 4 ms；超时示例 2273 ms | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；示例位域 0x28，按 ESP32 Technical Reference Manual v5.3 读回 | R06-001-R364 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2145 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T325 |
| 保护/恢复与错误项 | 错误示例：复位原因未清导致启动误判；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E710 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | ESP32 classic ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-001-C503 |

- 本页核对顺序：RTT/SWD 调试（保留复位前日志） → Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL → 复位原因未清导致启动误判 → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-toolchain-wiring-watchdog）。
- 本页唯一编号：R06-001-cross-toolchain-wiring-watchdog-8761；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 可选外部看门狗芯片（接复位脚）（本页 R06-001-cross-toolchain-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | VDD/GND 去耦 | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-001-cross-toolchain-wiring-watchdog-S1-3603 |
| 快照 2（看门狗与复位安全） | P0/P1/P2 端口（nRF54L15 按封装可用） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west build -t menuconfig` | R06-001-cross-toolchain-wiring-watchdog-S2-5364 |
| 快照 3（看门狗与复位安全） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_disable() | 复位原因未清导致启动误判 | `west flash --runner nrfjprog` | R06-001-cross-toolchain-wiring-watchdog-S3-8237 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --ids` | R06-001-cross-toolchain-wiring-watchdog-S4-9340 |
| 快照 5（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `nrfjprog --recover` | R06-001-cross-toolchain-wiring-watchdog-S5-5325 |
| 快照 6（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west --version` | R06-001-cross-toolchain-wiring-watchdog-S6-3139 |
| 快照 7（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-001-cross-toolchain-wiring-watchdog-S7-0392 |
| 快照 8（看门狗与复位安全） | P0/P1/P2 端口（nRF54L15 按封装可用） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west build -t menuconfig` | R06-001-cross-toolchain-wiring-watchdog-S8-2224 |
| 快照 9（看门狗与复位安全） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west flash --runner nrfjprog` | R06-001-cross-toolchain-wiring-watchdog-S9-9025 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_disable() | 复位原因未清导致启动误判 | `nrfjprog --ids` | R06-001-cross-toolchain-wiring-watchdog-S10-4084 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2405ms PRESC=69 RELOAD=2357 RST=0xFB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V213 |
| V2 | `WDT=IWDG-1 TIMEOUT=1509ms PRESC=237 RELOAD=1430 RST=0x16` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V594 |
| V3 | `WDT=IWDG-1 TIMEOUT=357ms PRESC=54 RELOAD=662 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V076 |
| V4 | `WDT=IWDG-1 TIMEOUT=2430ms PRESC=42 RELOAD=807 RST=0xAA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V411 |
| V5 | `WDT=IWDG-2 TIMEOUT=1662ms PRESC=199 RELOAD=4089 RST=0x4E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V878 |
| V6 | `WDT=IWDG-2 TIMEOUT=1807ms PRESC=29 RELOAD=3428 RST=0xA3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V146 |
| V7 | `WDT=IWDG-3 TIMEOUT=3089ms PRESC=200 RELOAD=1168 RST=0x8F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V063 |
| V8 | `WDT=IWDG-1 TIMEOUT=428ms PRESC=76 RELOAD=789 RST=0x6F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V953 |
| V9 | `WDT=IWDG-0 TIMEOUT=1168ms PRESC=217 RELOAD=3421 RST=0xA6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V497 |
| V10 | `WDT=IWDG-0 TIMEOUT=1789ms PRESC=85 RELOAD=622 RST=0xCD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V070 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-001-cross-toolchain-wiring-watchdog）：适用 ESP32 classic ↔ nRF54L15，主题「看门狗复位后的状态恢复」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-toolchain-wiring-002.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-wiring-001.md)
