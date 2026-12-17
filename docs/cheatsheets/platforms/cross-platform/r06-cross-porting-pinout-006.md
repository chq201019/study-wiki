---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：看门狗独立时钟偏差（ESP32-S3 ↔ nRF52 · R06-006）"
description: "ESP32-S3 ↔ nRF52 引脚映射速查表：看门狗独立时钟偏差；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF52 (nRF52840-DK) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：看门狗独立时钟偏差（ESP32-S3 ↔ nRF52 · R06-006）

> **适用型号/版本**：ESP32-S3 ↔ nRF52（代表：ESP32-S3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-porting-pinout-clock

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF52（本页 R06-006-cross-porting-pinout-clock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-006-cross-porting-pinout-clock）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-006-cross-porting-pinout-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-006-cross-porting-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：看门狗独立时钟偏差（本页 R06-006-cross-porting-pinout-clock）
- 能力口径 A：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-porting-pinout-clock）
- 能力口径 B：nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-006-cross-porting-pinout-clock）
- 表型/平台组：引脚映射（cross-platform / cross-porting）（本页 R06-006-cross-porting-pinout-clock）
- 核验日期：2026-12-17（本页 R06-006-cross-porting-pinout-clock）
- 本页编号：R06-006-cross-porting-pinout-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32-S3 ↔ nRF52**：本页比较 ESP32-S3 与 nRF52 在「看门狗独立时钟偏差」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-porting-pinout-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-porting-pinout-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 TIMG_T1CONFIG_REG 与 k_uptime_get() / k_cycle_get_32() 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-porting-pinout-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出查验）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量；nRF52：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-006-cross-porting-pinout-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：RTC_CNTL_STATE0_REG；RTC_CNTL_WAKEUP_STATE_REG；nRF52：CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试）；POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 nRF52840 Product Specification v1.11 和两侧 SDK 头文件复核复位值与保留位（本表 R06-006-cross-porting-pinout-clock）。
5. **API/命令与工具链对照**：ESP32-S3：esp_sleep_enable_timer_wakeup()；esp_rtc_get_time_us()；命令 `idf.py menuconfig`；nRF52：clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动）；nrfx_clock_init() / nrfx_clock_enable()；命令 `west --version`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-porting-pinout-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「看门狗独立时钟偏差」维度并且列出 ESP32-S3 与 nRF52 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 nRF52 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-porting-pinout-clock 定位码；先查验 TIMG_T1CONFIG_REG 与 k_uptime_get() / k_cycle_get_32() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-porting-pinout-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-cross-porting-pinout-clock）。
8. **模块接线、探针与保护对照**：ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；nRF52：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-006-cross-porting-pinout-clock）。
9. **错误码/现象与定位方法对照**：ESP32-S3：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；nRF52：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；时钟校准/晶振频偏未计入导致长时间漂移；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 nRF52 的 `west build -b nrf52840dk/nrf52840 -p` 留证（本篇 R06-006-cross-porting-pinout-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本复核；nRF52：无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前校验时钟源稳定；晶振频偏与负载电容按硬件设计与 PS 复核，长周期唤醒用 RTC 校准；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-006-cross-porting-pinout-clock）。
11. **从 ESP32-S3 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF52 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-porting-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-porting-pinout-clock；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-porting-pinout-clock）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | nRF52：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | ESP32-S3 与 nRF52 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（看门狗独立时钟偏差）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | nRF52：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | ESP32-S3 与 nRF52 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（看门狗独立时钟偏差）。 |
| 时钟/晶振与测试点 | ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | nRF52：普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | ESP32-S3 与 nRF52 的差异：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；nRF52 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（看门狗独立时钟偏差）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO0（strapping/BOOT） | nRF52：VDD/GND 去耦与 SWD 调试 | ESP32-S3 与 nRF52 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（看门狗独立时钟偏差）。 |
| 测量与验证点 | ESP32-S3：主晶振与负载电容（按模组规格书，靠近芯片放置） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | ESP32-S3 与 nRF52 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（看门狗独立时钟偏差）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（看门狗独立时钟偏差） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 可用 RTC 内存保存状态 | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 ESP32-S3 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-006
// 主题: 看门狗独立时钟偏差
#include "esp_timer.h"
#include "driver/gptimer.h"
static bool on_alarm(gptimer_handle_t t, const gptimer_alarm_event_data_t *e, void *ctx) {
    (void)t; (void)e; (void)ctx;
    return false;
}
void r06_clock_init(void) {
    gptimer_handle_t t = NULL;
    gptimer_config_t cfg = { .clk_src = GPTIMER_CLK_SRC_DEFAULT,
        .direction = GPTIMER_COUNT_UP, .resolution_hz = 1000000 };
    gptimer_new_timer(&cfg, &t);
    gptimer_alarm_config_t al = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    gptimer_event_callbacks_t cbs = { .on_alarm = on_alarm };
    gptimer_register_event_callbacks(t, &cbs, NULL);
    gptimer_set_alarm_action(t, &al);
    gptimer_start(t);
    (void)esp_clk_cpu_freq();
    (void)esp_clk_apb_freq();
}
```

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-006
// 主题: 看门狗独立时钟偏差
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF52 PS 配置） */
}
```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ nRF52 的「看门狗独立时钟偏差」核对清单比对 CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） 与 k_uptime_get() / k_cycle_get_32()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-006-cross-porting-pinout-clock）。 本页为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-porting-pinout-clock）。

