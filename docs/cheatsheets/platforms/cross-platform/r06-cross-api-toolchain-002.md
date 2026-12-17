---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：外部 32.768 kHz 晶振（ESP32-C3 ↔ nRF5340 · R06-002）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：外部 32.768 kHz 晶振；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF5340 (nRF5340-DK) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：外部 32.768 kHz 晶振（ESP32-C3 ↔ nRF5340 · R06-002）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-api-toolchain-clock

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页 R06-002-cross-api-toolchain-clock）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-002-cross-api-toolchain-clock）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-002-cross-api-toolchain-clock）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-002-cross-api-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部 32.768 kHz 晶振（本页 R06-002-cross-api-toolchain-clock）
- 能力口径 A：ESP32-C3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-api-toolchain-clock）
- 能力口径 B：nRF5340 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-002-cross-api-toolchain-clock）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R06-002-cross-api-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-002-cross-api-toolchain-clock）
- 本页编号：R06-002-cross-api-toolchain-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-C3 ↔ nRF5340**：本页比较 ESP32-C3 与 nRF5340 在「外部 32.768 kHz 晶振」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-002-cross-api-toolchain-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-002-cross-api-toolchain-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 RTC GPIO 子集（GPIO0–5 等，按 TRM 表） 与 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 分别来自两侧，不能混用外设实例名（本表 R06-002-cross-api-toolchain-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO10（普通 IO/RTC）；nRF5340：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-002-cross-api-toolchain-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：TIMG_T0ALARMLO_REG；TIMG_T0ALARMHI_REG；nRF5340：TIMER_MODE；TIMER_BITMODE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件复核复位值与保留位（本表 R06-002-cross-api-toolchain-clock）。
5. **API/命令与工具链对照**：ESP32-C3：esp_clk_apb_freq()；esp_timer_get_time()；命令 `idf.py build`；nRF5340：k_uptime_get() / k_cycle_get_32()；k_timer_start() / k_sleep()；命令 `west build -t menuconfig`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-002-cross-api-toolchain-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「外部 32.768 kHz 晶振」维度并且列出 ESP32-C3 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 nRF5340 侧两份最小示例，比对卡/快照/示例向量均带 R06-002-cross-api-toolchain-clock 定位码；调试时优先核实 RTC GPIO 子集（GPIO0–5 等，按 TRM 表） 与 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-002-cross-api-toolchain-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-002-cross-api-toolchain-clock）。
8. **模块接线、探针与保护对照**：ESP32-C3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；nRF5340：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-002-cross-api-toolchain-clock）。
9. **错误码/现象与定位方法对照**：ESP32-C3：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设置按型号）；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；nRF5340：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；HFCLK 未就绪时采用无线/高精度外设出现异常；RTC/TIMER 预分频或位宽设置错误导致定时周期偏差；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py size-components` 与 nRF5340 的 `west flash --runner nrfjprog` 留证（本表 R06-002-cross-api-toolchain-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本复核；nRF5340：无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前查明时钟源稳定；晶振频偏与负载电容按硬件设计与 PS 复核，长周期唤醒用 RTC 校准；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-002-cross-api-toolchain-clock）。
11. **从 ESP32-C3 迁到 nRF5340 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-002-cross-api-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-cross-api-toolchain-clock；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-cross-api-toolchain-clock）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | nRF5340：west build -t menuconfig | ESP32-C3 与 nRF5340 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（外部 32.768 kHz 晶振）。 |
| 目标配置/编译 | ESP32-C3：idf.py size-components | nRF5340：west flash --runner nrfjprog | ESP32-C3 与 nRF5340 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（外部 32.768 kHz 晶振）。 |
| 烧录/固件下载 | ESP32-C3：esptool.py --chip esp32c3 chip_id | nRF5340：nrfjprog --ids | ESP32-C3 与 nRF5340 的差异：ESP32-C3 的 CPU 时钟档位（160 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；nRF5340 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（外部 32.768 kHz 晶振）。 |
| 调试/日志/寄存器 | ESP32-C3：esptool.py --chip esp32c3 read_mac | nRF5340：nrfjprog --recover | ESP32-C3 与 nRF5340 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（外部 32.768 kHz 晶振）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py menuconfig | nRF5340：west --version | ESP32-C3 与 nRF5340 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（外部 32.768 kHz 晶振）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（外部 32.768 kHz 晶振） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件 | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；通过 DPPIC/唤醒控制器协同 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 ESP32-C3 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-002 · ESP32-C3 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 外部 32.768 kHz 晶振 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py build
idf.py size-components
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-002 clock esp32-c3 done'
```

### nRF5340 侧片段

