---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：任务栈大小与高水位线（ESP32 classic ↔ nRF52 · R06-009）"
description: "ESP32 classic ↔ nRF52 外设/寄存器速查表：任务栈大小与高水位线；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF52 (nRF52840-DK) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：任务栈大小与高水位线（ESP32 classic ↔ nRF52 · R06-009）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-api-peripheral-rtos

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52（本页 R06-009-cross-api-peripheral-rtos）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-009-cross-api-peripheral-rtos）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-009-cross-api-peripheral-rtos）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-009-cross-api-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：任务栈大小与高水位线（本页 R06-009-cross-api-peripheral-rtos）
- 能力口径 A：ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-009-cross-api-peripheral-rtos）
- 能力口径 B：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-009-cross-api-peripheral-rtos）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R06-009-cross-api-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-009-cross-api-peripheral-rtos）
- 本页编号：R06-009-cross-api-peripheral-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ nRF52**：本页比较 ESP32 classic 与 nRF52 在「任务栈大小与高水位线」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-009-cross-api-peripheral-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-009-cross-api-peripheral-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） 与 k_work_submit() 分别来自两侧，不能混用外设实例名（本篇 R06-009-cross-api-peripheral-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；GPIO21/22（I2C 常用 SDA/SCL）；nRF52：SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）；普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-009-cross-api-peripheral-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；nRF52：TIMER_MODE；TIMER_BITMODE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 nRF52840 Product Specification v1.11 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-009-cross-api-peripheral-rtos）。
5. **API/命令与工具链对照**：ESP32 classic：uxTaskGetStackHighWaterMark()；vTaskList()；命令 `esptool.py --chip esp32 read_mac`；nRF52：irq_connect_static() / IRQ_CONNECT()；device_is_ready() / wdt_setup() / wdt_feed()；命令 `west build -t rom_report`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-009-cross-api-peripheral-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「任务栈大小与高水位线」维度并且列出 ESP32 classic 与 nRF52 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 nRF52 侧两份最小示例，比对卡/快照/示例向量均带 R06-009-cross-api-peripheral-rtos 定位码；先比对 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） 与 k_work_submit() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-009-cross-api-peripheral-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-009-cross-api-peripheral-rtos）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；nRF52：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-009-cross-api-peripheral-rtos）。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_INVALID_ARG（gpio_config 参数越界）；E (log) gpio: GPIO 34-39 无输出能力；E (log) ledc: ledc_set_duty: channel not configured；nRF52：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 与 nRF52 的 `west --version` 留证（本篇 R06-009-cross-api-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 复核；ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；nRF52：线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-009-cross-api-peripheral-rtos）。
11. **从 ESP32 classic 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF52 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-009-cross-api-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-cross-api-peripheral-rtos；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-009-cross-api-peripheral-rtos）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32 classic：GPIO_PINn_REG（中断使能/状态） | nRF52：TIMER_MODE | ESP32 classic 与 nRF52 的差异：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 核对；线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（任务栈大小与高水位线）。 |
| 时钟/复位/定时器寄存器 | ESP32 classic：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | nRF52：TIMER_BITMODE | ESP32 classic 与 nRF52 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（任务栈大小与高水位线）。 |
| 看门狗/低功耗寄存器 | ESP32 classic：任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | nRF52：TIMER_PRESCALER | ESP32 classic 与 nRF52 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（任务栈大小与高水位线）。 |
| 状态/错误标志 | ESP32 classic：E (log) rmt: no free RMT channel | nRF52：直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | ESP32 classic 与 nRF52 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 核对）），PPI 可在 CPU 睡眠时连接事件与任务；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（任务栈大小与高水位线）。 |
| 配置顺序与回读 | ESP32 classic：TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | nRF52：devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | ESP32 classic 与 nRF52 的差异：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 核对；线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（任务栈大小与高水位线）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（任务栈大小与高水位线） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 ESP32 classic 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-009
// 主题: 任务栈大小与高水位线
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

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-009
// 主题: 任务栈大小与高水位线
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

联调 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「任务栈大小与高水位线」前，先读清 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 k_work_submit() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-009-cross-api-peripheral-rtos）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-cross-api-peripheral-rtos）。

## 易错点与边界条件

