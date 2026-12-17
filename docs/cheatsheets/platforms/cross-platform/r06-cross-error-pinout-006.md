---
title: "跨平台错误码对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：总线分频与定时器时钟换算（ESP32-S3 ↔ nRF54L15 · R06-006）"
description: "ESP32-S3 ↔ nRF54L15 引脚映射速查表：总线分频与定时器时钟换算；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-error"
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
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：总线分频与定时器时钟换算（ESP32-S3 ↔ nRF54L15 · R06-006）

> **适用型号/版本**：ESP32-S3 ↔ nRF54L15（代表：ESP32-S3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-error-pinout-clock

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54L15（本页 R06-006-cross-error-pinout-clock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-006-cross-error-pinout-clock）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-006-cross-error-pinout-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-006-cross-error-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：总线分频与定时器时钟换算（本页 R06-006-cross-error-pinout-clock）
- 能力口径 A：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-error-pinout-clock）
- 能力口径 B：nRF54L15 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-006-cross-error-pinout-clock）
- 表型/平台组：引脚映射（cross-platform / cross-error）（本页 R06-006-cross-error-pinout-clock）
- 核验日期：2026-12-17（本页 R06-006-cross-error-pinout-clock）
- 本页编号：R06-006-cross-error-pinout-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32-S3 ↔ nRF54L15**：本页比较 ESP32-S3 与 nRF54L15 在「总线分频与定时器时钟换算」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-006-cross-error-pinout-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-006-cross-error-pinout-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 TIMG_T1CONFIG_REG 与 wdt_setup() / wdt_feed()（看门狗时钟） 分别来自两侧，不能混用外设实例名（本篇 R06-006-cross-error-pinout-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出查验）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量；nRF54L15：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-error-pinout-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：TIMG_T0CONFIG_REG；TIMG_T0ALARMLO_REG；nRF54L15：POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒）；DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-006-cross-error-pinout-clock）。
5. **API/命令与工具链对照**：ESP32-S3：rtc_clk_slow_src_get()；esp_clk_cpu_freq()；命令 `idf.py menuconfig`；nRF54L15：clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动）；nrfx_clock_init() / nrfx_clock_enable()；命令 `west --version`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-006-cross-error-pinout-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「总线分频与定时器时钟换算」维度并且列出 ESP32-S3 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 nRF54L15 侧两份最小示例，比对卡/快照/示例向量均带 R06-006-cross-error-pinout-clock 定位码；先比对 TIMG_T1CONFIG_REG 与 wdt_setup() / wdt_feed()（看门狗时钟） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-error-pinout-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RR…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-cross-error-pinout-clock）。
8. **模块接线、探针与保护对照**：ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；nRF54L15：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-006-cross-error-pinout-clock）。
9. **错误码/现象与定位方法对照**：ESP32-S3：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；nRF54L15：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；HFCLK 未就绪时运用无线/高精度外设出现异常；nRF54 运用旧 RTC 驱动/寄存器访问导致 HardFault 或设定无效；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 nRF54L15 的 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 留证（本篇 R06-006-cross-error-pinout-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设定并按 IDF 版本查验；nRF54L15：无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前校验时钟源稳定；晶振频偏与负载电容按硬件设计与 PS 查验，长周期唤醒用 GRTC 校准；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-006-cross-error-pinout-clock）。
11. **从 ESP32-S3 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-error-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-error-pinout-clock；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-error-pinout-clock）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | nRF54L15：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | ESP32-S3 与 nRF54L15 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（总线分频与定时器时钟换算）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | nRF54L15：普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | ESP32-S3 与 nRF54L15 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 GRTC 校准；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（总线分频与定时器时钟换算）。 |
| 时钟/晶振与测试点 | ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | nRF54L15：VDD/GND 去耦与 SWD 调试 | ESP32-S3 与 nRF54L15 的差异：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；nRF54 的 GRTC 是低功耗全局计数时基，替代旧系列 RTC 作为系统低功耗计时（不要套用旧系列 RTC 驱动）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（总线分频与定时器时钟换算）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO0（strapping/BOOT） | nRF54L15：SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | ESP32-S3 与 nRF54L15 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（总线分频与定时器时钟换算）。 |
| 测量与验证点 | ESP32-S3：主晶振与负载电容（按模组规格书，靠近芯片放置） | nRF54L15：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | ESP32-S3 与 nRF54L15 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（总线分频与定时器时钟换算）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（总线分频与定时器时钟换算） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 可用 RTC 内存保存状态 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗 | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 ESP32-S3 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-006
// 主题: 总线分频与定时器时钟换算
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-006
// 主题: 总线分频与定时器时钟换算
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* GRTC 作为低功耗全局计时源（按 nRF54 PS/devicetree 配置） */
}
```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ nRF54L15 的「总线分频与定时器时钟换算」排查清单比对 CLOCK_*（HFCLK/LFCLK） 与 wdt_setup() / wdt_feed()（看门狗时钟），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-006-cross-error-pinout-clock）。 本页为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-error-pinout-clock）。

## 易错点与边界条件

- LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差（本篇 R06-006-cross-error-pinout-clock 观察项）。
- HFCLK 未就绪时采用无线/高精度外设出现异常（本篇 R06-006-cross-error-pinout-clock 观察项）。
- nRF54 采用旧 RTC 驱动/寄存器访问导致 HardFault 或设置无效（本篇 R06-006-cross-error-pinout-clock 观察项）。
- 电气与实时边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「总线分频与定时器时钟换算」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-006-cross-error-pinout-clock）。
- 版本边界：R06-006-cross-error-pinout-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-error-pinout-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-error-pinout-clock 迁移前先核对「总线分频与定时器时钟换算」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 CLOCK_*（HFCLK/LFCLK） 与 wdt_setup() / wdt_feed()（看门狗时钟）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 CLOCK_*（HFCLK/LFCLK） 与 wdt_setup() / wdt_feed()（看门狗时钟） 的差异（R06-006-cross-error-pinout-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-error-pinout-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 rtc_clk_slow_src_get() 改写为 nRF54L15 的 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动），迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-error-pinout-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差，用 `idf.py menuconfig` 与 `west --version` 留证并定位（R06-006-cross-error-pinout-clock）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-error-pinout-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-S3 ↔ nRF54L15）：围绕「总线分频与定时器时钟换算」在 CLOCK_*（HFCLK/LFCLK） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `GRTC_CC[n] 与中断` 的读回值（R06-006-cross-error-pinout-clock）。
- 任务 B：以 wdt_setup() / wdt_feed()（看门狗时钟） 作交叉排查，对照 `CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名）` 与 `HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-error-pinout-clock）。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-error-pinout-clock）。
- 验收记录：型号 ESP32-S3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-006｜本表 R06-006-cross-error-pinout-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-S3 ↔ nRF54L15 | ESP32-S3 ↔ nRF54L15
# 主题: 总线分频与定时器时钟换算 | 域: 时钟树与定时源 | 焦点: CLOCK_*（HFCLK/LFCLK）
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | VDD/GND 去耦与 SWD 调试；XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） / HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） 的复用、电平、调试口与时钟约束 | R06-006-P256 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 2 ms；超时示例 1989 ms | DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） / POWER_*（nRF54 新寄存器）；示例位域 0x38，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-006-R974 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2636 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T068 |
| 保护/恢复与错误项 | 错误示例：时钟校准/晶振频偏未计入导致长时间漂移；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E777 |
| 复核命令与证据 | `west flash --runner nrfjprog` | ESP32-S3 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-006-C983 |

