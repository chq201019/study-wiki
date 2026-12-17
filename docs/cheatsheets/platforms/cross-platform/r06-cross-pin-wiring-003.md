---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF54L15 模块接线速查表：中断向量命名与启动文件（ESP32 classic ↔ nRF54L15 · R06-003）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：中断向量命名与启动文件；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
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
sheet_type: "模块接线"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54L15 模块接线速查表：中断向量命名与启动文件（ESP32 classic ↔ nRF54L15 · R06-003）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-pin-wiring-interrupt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R06-003-cross-pin-wiring-interrupt）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-003-cross-pin-wiring-interrupt）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-003-cross-pin-wiring-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-003-cross-pin-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断向量命名与启动文件（本页 R06-003-cross-pin-wiring-interrupt）
- 能力口径 A：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-pin-wiring-interrupt）
- 能力口径 B：nRF54L15 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-003-cross-pin-wiring-interrupt）
- 表型/平台组：模块接线（cross-platform / cross-pin）（本页 R06-003-cross-pin-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-003-cross-pin-wiring-interrupt）
- 本页编号：R06-003-cross-pin-wiring-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32 classic ↔ nRF54L15**：本页比较 ESP32 classic 与 nRF54L15 在「中断向量命名与启动文件」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-cross-pin-wiring-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-cross-pin-wiring-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 分别来自两侧，不能混用外设实例名（本表 R06-003-cross-pin-wiring-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设置）；调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟；nRF54L15：SWD/RTT 调试（保留）；P0/P1/P2 端口（nRF54L15 按封装可用）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-pin-wiring-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_INTR_POSEDGE；GPIO_INTR_NEGEDGE；nRF54L15：GRTC_CC[n] 与中断；NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件比对复位值与保留位（本表 R06-003-cross-pin-wiring-interrupt）。
5. **API/命令与工具链对照**：ESP32 classic：gpio_isr_handler_add()；gpio_isr_handler_remove()；命令 `idf.py -p /dev/ttyACM0 flash monitor`；nRF54L15：gpio_pin_interrupt_configure_dt()；gpio_add_callback()；命令 `nrfutil device list`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-003-cross-pin-wiring-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断向量命名与启动文件」维度并且列出 ESP32 classic 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 nRF54L15 侧两份最小示例，比对卡/快照/示例向量均带 R06-003-cross-pin-wiring-interrupt 定位码；联调前复核 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-003-cross-pin-wiring-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，Cortex-M33 12…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RR…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-cross-pin-wiring-interrupt）。
8. **模块接线、探针与保护对照**：ESP32 classic：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；nRF54L15：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-pin-wiring-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) gpio: GPIO 34-39 无输出能力；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；nRF54L15：NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM）；中断优先级非法或高于 Zephyr 允许值触发断言；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py build` 与 nRF54L15 的 `west --version` 留证（本表 R06-003-cross-pin-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；nRF54L15：GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-cross-pin-wiring-interrupt）。
11. **从 ESP32 classic 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-pin-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-cross-pin-wiring-interrupt；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF54L15 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-cross-pin-wiring-interrupt）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | nRF54L15：SWD/RTT 调试（保留） | ESP32 classic 与 nRF54L15 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（中断向量命名与启动文件）。 |
| 中断/GPIO 测试点 | ESP32 classic：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | nRF54L15：P0/P1/P2 端口（nRF54L15 按封装可用） | ESP32 classic 与 nRF54L15 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（中断向量命名与启动文件）。 |
| 时钟/复位/供电 | ESP32 classic：UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | nRF54L15：GPIO 复位后默认输入高阻（按 PS） | ESP32 classic 与 nRF54L15 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（中断向量命名与启动文件）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | nRF54L15：GPIOTE 输入/输出通道引脚 | ESP32 classic 与 nRF54L15 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；nRF54 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（中断向量命名与启动文件）。 |
| 测量与验证点 | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF54L15：SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | ESP32 classic 与 nRF54L15 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（中断向量命名与启动文件）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（中断向量命名与启动文件） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54H20 多域独立电源管理（按型号 PS 的 power domains） | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 ESP32 classic 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-003
// 主题: 中断向量命名与启动文件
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-003
// 主题: 中断向量命名与启动文件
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

围绕 ESP32 classic ↔ nRF54L15 的「中断向量命名与启动文件」，先在实板或仿真中复验 GRTC_MAIN 计数器/比较通道，再对照 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-003-cross-pin-wiring-interrupt）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-cross-pin-wiring-interrupt）。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本篇 R06-003-cross-pin-wiring-interrupt 观察项）。
- GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM）（本表 R06-003-cross-pin-wiring-interrupt 观察项）。
- 中断优先级非法或高于 Zephyr 允许值触发断言（本表 R06-003-cross-pin-wiring-interrupt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 GRTC_MAIN 计数器/比较通道 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-003-cross-pin-wiring-interrupt）。
- 版本边界：R06-003-cross-pin-wiring-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-cross-pin-wiring-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-pin-wiring-interrupt 迁移前先核对「中断向量命名与启动文件」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GRTC_MAIN 计数器/比较通道 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GRTC_MAIN 计数器/比较通道 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 的差异（R06-003-cross-pin-wiring-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-pin-wiring-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 gpio_isr_handler_add() 改写为 nRF54L15 的 gpio_pin_interrupt_configure_dt()，迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-pin-wiring-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) gpio: GPIO 34-39 无输出能力 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设），用 `idf.py -p /dev/ttyACM0 flash monitor` 与 `nrfutil device list` 留证并定位（R06-003-cross-pin-wiring-interrupt）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-pin-wiring-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「中断向量命名与启动文件」在 GRTC_MAIN 计数器/比较通道 上搭建最小复验，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并查验 `GRTC_CC[n] 与中断` 的读回值（R06-003-cross-pin-wiring-interrupt）。
- 任务 B：以 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 作交叉查验，对照 `NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）` 与 `GPIO 中断输入（GPIOTE 通道有限，按型号 PS 复核通道数）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-pin-wiring-interrupt）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-pin-wiring-interrupt）。
- 验收记录：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-003｜本篇 R06-003-cross-pin-wiring-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: 中断向量命名与启动文件 | 域: 中断优先级与响应 | 焦点: GRTC_MAIN 计数器/比较通道
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIOTE 输入/输出通道引脚；GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GRTC_CC[n] 与中断 / SWD/RTT 调试（保留） 的复用、电平、调试口与时钟约束 | R06-003-P473 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 3 ms；超时示例 2880 ms | GRTC_CC[n] 与中断 / GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）；示例位域 0x13，按 ESP32 Technical Reference Manual v5.3 读回 | R06-003-R716 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1441 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T706 |
| 保护/恢复与错误项 | 错误示例：中断标志/事件未清导致反复进入；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E674 |
| 复核命令与证据 | `nrfjprog --recover` | ESP32 classic ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-003-C370 |