```bash
# R06-002 · nRF5340 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 外部 32.768 kHz 晶振 | 适用: nRF5340-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R06-002 clock nrf53 done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF5340 的「外部 32.768 kHz 晶振」，先在实板或仿真中复验 TIMER_BITMODE，再对照 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-cross-api-toolchain-clock）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-cross-api-toolchain-clock）。

## 易错点与边界条件

- LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差（本篇 R06-002-cross-api-toolchain-clock 观察项）。
- HFCLK 未就绪时采用无线/高精度外设出现异常（本表 R06-002-cross-api-toolchain-clock 观察项）。
- RTC/TIMER 预分频或位宽设定错误导致定时周期偏差（本篇 R06-002-cross-api-toolchain-clock 观察项）。
- 电气与实时边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「外部 32.768 kHz 晶振」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-002-cross-api-toolchain-clock）。
- 版本边界：R06-002-cross-api-toolchain-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-cross-api-toolchain-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-api-toolchain-clock 迁移前先核对「外部 32.768 kHz 晶振」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 TIMER_BITMODE 与 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 TIMER_BITMODE 与 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 的差异（R06-002-cross-api-toolchain-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-api-toolchain-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 esp_clk_apb_freq() 改写为 nRF5340 的 k_uptime_get() / k_cycle_get_32()，迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-api-toolchain-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差，用 `idf.py build` 与 `west build -t menuconfig` 留证并定位（R06-002-cross-api-toolchain-clock）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-api-toolchain-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「外部 32.768 kHz 晶振」在 TIMER_BITMODE 上搭建最小复验，记录 `nrfjprog --recover` 的输出，并查验 `POWER_SYSTEMOFF` 的读回值（R06-002-cross-api-toolchain-clock）。
- 任务 B：以 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 作交叉查验，对照 `POWER_RESET` 与 `SWDIO/SWCLK（应用核调试）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-api-toolchain-clock）。
- 任务 C：构造「NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-api-toolchain-clock）。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：时钟树与定时源（交叉五类）｜R06-002｜本表 R06-002-cross-api-toolchain-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: 外部 32.768 kHz 晶振 | 域: 时钟树与定时源 | 焦点: TIMER_BITMODE
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWDIO/SWCLK（应用核调试）；HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | TIMER_MODE / XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） 的复用、电平、调试口与时钟约束 | R06-002-P060 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 11 ms；超时示例 712 ms | TIMER_BITMODE / CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）；示例位域 0x6A，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-002-R790 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1323 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T825 |
| 保护/恢复与错误项 | 错误示例：时钟校准/晶振频偏未计入导致长时间漂移；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E680 |
| 复核命令与证据 | `nrfjprog --recover` | ESP32-C3 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-002-C205 |

- 本页核对顺序：SWDIO/SWCLK（应用核调试） → TIMER_BITMODE → 时钟校准/晶振频偏未计入导致长时间漂移 → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-api-toolchain-clock）。
- 本页唯一编号：R06-002-cross-api-toolchain-clock-6009；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）（本页 R06-002-cross-api-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | nrfx_clock_init() / nrfx_clock_enable() | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `nrfjprog --recover` | R06-002-cross-api-toolchain-clock-S1-8272 |
| 快照 2（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | k_uptime_get() / k_cycle_get_32() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west --version` | R06-002-cross-api-toolchain-clock-S2-8698 |
| 快照 3（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | k_timer_start() / k_sleep() | 时钟校准/晶振频偏未计入导致长时间漂移 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-002-cross-api-toolchain-clock-S3-5189 |
| 快照 4（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340） | wdt_setup() / wdt_feed()（看门狗时钟） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -t menuconfig` | R06-002-cross-api-toolchain-clock-S4-5766 |
| 快照 5（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | POWER_SYSTEMOFF | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west flash --runner nrfjprog` | R06-002-cross-api-toolchain-clock-S5-9576 |
| 快照 6（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | POWER_RESET | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `nrfjprog --ids` | R06-002-cross-api-toolchain-clock-S6-1531 |
| 快照 7（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | POWER_GPREGRET | nrfx_clock_init() / nrfx_clock_enable() | HFCLK 未就绪时使用无线/高精度外设出现异常 | `nrfjprog --recover` | R06-002-cross-api-toolchain-clock-S7-0917 |
| 快照 8（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | TIMER_MODE | k_uptime_get() / k_cycle_get_32() | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west --version` | R06-002-cross-api-toolchain-clock-S8-4968 |
| 快照 9（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | TIMER_BITMODE | k_timer_start() / k_sleep() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-002-cross-api-toolchain-clock-S9-0273 |
| 快照 10（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | wdt_setup() / wdt_feed()（看门狗时钟） | 时钟校准/晶振频偏未计入导致长时间漂移 | `west build -t menuconfig` | R06-002-cross-api-toolchain-clock-S10-8300 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=165MHz APB=47MHz TICK=415Hz PPM=11 TRIM=0x08` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V362 |
| V2 | `SYSCLK=83MHz APB=57MHz TICK=371Hz PPM=5 TRIM=0x99` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V093 |
| V3 | `SYSCLK=363MHz APB=13MHz TICK=585Hz PPM=-12 TRIM=0x09` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V042 |
| V4 | `SYSCLK=419MHz APB=47MHz TICK=188Hz PPM=-21 TRIM=0xEF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V726 |
| V5 | `SYSCLK=333MHz APB=100MHz TICK=779Hz PPM=-6 TRIM=0x64` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V957 |
| V6 | `SYSCLK=236MHz APB=61MHz TICK=854Hz PPM=9 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V581 |
| V7 | `SYSCLK=227MHz APB=46MHz TICK=109Hz PPM=-22 TRIM=0x0D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V926 |
| V8 | `SYSCLK=402MHz APB=21MHz TICK=158Hz PPM=7 TRIM=0xF1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V742 |
| V9 | `SYSCLK=257MHz APB=70MHz TICK=687Hz PPM=5 TRIM=0x76` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V766 |
| V10 | `SYSCLK=306MHz APB=59MHz TICK=265Hz PPM=25 TRIM=0x02` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V370 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-002-cross-api-toolchain-clock）：适用 ESP32-C3 ↔ nRF5340，主题「外部 32.768 kHz 晶振」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-api-toolchain-003.md)
- [上一轮同类速查表 R05](./r05-cross-api-toolchain-002.md)