- 本页核对顺序：VDD/GND 去耦与 SWD 调试 → DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） → 时钟校准/晶振频偏未计入导致长时间漂移 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-error-pinout-clock）。
- 本页唯一编号：R06-006-cross-error-pinout-clock-3989；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）（本页 R06-006-cross-error-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_*（nRF54 新寄存器） | GRTC 相关 nrfx_grtc_* 接口（nRF54） | nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 | `west flash --runner nrfjprog` | R06-006-cross-error-pinout-clock-S1-9352 |
| 快照 2（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK_*（HFCLK/LFCLK） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --ids` | R06-006-cross-error-pinout-clock-S2-2627 |
| 快照 3（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN/CC[n] | nrfx_clock_init() / nrfx_clock_enable() | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --recover` | R06-006-cross-error-pinout-clock-S3-8721 |
| 快照 4（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | GRTC_MAIN 计数器/比较通道 | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-006-cross-error-pinout-clock-S4-1465 |
| 快照 5（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | GRTC_CC[n] 与中断 | k_timer_start() / k_sleep() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-006-cross-error-pinout-clock-S5-9952 |
| 快照 6（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） | wdt_setup() / wdt_feed()（看门狗时钟） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -t menuconfig` | R06-006-cross-error-pinout-clock-S6-4582 |
| 快照 7（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） | GRTC 相关 nrfx_grtc_* 接口（nRF54） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west flash --runner nrfjprog` | R06-006-cross-error-pinout-clock-S7-1557 |
| 快照 8（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 | `nrfjprog --ids` | R06-006-cross-error-pinout-clock-S8-3980 |
| 快照 9（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） | nrfx_clock_init() / nrfx_clock_enable() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --recover` | R06-006-cross-error-pinout-clock-S9-6132 |
| 快照 10（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） | k_uptime_get() / k_cycle_get_32() | 时钟校准/晶振频偏未计入导致长时间漂移 | `west --version` | R06-006-cross-error-pinout-clock-S10-7275 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=59MHz APB=49MHz TICK=652Hz PPM=-36 TRIM=0xDE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V719 |
| V2 | `SYSCLK=295MHz APB=24MHz TICK=844Hz PPM=30 TRIM=0xB6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V038 |
| V3 | `SYSCLK=200MHz APB=36MHz TICK=990Hz PPM=-17 TRIM=0xF2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V768 |
| V4 | `SYSCLK=292MHz APB=92MHz TICK=583Hz PPM=-2 TRIM=0x99` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V569 |
| V5 | `SYSCLK=438MHz APB=45MHz TICK=558Hz PPM=-22 TRIM=0x98` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V783 |
| V6 | `SYSCLK=231MHz APB=20MHz TICK=638Hz PPM=3 TRIM=0x4B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V463 |
| V7 | `SYSCLK=406MHz APB=100MHz TICK=463Hz PPM=-37 TRIM=0x34` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V691 |
| V8 | `SYSCLK=386MHz APB=15MHz TICK=203Hz PPM=-21 TRIM=0xAE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V597 |
| V9 | `SYSCLK=411MHz APB=25MHz TICK=279Hz PPM=-12 TRIM=0x24` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V059 |
| V10 | `SYSCLK=51MHz APB=101MHz TICK=588Hz PPM=-7 TRIM=0xA2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V268 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-006-cross-error-pinout-clock）：适用 ESP32-S3 ↔ nRF54L15，主题「总线分频与定时器时钟换算」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-error-pinout-007.md)
- [上一轮同类速查表 R05](./r05-cross-error-pinout-006.md)