- 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）（本表 R06-009-cross-api-peripheral-rtos 观察项）。
- 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本篇 R06-009-cross-api-peripheral-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本篇 R06-009-cross-api-peripheral-rtos 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.26/P0.27（TWIM0 SDA/SCL 常用） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-009-cross-api-peripheral-rtos）。
- 版本边界：R06-009-cross-api-peripheral-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-009-cross-api-peripheral-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-009-cross-api-peripheral-rtos 迁移前先核对「任务栈大小与高水位线」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 k_work_submit()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 nRF52 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 nRF52 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 k_work_submit() 的差异（R06-009-cross-api-peripheral-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 nRF52 对应寄存器/接口，逐项回读并测节拍（R06-009-cross-api-peripheral-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 uxTaskGetStackHighWaterMark() 改写为 nRF52 的 irq_connect_static() / IRQ_CONNECT()，迁移任务/队列/信号量/定时器与配置宏（R06-009-cross-api-peripheral-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（gpio_config 参数越界） 与 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL），用 `esptool.py --chip esp32 read_mac` 与 `west build -t rom_report` 留证并定位（R06-009-cross-api-peripheral-rtos）。
- 步骤 5（验证/回归）：在 nRF52 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-009-cross-api-peripheral-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「任务栈大小与高水位线」在 P0.26/P0.27（TWIM0 SDA/SCL 常用） 上搭建最小测试，记录 `west debug` 的输出，并比对 `POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）` 的读回值（R06-009-cross-api-peripheral-rtos）。
- 任务 B：以 k_work_submit() 作交叉核对，对照 `TIMER_MODE` 与 `P0.05–P0.08（GPIOTE/普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-api-peripheral-rtos）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）」边界场景，按本表定位步骤排查并用 `west build -t rom_report` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-api-peripheral-rtos）。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：RTOS 内核与并发（交叉五类）｜R06-009｜本篇 R06-009-cross-api-peripheral-rtos｜核验人/日期：______。

```bash
# R06-009 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: 任务栈大小与高水位线 | 域: RTOS 内核与并发 | 焦点: P0.26/P0.27（TWIM0 SDA/SCL 常用）
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.05–P0.08（GPIOTE/普通 IO）；P0.11（按钮/普通 IO 常用） | TIMER_MODE / SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） 的复用、电平、调试口与时钟约束 | R06-009-P021 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 18 ms；超时示例 2574 ms | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） / POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；示例位域 0x17，按 ESP32 Technical Reference Manual v5.3 读回 | R06-009-R588 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1139 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T521 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E766 |
| 复核命令与证据 | `nrfjprog --ids` | ESP32 classic ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-009-C459 |

- 本页核对顺序：P0.05–P0.08（GPIOTE/普通 IO） → GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） → NRF_ERROR_INVALID_PARAM（pin/通道号越界） → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-api-peripheral-rtos）。
- 本页唯一编号：R06-009-cross-api-peripheral-rtos-6105；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）（本页 R06-009-cross-api-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.11（按钮/普通 IO 常用） | TIMER_BITMODE | k_thread_stack_space_get() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `nrfjprog --recover` | R06-009-cross-api-peripheral-rtos-S1-2702 |
| 快照 2（RTOS 内核与并发） | P0.13–P0.16（LED/按键/DK 外设） | TIMER_PRESCALER | irq_connect_static() / IRQ_CONNECT() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `nrfutil device list` | R06-009-cross-api-peripheral-rtos-S2-3429 |
| 快照 3（RTOS 内核与并发） | P0.17–P0.20（P0.18 RESET 复用） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | device_is_ready() / wdt_setup() / wdt_feed() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t run` | R06-009-cross-api-peripheral-rtos-S3-9019 |
| 快照 4（RTOS 内核与并发） | P0.22–P0.27（SPI/I2C/TWIM 常用） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | nrfx_ppi_channel_alloc() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west debug` | R06-009-cross-api-peripheral-rtos-S4-3680 |
| 快照 5（RTOS 内核与并发） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_thread_create() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `west build -t ram_report` | R06-009-cross-api-peripheral-rtos-S5-4454 |
| 快照 6（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER0–4 与 RTC0–2 时基/比较通道 | K_THREAD_DEFINE() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t rom_report` | R06-009-cross-api-peripheral-rtos-S6-5751 |
| 快照 7（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_sem_give() / k_sem_take() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west --version` | R06-009-cross-api-peripheral-rtos-S7-9224 |
| 快照 8（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | TIMER_MODE | k_mutex_lock() / k_mutex_unlock() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -b nrf52840dk/nrf52840 -p` | R06-009-cross-api-peripheral-rtos-S8-3777 |
| 快照 9（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | TIMER_BITMODE | k_msgq_put() / k_msgq_get() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west build -t menuconfig` | R06-009-cross-api-peripheral-rtos-S9-4591 |
| 快照 10（RTOS 内核与并发） | P0.02（AIN0，SAADC 输入） | TIMER_PRESCALER | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west flash --runner nrfjprog` | R06-009-cross-api-peripheral-rtos-S10-5531 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-262 PRIO=13 STACK=1659 QUEUE=29 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V509 |
| V2 | `TASK=ctrl-372 PRIO=8 STACK=4325 QUEUE=27 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V857 |
| V3 | `TASK=ctrl-427 PRIO=18 STACK=4223 QUEUE=20 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V536 |
| V4 | `TASK=ctrl-877 PRIO=16 STACK=2928 QUEUE=13 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V183 |
| V5 | `TASK=ctrl-875 PRIO=9 STACK=2207 QUEUE=21 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V007 |
| V6 | `TASK=ctrl-748 PRIO=12 STACK=1525 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V487 |
| V7 | `TASK=ctrl-351 PRIO=10 STACK=691 QUEUE=29 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V825 |
| V8 | `TASK=ctrl-569 PRIO=8 STACK=4057 QUEUE=22 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V322 |
| V9 | `TASK=ctrl-687 PRIO=18 STACK=2120 QUEUE=16 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V420 |
| V10 | `TASK=ctrl-517 PRIO=1 STACK=1782 QUEUE=19 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V194 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-009-cross-api-peripheral-rtos）：适用 ESP32 classic ↔ nRF52，主题「任务栈大小与高水位线」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-cross-api-periph-010.md)
- [上一轮同类速查表 R05](./r05-cross-api-periph-009.md)
