---
title: "跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：中断看门狗与关中断检测（ESP32-C3 ↔ nRF5340 · R06-003）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：中断看门狗与关中断检测；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：中断看门狗与关中断检测（ESP32-C3 ↔ nRF5340 · R06-003）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-error-toolchain-watchdog

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页 R06-003-cross-error-toolchain-watchdog）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-003-cross-error-toolchain-watchdog）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-003-cross-error-toolchain-watchdog）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-003-cross-error-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗与关中断检测（本页 R06-003-cross-error-toolchain-watchdog）
- 能力口径 A：ESP32-C3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-error-toolchain-watchdog）
- 能力口径 B：nRF5340 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-003-cross-error-toolchain-watchdog）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R06-003-cross-error-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-003-cross-error-toolchain-watchdog）
- 本页编号：R06-003-cross-error-toolchain-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32-C3 ↔ nRF5340**：本页比较 ESP32-C3 与 nRF5340 在「中断看门狗与关中断检测」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-cross-error-toolchain-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-cross-error-toolchain-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 复核）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 复核）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 EN（复位/芯片使能） 与 wdt_feed() 分别来自两侧，不能混用外设实例名（本表 R06-003-cross-error-toolchain-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO9（BOOT/strapping，I2C SCL 常用）；nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；P0.04–P0.07（普通 IO/DK LED 按键）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-error-toolchain-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；nRF5340：WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件复核复位值与保留位（本表 R06-003-cross-error-toolchain-watchdog）。
5. **API/命令与工具链对照**：ESP32-C3：esp_task_wdt_init()；esp_task_wdt_add()；命令 `idf.py menuconfig`；nRF5340：wdt_setup()；wdt_feed()；命令 `west --version`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-cross-error-toolchain-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「中断看门狗与关中断检测」维度并且列出 ESP32-C3 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 nRF5340 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-cross-error-toolchain-watchdog 定位码；记录与复现时保留 EN（复位/芯片使能） 与 wdt_feed() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-error-toolchain-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-003-cross-error-toolchain-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-C3：ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；nRF5340：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-error-toolchain-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-C3：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；nRF5340：看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；WDT 设置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；调试时看门狗复位（CONFIG 暂停调试位未设置）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 nRF5340 的 `west build -b nrf5340dk/nrf5340/cpuapp -p` 留证（本表 R06-003-cross-error-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；nRF5340：WDT 启动后通常不可软件停止（除非重新设定/复位），喂狗应核实关键任务与线程池仍存活；调试可设定暂停位，量产需复验不暂停场景；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-003-cross-error-toolchain-watchdog）。
11. **从 ESP32-C3 迁到 nRF5340 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-error-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-cross-error-toolchain-watchdog；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-cross-error-toolchain-watchdog）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py menuconfig | nRF5340：west --version | ESP32-C3 与 nRF5340 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断看门狗与关中断检测）。 |
| 目标配置/编译 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | ESP32-C3 与 nRF5340 的差异：ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；调试可配置暂停位，量产需验证不暂停场景；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断看门狗与关中断检测）。 |
| 烧录/固件下载 | ESP32-C3：idf.py build | nRF5340：west build -t menuconfig | ESP32-C3 与 nRF5340 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断看门狗与关中断检测）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py size-components | nRF5340：west flash --runner nrfjprog | ESP32-C3 与 nRF5340 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；nRF5340 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断看门狗与关中断检测）。 |
| 实时性/看门狗验证 | ESP32-C3：esptool.py --chip esp32c3 chip_id | nRF5340：nrfjprog --ids | ESP32-C3 与 nRF5340 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（中断看门狗与关中断检测）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（中断看门狗与关中断检测） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；网络核独立 NVIC | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、GPIO 唤醒 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 ESP32-C3 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-003 · ESP32-C3 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 中断看门狗与关中断检测 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
esptool.py --chip esp32c3 chip_id
riscv32-esp-elf-gdb build/app.elf
echo 'verify R06-003 watchdog esp32-c3 done'
```

### nRF5340 侧片段

```bash
# R06-003 · nRF5340 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 中断看门狗与关中断检测 | 适用: nRF5340-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-003 watchdog nrf53 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「中断看门狗与关中断检测」时，把 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 作为入口、wdt_feed() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-003-cross-error-toolchain-watchdog）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-cross-error-toolchain-watchdog）。

## 易错点与边界条件

