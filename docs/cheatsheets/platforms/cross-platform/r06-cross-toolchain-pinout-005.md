---
title: "跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：多速内部时钟源（按型号）（ESP32-S3 ↔ RP2350 · R06-005）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：多速内部时钟源（按型号）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：多速内部时钟源（按型号）（ESP32-S3 ↔ RP2350 · R06-005）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-toolchain-pinout-clock

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350（本页 R06-005-cross-toolchain-pinout-clock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-005-cross-toolchain-pinout-clock）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-005-cross-toolchain-pinout-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-005-cross-toolchain-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：多速内部时钟源（按型号）（本页 R06-005-cross-toolchain-pinout-clock）
- 能力口径 A：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-toolchain-pinout-clock）
- 能力口径 B：RP2350 的 时钟树与定时源 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-005-cross-toolchain-pinout-clock）
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）（本页 R06-005-cross-toolchain-pinout-clock）
- 核验日期：2026-12-17（本页 R06-005-cross-toolchain-pinout-clock）
- 本页编号：R06-005-cross-toolchain-pinout-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-S3 ↔ RP2350**：本页比较 ESP32-S3 与 RP2350 在「多速内部时钟源（按型号）」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-005-cross-toolchain-pinout-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-005-cross-toolchain-pinout-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需比对相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 主晶振与负载电容（按模组规格书，靠近芯片放置） 与 sleep_run_from_xosc() 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-toolchain-pinout-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO0（strapping/BOOT）；主晶振与负载电容（按模组规格书，靠近芯片放置）；RP2350：GPIO2/GPIO3（I2C1/UART0）；GPIO4/GPIO5（I2C0）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-005-cross-toolchain-pinout-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：TIMG_T0ALARMLO_REG；TIMG_T0ALARMHI_REG；RP2350：CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频）；CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-005-cross-toolchain-pinout-clock）。
5. **API/命令与工具链对照**：ESP32-S3：esp_sleep_enable_timer_wakeup()；esp_rtc_get_time_us()；命令 `idf.py -p /dev/ttyACM0 flash monitor`；RP2350：clock_get_hz()；clock_gpio_init()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-toolchain-pinout-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「多速内部时钟源（按型号）」维度并且列出 ESP32-S3 与 RP2350 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 RP2350 侧两份最小示例，比对卡/快照/示例向量均带 R06-005-cross-toolchain-pinout-clock 定位码；设置前排查 主晶振与负载电容（按模组规格书，靠近芯片放置） 与 sleep_run_from_xosc() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-toolchain-pinout-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式采用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-005-cross-toolchain-pinout-clock）。
8. **模块接线、探针与保护对照**：ESP32-S3：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；RP2350：RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-toolchain-pinout-clock）。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；RP2350：RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容异常）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py build` 与 RP2350 的 `ninja -C build` 留证（本篇 R06-005-cross-toolchain-pinout-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本复核；ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；RP2350：Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；RP2350 默认运行在片内 ROSC/PLL 设置（150 MHz（默认来自 12 MHz XOSC + PLL）），可提升/降低 clk_sys 并采用 clk_gpout 输出到 GPIO 供示波器实测；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-cross-toolchain-pinout-clock）。
11. **从 ESP32-S3 迁到 RP2350 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2350 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-005-cross-toolchain-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-toolchain-pinout-clock；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-005-cross-toolchain-pinout-clock）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：GPIO0（strapping/BOOT） | RP2350：GPIO2/GPIO3（I2C1/UART0） | ESP32-S3 与 RP2350 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多速内部时钟源（按型号））。 |
| 中断/GPIO 输入与复用 | ESP32-S3：主晶振与负载电容（按模组规格书，靠近芯片放置） | RP2350：GPIO4/GPIO5（I2C0） | ESP32-S3 与 RP2350 的差异：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；RP2350 默认运行在片内 ROSC/PLL 配置（150 MHz（默认来自 12 MHz XOSC + PLL）），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多速内部时钟源（按型号））。 |
| 时钟/晶振与测试点 | ESP32-S3：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RP2350：GPIO6–GPIO9（SPI0） | ESP32-S3 与 RP2350 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；修改系统时钟后必须同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多速内部时钟源（按型号））。 |
| 供电/电平/去耦 | ESP32-S3：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | ESP32-S3 与 RP2350 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；XOSC 起振失败会阻塞时钟初始化，需检查晶振与负载电容；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多速内部时钟源（按型号））。 |
| 测量与验证点 | ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | RP2350：XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | ESP32-S3 与 RP2350 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（多速内部时钟源（按型号））。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（多速内部时钟源（按型号）） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ULP-RISC-V 协处理器可在低功耗域运行 | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 ESP32-S3 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-005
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-005
// 主题: 多速内部时钟源（按型号）
#include "pico/stdlib.h"
#include "hardware/clocks.h"
void r06_clock_init(void) {
    bool ok = set_sys_clock_khz(150000, true);
    (void)ok;
    uint32_t sys_hz = clock_get_hz(clk_sys);
    (void)sys_hz;
}
```

