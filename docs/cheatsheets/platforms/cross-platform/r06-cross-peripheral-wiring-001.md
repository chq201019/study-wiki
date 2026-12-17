---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：多速内部时钟源（按型号）（ESP32 classic ↔ nRF52 · R06-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：多速内部时钟源（按型号）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：多速内部时钟源（按型号）（ESP32 classic ↔ nRF52 · R06-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-peripheral-wiring-clock

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52（本页 R06-001-cross-peripheral-wiring-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-001-cross-peripheral-wiring-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-001-cross-peripheral-wiring-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-001-cross-peripheral-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：多速内部时钟源（按型号）（本页 R06-001-cross-peripheral-wiring-clock）
- 能力口径 A：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-peripheral-wiring-clock）
- 能力口径 B：nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-001-cross-peripheral-wiring-clock）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R06-001-cross-peripheral-wiring-clock）
- 核验日期：2026-12-17（本页 R06-001-cross-peripheral-wiring-clock）
- 本页编号：R06-001-cross-peripheral-wiring-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32 classic ↔ nRF52**：本页比较 ESP32 classic 与 nRF52 在「多速内部时钟源（按型号）」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-001-cross-peripheral-wiring-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-001-cross-peripheral-wiring-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO0（strapping/BOOT，上拉） 与 wdt_setup() / wdt_feed()（看门狗时钟） 分别来自两侧，不能混用外设实例名（本表 R06-001-cross-peripheral-wiring-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）；主晶振与负载电容（按模组规格书，靠近芯片放置）；nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；SWDIO/SWCLK（调试专用，固定引脚）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-cross-peripheral-wiring-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：TIMG_T0ALARMLO_REG；TIMG_T0ALARMHI_REG；nRF52：POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持）；RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 nRF52840 Product Specification v1.11 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-001-cross-peripheral-wiring-clock）。
5. **API/命令与工具链对照**：ESP32 classic：rtc_clk_slow_src_get()；esp_clk_cpu_freq()；命令 `idf.py menuconfig`；nRF52：nrfx_clock_init() / nrfx_clock_enable()；k_uptime_get() / k_cycle_get_32()；命令 `west build -b nrf52840dk/nrf52840 -p`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-001-cross-peripheral-wiring-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「多速内部时钟源（按型号）」维度并列出 ESP32 classic 与 nRF52 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 nRF52 侧两份最小示例，比对卡/快照/示例向量均带 R06-001-cross-peripheral-wiring-clock 定位码；设置前核对 GPIO0（strapping/BOOT，上拉） 与 wdt_setup() / wdt_feed()（看门狗时钟） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-001-cross-peripheral-wiring-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-cross-peripheral-wiring-clock）。
8. **模块接线、探针与保护对照**：ESP32 classic：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；nRF52：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-cross-peripheral-wiring-clock）。
9. **错误码/现象与定位方法对照**：ESP32 classic：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；nRF52：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；HFCLK 未就绪时运用无线/高精度外设出现异常；RTC/TIMER 预分频或位宽设定错误导致定时周期偏差；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 nRF52 的 `west build -t menuconfig` 留证（本篇 R06-001-cross-peripheral-wiring-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本复核；ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；nRF52：晶振频偏与负载电容按硬件设计与 PS 复核，长周期唤醒用 RTC 校准；nRF52 的 RTC 采用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 采用 HFCLK 分频；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-cross-peripheral-wiring-clock）。
11. **从 ESP32 classic 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF52 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-cross-peripheral-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-cross-peripheral-wiring-clock；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-cross-peripheral-wiring-clock）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | ESP32 classic 与 nRF52 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（多速内部时钟源（按型号））。 |
| 中断/GPIO 测试点 | ESP32 classic：主晶振与负载电容（按模组规格书，靠近芯片放置） | nRF52：SWDIO/SWCLK（调试专用，固定引脚） | ESP32 classic 与 nRF52 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；nRF52 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（多速内部时钟源（按型号））。 |
| 时钟/复位/供电 | ESP32 classic：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | nRF52：SWDIO/SWCLK（调试，固定引脚） | ESP32 classic 与 nRF52 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（多速内部时钟源（按型号））。 |
| 逻辑分析仪/示波器 | ESP32 classic：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | nRF52：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | ESP32 classic 与 nRF52 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（多速内部时钟源（按型号））。 |
| 测量与验证点 | ESP32 classic：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | nRF52：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | ESP32 classic 与 nRF52 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（多速内部时钟源（按型号））。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（多速内部时钟源（按型号）） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 ESP32 classic 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-001
// 主题: 多速内部时钟源（按型号）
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
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-001
// 主题: 多速内部时钟源（按型号）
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

围绕 ESP32 classic ↔ nRF52 的「多速内部时钟源（按型号）」，先在实板或仿真中测试 CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试），再对照 wdt_setup() / wdt_feed()（看门狗时钟） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-001-cross-peripheral-wiring-clock）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-peripheral-wiring-clock）。

## 易错点与边界条件

- LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差（本表 R06-001-cross-peripheral-wiring-clock 观察项）。
- HFCLK 未就绪时采用无线/高精度外设出现异常（本篇 R06-001-cross-peripheral-wiring-clock 观察项）。
- RTC/TIMER 预分频或位宽设置错误导致定时周期偏差（本篇 R06-001-cross-peripheral-wiring-clock 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-001-cross-peripheral-wiring-clock）。
- 版本边界：R06-001-cross-peripheral-wiring-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-peripheral-wiring-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-peripheral-wiring-clock 迁移前先核对「多速内部时钟源（按型号）」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） 与 wdt_setup() / wdt_feed()（看门狗时钟）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 nRF52 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 nRF52 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） 与 wdt_setup() / wdt_feed()（看门狗时钟） 的差异（R06-001-cross-peripheral-wiring-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 nRF52 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-peripheral-wiring-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 rtc_clk_slow_src_get() 改写为 nRF52 的 nrfx_clock_init() / nrfx_clock_enable()，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-peripheral-wiring-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差，用 `idf.py menuconfig` 与 `west build -b nrf52840dk/nrf52840 -p` 留证并定位（R06-001-cross-peripheral-wiring-clock）。
- 步骤 5（验证/回归）：在 nRF52 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-peripheral-wiring-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「多速内部时钟源（按型号）」在 CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）` 的读回值（R06-001-cross-peripheral-wiring-clock）。
- 任务 B：以 wdt_setup() / wdt_feed()（看门狗时钟） 作交叉查验，对照 `CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）` 与 `普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-peripheral-wiring-clock）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-peripheral-wiring-clock）。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-cross-peripheral-wiring-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: 多速内部时钟源（按型号） | 域: 时钟树与定时源 | 焦点: CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） / P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的复用、电平、调试口与时钟约束 | R06-001-P389 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 17 ms；超时示例 1457 ms | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） / POWER_RESET；示例位域 0x21，按 ESP32 Technical Reference Manual v5.3 读回 | R06-001-R513 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1509 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T243 |
| 保护/恢复与错误项 | 错误示例：时钟校准/晶振频偏未计入导致长时间漂移；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E745 |
| 复核命令与证据 | `nrfjprog --ids` | ESP32 classic ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-001-C862 |

- 本页核对顺序：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） → RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） → 时钟校准/晶振频偏未计入导致长时间漂移 → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-peripheral-wiring-clock）。
- 本页唯一编号：R06-001-cross-peripheral-wiring-clock-8101；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）（本页 R06-001-cross-peripheral-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | POWER_RESET | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `nrfjprog --ids` | R06-001-cross-peripheral-wiring-clock-S1-9797 |
| 快照 2（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | POWER_RAMON/RAMOFF | nrfx_clock_init() / nrfx_clock_enable() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --recover` | R06-001-cross-peripheral-wiring-clock-S2-5474 |
| 快照 3（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | TIMER_MODE | k_uptime_get() / k_cycle_get_32() | 时钟校准/晶振频偏未计入导致长时间漂移 | `west --version` | R06-001-cross-peripheral-wiring-clock-S3-5340 |
| 快照 4（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | TIMER_BITMODE | k_timer_start() / k_sleep() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -b nrf52840dk/nrf52840 -p` | R06-001-cross-peripheral-wiring-clock-S4-0047 |
| 快照 5（时钟树与定时源） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | wdt_setup() / wdt_feed()（看门狗时钟） | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t menuconfig` | R06-001-cross-peripheral-wiring-clock-S5-3110 |
| 快照 6（时钟树与定时源） | SWDIO/SWCLK（调试专用，固定引脚） | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | nrfx_timer_init() / nrfx_rtc_init()（nRF52） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west flash --runner nrfjprog` | R06-001-cross-peripheral-wiring-clock-S6-2872 |
| 快照 7（时钟树与定时源） | SWDIO/SWCLK（调试，固定引脚） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `nrfjprog --ids` | R06-001-cross-peripheral-wiring-clock-S7-3422 |
| 快照 8（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | nrfx_clock_init() / nrfx_clock_enable() | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `nrfjprog --recover` | R06-001-cross-peripheral-wiring-clock-S8-3836 |
| 快照 9（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） | k_uptime_get() / k_cycle_get_32() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west --version` | R06-001-cross-peripheral-wiring-clock-S9-0388 |
| 快照 10（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_SYSTEMOFF | k_timer_start() / k_sleep() | 时钟校准/晶振频偏未计入导致长时间漂移 | `west build -b nrf52840dk/nrf52840 -p` | R06-001-cross-peripheral-wiring-clock-S10-2850 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=389MHz APB=93MHz TICK=634Hz PPM=28 TRIM=0x5E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V478 |
| V2 | `SYSCLK=389MHz APB=96MHz TICK=888Hz PPM=-23 TRIM=0xF9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V026 |
| V3 | `SYSCLK=282MHz APB=80MHz TICK=697Hz PPM=-12 TRIM=0x91` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V222 |
| V4 | `SYSCLK=436MHz APB=69MHz TICK=888Hz PPM=34 TRIM=0x27` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V628 |
| V5 | `SYSCLK=145MHz APB=80MHz TICK=994Hz PPM=34 TRIM=0xC4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V319 |
| V6 | `SYSCLK=236MHz APB=96MHz TICK=374Hz PPM=39 TRIM=0xB3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V600 |
| V7 | `SYSCLK=442MHz APB=16MHz TICK=379Hz PPM=-33 TRIM=0x2A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V482 |
| V8 | `SYSCLK=122MHz APB=21MHz TICK=247Hz PPM=18 TRIM=0x1F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V748 |
| V9 | `SYSCLK=127MHz APB=69MHz TICK=758Hz PPM=-19 TRIM=0xD6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V257 |
| V10 | `SYSCLK=295MHz APB=40MHz TICK=261Hz PPM=29 TRIM=0x90` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V420 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-001-cross-peripheral-wiring-clock）：适用 ESP32 classic ↔ nRF52，主题「多速内部时钟源（按型号）」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-peripheral-wiring-002.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-wiring-001.md)