- 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）（本表 R06-003-cross-error-toolchain-watchdog 观察项）。
- WDT 设定错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）（本表 R06-003-cross-error-toolchain-watchdog 观察项）。
- 调试时看门狗复位（CONFIG 暂停调试位未设置）（本表 R06-003-cross-error-toolchain-watchdog 观察项）。
- 电气与实时边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断看门狗与关中断检测」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-003-cross-error-toolchain-watchdog）。
- 版本边界：R06-003-cross-error-toolchain-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-cross-error-toolchain-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-error-toolchain-watchdog 迁移前先核对「中断看门狗与关中断检测」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 wdt_feed()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 wdt_feed() 的差异（R06-003-cross-error-toolchain-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-error-toolchain-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 esp_task_wdt_init() 改写为 nRF5340 的 wdt_setup()，迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-error-toolchain-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 与 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能），用 `idf.py menuconfig` 与 `west --version` 留证并定位（R06-003-cross-error-toolchain-watchdog）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-error-toolchain-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「中断看门狗与关中断检测」在 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 的读回值（R06-003-cross-error-toolchain-watchdog）。
- 任务 B：以 wdt_feed() 作交叉查验，对照 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 与 `RTT/SWD 调试（保留复位前日志）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-error-toolchain-watchdog）。
- 任务 C：构造「NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-error-toolchain-watchdog）。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-cross-error-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: 中断看门狗与关中断检测 | 域: 看门狗与复位安全 | 焦点: Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.04–P0.07（普通 IO/DK LED 按键）；P0.11–P0.16（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的复用、电平、调试口与时钟约束 | R06-003-P969 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 18 ms；超时示例 668 ms | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；示例位域 0x2A，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-003-R770 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 697 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T928 |
| 保护/恢复与错误项 | 错误示例：复位原因未清导致启动误判；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E856 |
| 复核命令与证据 | `west flash --runner nrfjprog` | ESP32-C3 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-003-C226 |

- 本页核对顺序：P0.04–P0.07（普通 IO/DK LED 按键） → WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） → 复位原因未清导致启动误判 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-error-toolchain-watchdog）。
- 本页唯一编号：R06-003-cross-error-toolchain-watchdog-9370；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）（本页 R06-003-cross-error-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west flash --runner nrfjprog` | R06-003-cross-error-toolchain-watchdog-S1-9334 |
| 快照 2（看门狗与复位安全） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `nrfjprog --ids` | R06-003-cross-error-toolchain-watchdog-S2-5451 |
| 快照 3（看门狗与复位安全） | P0.04–P0.07（普通 IO/DK LED 按键） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_disable() | 复位原因未清导致启动误判 | `nrfjprog --recover` | R06-003-cross-error-toolchain-watchdog-S3-1597 |
| 快照 4（看门狗与复位安全） | P0.09/P0.10（NFC 复用） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-003-cross-error-toolchain-watchdog-S4-0188 |
| 快照 5（看门狗与复位安全） | P0.11–P0.16（GPIOTE/普通 IO） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-003-cross-error-toolchain-watchdog-S5-3504 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west build -t menuconfig` | R06-003-cross-error-toolchain-watchdog-S6-2555 |
| 快照 7（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west flash --runner nrfjprog` | R06-003-cross-error-toolchain-watchdog-S7-3984 |
| 快照 8（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `nrfjprog --ids` | R06-003-cross-error-toolchain-watchdog-S8-9046 |
| 快照 9（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `nrfjprog --recover` | R06-003-cross-error-toolchain-watchdog-S9-5273 |
| 快照 10（看门狗与复位安全） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_disable() | 复位原因未清导致启动误判 | `west --version` | R06-003-cross-error-toolchain-watchdog-S10-4629 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1311ms PRESC=169 RELOAD=604 RST=0xF3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V738 |
| V2 | `WDT=IWDG-3 TIMEOUT=1861ms PRESC=68 RELOAD=3226 RST=0x2A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V090 |
| V3 | `WDT=IWDG-1 TIMEOUT=1604ms PRESC=222 RELOAD=2520 RST=0xE4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V059 |
| V4 | `WDT=IWDG-0 TIMEOUT=2226ms PRESC=240 RELOAD=3791 RST=0x08` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V467 |
| V5 | `WDT=IWDG-2 TIMEOUT=2520ms PRESC=223 RELOAD=902 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V383 |
| V6 | `WDT=IWDG-0 TIMEOUT=2791ms PRESC=206 RELOAD=2127 RST=0xD2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V593 |
| V7 | `WDT=IWDG-3 TIMEOUT=902ms PRESC=55 RELOAD=2801 RST=0x07` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V381 |
| V8 | `WDT=IWDG-2 TIMEOUT=127ms PRESC=173 RELOAD=296 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V385 |
| V9 | `WDT=IWDG-3 TIMEOUT=2801ms PRESC=76 RELOAD=844 RST=0x62` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V551 |
| V10 | `WDT=IWDG-1 TIMEOUT=2296ms PRESC=4 RELOAD=2289 RST=0x61` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V069 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-003-cross-error-toolchain-watchdog）：适用 ESP32-C3 ↔ nRF5340，主题「中断看门狗与关中断检测」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-error-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-cross-error-toolchain-003.md)