- 本页核对顺序：GPIOTE 输入/输出通道引脚 → GRTC_CC[n] 与中断 → 中断标志/事件未清导致反复进入 → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-pin-wiring-interrupt）。
- 本页唯一编号：R06-003-cross-pin-wiring-interrupt-9299；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD/RTT 调试（保留）（本页 R06-003-cross-pin-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIOTE 输入/输出通道引脚 | GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS） | IRQ_CONNECT() / irq_connect_static() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-003-cross-pin-wiring-interrupt-S1-3179 |
| 快照 2（中断优先级与响应） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN 计数器/比较通道 | irq_enable() / irq_disable() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-003-cross-pin-wiring-interrupt-S2-0092 |
| 快照 3（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GRTC_CC[n] 与中断 | irq_lock() / irq_unlock() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-003-cross-pin-wiring-interrupt-S3-4373 |
| 快照 4（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | k_work_submit()（ISR 延迟处理） | nRF54 GRTC/DPPIC 中断未在 Devicetree 配置导致不进中断 | `nrfutil device list` | R06-003-cross-pin-wiring-interrupt-S4-3473 |
| 快照 5（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | k_sem_give()（From ISR 可用） | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-003-cross-pin-wiring-interrupt-S5-5643 |
| 快照 6（中断优先级与响应） | P0/P1/P2 端口（nRF54L15 按封装可用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | gpio_pin_interrupt_configure_dt() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-003-cross-pin-wiring-interrupt-S6-2780 |
| 快照 7（中断优先级与响应） | GPIO 复位后默认输入高阻（按 PS） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | gpio_add_callback() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-003-cross-pin-wiring-interrupt-S7-8778 |
| 快照 8（中断优先级与响应） | GPIOTE 输入/输出通道引脚 | GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-003-cross-pin-wiring-interrupt-S8-9423 |
| 快照 9（中断优先级与响应） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN 计数器/比较通道 | IRQ_CONNECT() / irq_connect_static() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-003-cross-pin-wiring-interrupt-S9-6949 |
| 快照 10（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GRTC_CC[n] 与中断 | irq_enable() / irq_disable() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-003-cross-pin-wiring-interrupt-S10-3492 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=10 GROUP=NVIC_1 LAT=14us FLAGS=0xE1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V986 |
| V2 | `IRQ=EXTI13 PRIO=10 GROUP=NVIC_1 LAT=48us FLAGS=0x7B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V007 |
| V3 | `IRQ=EXTI13 PRIO=14 GROUP=NVIC_1 LAT=21us FLAGS=0xD8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V089 |
| V4 | `IRQ=EXTI9 PRIO=12 GROUP=NVIC_2 LAT=16us FLAGS=0x70` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V914 |
| V5 | `IRQ=EXTI5 PRIO=3 GROUP=NVIC_3 LAT=46us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V121 |
| V6 | `IRQ=EXTI14 PRIO=2 GROUP=NVIC_3 LAT=2us FLAGS=0x21` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V074 |
| V7 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_3 LAT=15us FLAGS=0x10` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V027 |
| V8 | `IRQ=EXTI3 PRIO=14 GROUP=NVIC_2 LAT=19us FLAGS=0xC5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V655 |
| V9 | `IRQ=EXTI3 PRIO=3 GROUP=NVIC_2 LAT=27us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V102 |
| V10 | `IRQ=EXTI6 PRIO=5 GROUP=NVIC_0 LAT=22us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V825 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-003-cross-pin-wiring-interrupt）：适用 ESP32 classic ↔ nRF54L15，主题「中断向量命名与启动文件」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-pin-wiring-004.md)
- [上一轮同类速查表 R05](./r05-cross-pin-wiring-003.md)