## 易错点与边界条件

- 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）（本表 R06-006-cross-porting-pinout-clock 观察项）。
- 时钟校准/晶振频偏未计入导致长时间漂移（本表 R06-006-cross-porting-pinout-clock 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本篇 R06-006-cross-porting-pinout-clock 观察项）。
- 设置边界：CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） 与 k_uptime_get() / k_cycle_get_32() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-006-cross-porting-pinout-clock）。
- 版本边界：R06-006-cross-porting-pinout-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-cross-porting-pinout-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-porting-pinout-clock 迁移前先核对「看门狗独立时钟偏差」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） 与 k_uptime_get() / k_cycle_get_32()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 nRF52 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 nRF52 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） 与 k_uptime_get() / k_cycle_get_32() 的差异（R06-006-cross-porting-pinout-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 nRF52 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-porting-pinout-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_sleep_enable_timer_wakeup() 改写为 nRF52 的 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动），迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-porting-pinout-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空），用 `idf.py menuconfig` 与 `west --version` 留证并定位（R06-006-cross-porting-pinout-clock）。
- 步骤 5（验证/回归）：在 nRF52 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-porting-pinout-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-S3 ↔ nRF52）：围绕「看门狗独立时钟偏差」在 CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并复核 `TIMER_BITMODE` 的读回值（R06-006-cross-porting-pinout-clock）。
- 任务 B：以 k_uptime_get() / k_cycle_get_32() 作交叉查验，对照 `CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）` 与 `SWDIO/SWCLK（调试专用，固定引脚）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-porting-pinout-clock）。
- 任务 C：构造「RTC/TIMER 预分频或位宽设置错误导致定时周期偏差」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-porting-pinout-clock）。
- 验收记录：型号 ESP32-S3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-006｜本篇 R06-006-cross-porting-pinout-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-S3 ↔ nRF52 | ESP32-S3 ↔ nRF52
# 主题: 看门狗独立时钟偏差 | 域: 时钟树与定时源 | 焦点: CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | VDD/GND 去耦与 SWD 调试；SWDIO/SWCLK（调试专用，固定引脚） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） / XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） 的复用、电平、调试口与时钟约束 | R06-006-P115 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 8 ms；超时示例 1377 ms | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） / POWER_SYSTEMOFF；示例位域 0x4B，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-006-R703 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 428 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T858 |
| 保护/恢复与错误项 | 错误示例：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E199 |
| 复核命令与证据 | `west flash --runner nrfjprog` | ESP32-S3 ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-006-C853 |

- 本页核对顺序：VDD/GND 去耦与 SWD 调试 → POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） → LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-porting-pinout-clock）。
- 本页唯一编号：R06-006-cross-porting-pinout-clock-3707；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）（本页 R06-006-cross-porting-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | POWER_SYSTEMOFF | nrfx_timer_init() / nrfx_rtc_init()（nRF52） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west flash --runner nrfjprog` | R06-006-cross-porting-pinout-clock-S1-3768 |
| 快照 2（时钟树与定时源） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | POWER_RESET | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `nrfjprog --ids` | R06-006-cross-porting-pinout-clock-S2-5974 |
| 快照 3（时钟树与定时源） | SWDIO/SWCLK（调试专用，固定引脚） | POWER_RAMON/RAMOFF | nrfx_clock_init() / nrfx_clock_enable() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `nrfjprog --recover` | R06-006-cross-porting-pinout-clock-S3-7794 |
| 快照 4（时钟树与定时源） | SWDIO/SWCLK（调试，固定引脚） | TIMER_MODE | k_uptime_get() / k_cycle_get_32() | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west --version` | R06-006-cross-porting-pinout-clock-S4-1629 |
| 快照 5（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | TIMER_BITMODE | k_timer_start() / k_sleep() | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west build -b nrf52840dk/nrf52840 -p` | R06-006-cross-porting-pinout-clock-S5-9450 |
| 快照 6（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | wdt_setup() / wdt_feed()（看门狗时钟） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west build -t menuconfig` | R06-006-cross-porting-pinout-clock-S6-6822 |
| 快照 7（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | nrfx_timer_init() / nrfx_rtc_init()（nRF52） | 时钟校准/晶振频偏未计入导致长时间漂移 | `west flash --runner nrfjprog` | R06-006-cross-porting-pinout-clock-S7-4357 |
| 快照 8（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `nrfjprog --ids` | R06-006-cross-porting-pinout-clock-S8-6173 |
| 快照 9（时钟树与定时源） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | nrfx_clock_init() / nrfx_clock_enable() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `nrfjprog --recover` | R06-006-cross-porting-pinout-clock-S9-6441 |
| 快照 10（时钟树与定时源） | SWDIO/SWCLK（调试专用，固定引脚） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） | k_uptime_get() / k_cycle_get_32() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west --version` | R06-006-cross-porting-pinout-clock-S10-9907 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=337MHz APB=35MHz TICK=260Hz PPM=-31 TRIM=0x57` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V622 |
| V2 | `SYSCLK=91MHz APB=82MHz TICK=429Hz PPM=-38 TRIM=0x55` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V359 |
| V3 | `SYSCLK=208MHz APB=71MHz TICK=542Hz PPM=1 TRIM=0x0C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V571 |
| V4 | `SYSCLK=377MHz APB=94MHz TICK=481Hz PPM=-3 TRIM=0xFE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V656 |
| V5 | `SYSCLK=290MHz APB=33MHz TICK=917Hz PPM=-35 TRIM=0x86` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V630 |
| V6 | `SYSCLK=329MHz APB=19MHz TICK=485Hz PPM=-16 TRIM=0x0C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V187 |
| V7 | `SYSCLK=165MHz APB=37MHz TICK=124Hz PPM=-15 TRIM=0x0E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V622 |
| V8 | `SYSCLK=133MHz APB=36MHz TICK=165Hz PPM=5 TRIM=0xB4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V525 |
| V9 | `SYSCLK=72MHz APB=77MHz TICK=965Hz PPM=22 TRIM=0x67` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V588 |
| V10 | `SYSCLK=313MHz APB=67MHz TICK=342Hz PPM=33 TRIM=0x3F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V200 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-006-cross-porting-pinout-clock）：适用 ESP32-S3 ↔ nRF52，主题「看门狗独立时钟偏差」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-porting-pinout-007.md)
- [上一轮同类速查表 R05](./r05-cross-porting-pinout-006.md)