## 使用与核验建议

本表面向 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「多速内部时钟源（按型号）」场景，先锁定焦点接口 GPIO0/GPIO1（UART0/I2C0 复用） 与 sleep_run_from_xosc()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-005-cross-toolchain-pinout-clock）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-cross-toolchain-pinout-clock）。

## 易错点与边界条件

- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本篇 R06-005-cross-toolchain-pinout-clock 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表 R06-005-cross-toolchain-pinout-clock 观察项）。
- XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容故障）（本篇 R06-005-cross-toolchain-pinout-clock 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO0/GPIO1（UART0/I2C0 复用） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-005-cross-toolchain-pinout-clock）。
- 版本边界：R06-005-cross-toolchain-pinout-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-toolchain-pinout-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-toolchain-pinout-clock 迁移前先核对「多速内部时钟源（按型号）」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO0/GPIO1（UART0/I2C0 复用） 与 sleep_run_from_xosc()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 RP2350 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 RP2350 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO0/GPIO1（UART0/I2C0 复用） 与 sleep_run_from_xosc() 的差异（R06-005-cross-toolchain-pinout-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 RP2350 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-toolchain-pinout-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_sleep_enable_timer_wakeup() 改写为 RP2350 的 clock_get_hz()，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-toolchain-pinout-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避），用 `idf.py -p /dev/ttyACM0 flash monitor` 与 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证并定位（R06-005-cross-toolchain-pinout-clock）。
- 步骤 5（验证/回归）：在 RP2350 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-toolchain-pinout-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「多速内部时钟源（按型号）」在 GPIO0/GPIO1（UART0/I2C0 复用） 上搭建最小复验，记录 `picotool reboot -u` 的输出，并查验 `CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能）` 的读回值（R06-005-cross-toolchain-pinout-clock）。
- 任务 B：以 sleep_run_from_xosc() 作交叉排查，对照 `CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频）` 与 `GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-toolchain-pinout-clock）。
- 任务 C：构造「clock_gpio_init 设定到非支持 GPIO 导致无输出」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-toolchain-pinout-clock）。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-005｜本表 R06-005-cross-toolchain-pinout-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: 多速内部时钟源（按型号） | 域: 时钟树与定时源 | 焦点: GPIO0/GPIO1（UART0/I2C0 复用）
picotool load -x build/blink.uf2
picotool reboot -u
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO4/GPIO5（I2C0）；GPIO10–GPIO13（SPI1/HSTX 复用） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） / GPIO2/GPIO3（I2C1/UART0） 的复用、电平、调试口与时钟约束 | R06-005-P318 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 10 ms；超时示例 1740 ms | POWMAN_* 控制/状态寄存器（按 TRM） / CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能）；示例位域 0x1E，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-005-R460 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1747 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T646 |
| 保护/恢复与错误项 | 错误示例：clk_peri 频率变化导致 UART 波特率/SPI 时钟错误；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E104 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | ESP32-S3 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-005-C855 |

- 本页核对顺序：GPIO4/GPIO5（I2C0） → POWMAN_* 控制/状态寄存器（按 TRM） → clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-toolchain-pinout-clock）。
- 本页唯一编号：R06-005-cross-toolchain-pinout-clock-5674；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO2/GPIO3（I2C1/UART0）（本页 R06-005-cross-toolchain-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO0/GPIO1（UART0/I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | set_sys_clock_khz() / set_sys_clock_pll() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `picotool reboot -u` | R06-005-cross-toolchain-pinout-clock-S1-6032 |
| 快照 2（时钟树与定时源） | GPIO2/GPIO3（I2C1/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | clock_get_hz() | 时钟切换时未等待目标时钟稳定导致外设异常 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-cross-toolchain-pinout-clock-S2-6434 |
| 快照 3（时钟树与定时源） | GPIO4/GPIO5（I2C0） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | clock_gpio_init() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `ninja -C build` | R06-005-cross-toolchain-pinout-clock-S3-2996 |
| 快照 4（时钟树与定时源） | GPIO6–GPIO9（SPI0） | RESETS->RESET / RESET_DONE（外设复位控制） | sleep_run_from_xosc() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `picotool info -a build/blink.uf2` | R06-005-cross-toolchain-pinout-clock-S4-5819 |
| 快照 5（时钟树与定时源） | GPIO10–GPIO13（SPI1/HSTX 复用） | POWMAN_* 控制/状态寄存器（按 TRM） | sleep_goto_dormant_until_pin() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `picotool load -x build/blink.uf2` | R06-005-cross-toolchain-pinout-clock-S5-0974 |
| 快照 6（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | powman_set_power_mode() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `picotool reboot -u` | R06-005-cross-toolchain-pinout-clock-S6-3590 |
| 快照 7（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | set_sys_clock_khz() / set_sys_clock_pll() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-cross-toolchain-pinout-clock-S7-5601 |
| 快照 8（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | clock_get_hz() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `ninja -C build` | R06-005-cross-toolchain-pinout-clock-S8-4092 |
| 快照 9（时钟树与定时源） | GPIO0/GPIO1（UART0/I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | clock_gpio_init() | 时钟切换时未等待目标时钟稳定导致外设异常 | `picotool info -a build/blink.uf2` | R06-005-cross-toolchain-pinout-clock-S9-8441 |
| 快照 10（时钟树与定时源） | GPIO2/GPIO3（I2C1/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | sleep_run_from_xosc() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `picotool load -x build/blink.uf2` | R06-005-cross-toolchain-pinout-clock-S10-3775 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=349MHz APB=67MHz TICK=174Hz PPM=-26 TRIM=0xFD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V522 |
| V2 | `SYSCLK=73MHz APB=86MHz TICK=894Hz PPM=38 TRIM=0x20` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V695 |
| V3 | `SYSCLK=122MHz APB=86MHz TICK=958Hz PPM=-8 TRIM=0x27` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V234 |
| V4 | `SYSCLK=142MHz APB=60MHz TICK=932Hz PPM=35 TRIM=0x8E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V335 |
| V5 | `SYSCLK=206MHz APB=34MHz TICK=595Hz PPM=-3 TRIM=0x8B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V688 |
| V6 | `SYSCLK=80MHz APB=57MHz TICK=217Hz PPM=-3 TRIM=0xD5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V551 |
| V7 | `SYSCLK=443MHz APB=39MHz TICK=657Hz PPM=-3 TRIM=0x7C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V485 |
| V8 | `SYSCLK=165MHz APB=29MHz TICK=697Hz PPM=30 TRIM=0x4D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V167 |
| V9 | `SYSCLK=405MHz APB=69MHz TICK=190Hz PPM=-34 TRIM=0xDC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V767 |
| V10 | `SYSCLK=245MHz APB=12MHz TICK=606Hz PPM=20 TRIM=0xC5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V185 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-005-cross-toolchain-pinout-clock）：适用 ESP32-S3 ↔ RP2350，主题「多速内部时钟源（按型号）」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-toolchain-pinout-006.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-pinout-005.md)
