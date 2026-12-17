---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：事件组与多任务同步（ESP32-C3 ↔ nRF52 · R06-006）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：事件组与多任务同步；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF52 (nRF52840-DK) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：事件组与多任务同步（ESP32-C3 ↔ nRF52 · R06-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-pin-toolchain-rtos

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52（本页 R06-006-cross-pin-toolchain-rtos）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-006-cross-pin-toolchain-rtos）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-006-cross-pin-toolchain-rtos）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-006-cross-pin-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：事件组与多任务同步（本页 R06-006-cross-pin-toolchain-rtos）
- 能力口径 A：ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-pin-toolchain-rtos）
- 能力口径 B：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-006-cross-pin-toolchain-rtos）
- 表型/平台组：工具链命令（cross-platform / cross-pin）（本页 R06-006-cross-pin-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-006-cross-pin-toolchain-rtos）
- 本页编号：R06-006-cross-pin-toolchain-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-C3 ↔ nRF52**：本页比较 ESP32-C3 与 nRF52 在「事件组与多任务同步」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-pin-toolchain-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-pin-toolchain-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO_PINn_REG（中断使能/状态） 与 device_is_ready() / wdt_setup() / wdt_feed() 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-pin-toolchain-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）；P0.26/P0.27（TWIM0 SDA/SCL 常用）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-006-cross-pin-toolchain-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；nRF52：TIMER_PRESCALER；Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 nRF52840 Product Specification v1.11 和两侧 SDK 头文件查验复位值与保留位（本表 R06-006-cross-pin-toolchain-rtos）。
5. **API/命令与工具链对照**：ESP32-C3：portYIELD_FROM_ISR()；xPortGetCoreID()；命令 `esptool.py --chip esp32c3 chip_id`；nRF52：k_sleep() / k_msleep()；k_thread_stack_space_get()；命令 `west flash --runner nrfjprog`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-pin-toolchain-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「事件组与多任务同步」维度并且列出 ESP32-C3 与 nRF52 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 nRF52 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-pin-toolchain-rtos 定位码；写代码前先锁定 GPIO_PINn_REG（中断使能/状态） 与 device_is_ready() / wdt_setup() / wdt_feed() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-pin-toolchain-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-006-cross-pin-toolchain-rtos）。
8. **模块接线、探针与保护对照**：ESP32-C3：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；nRF52：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-pin-toolchain-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-C3：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；nRF52：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `esptool.py --chip esp32c3 read_mac` 与 nRF52 的 `nrfjprog --ids` 留证（本表 R06-006-cross-pin-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 比对；nRF52：GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 比对）），PPI 可在 CPU 睡眠时连接事件与任务；线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-006-cross-pin-toolchain-rtos）。
11. **从 ESP32-C3 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF52 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-pin-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-cross-pin-toolchain-rtos；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-006-cross-pin-toolchain-rtos）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 chip_id | nRF52：west flash --runner nrfjprog | ESP32-C3 与 nRF52 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 核对）），PPI 可在 CPU 睡眠时连接事件与任务；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（事件组与多任务同步）。 |
| 目标配置/编译 | ESP32-C3：esptool.py --chip esp32c3 read_mac | nRF52：nrfjprog --ids | ESP32-C3 与 nRF52 的差异：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对；线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（事件组与多任务同步）。 |
| 烧录/固件下载 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | nRF52：nrfjprog --recover | ESP32-C3 与 nRF52 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（事件组与多任务同步）。 |
| 调试/日志/寄存器 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | nRF52：nrfutil device list | ESP32-C3 与 nRF52 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（事件组与多任务同步）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py size | nRF52：west build -t run | ESP32-C3 与 nRF52 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 核对）），PPI 可在 CPU 睡眠时连接事件与任务；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（事件组与多任务同步）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（事件组与多任务同步） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 ESP32-C3 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-006 · ESP32-C3 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 事件组与多任务同步 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify R06-006 rtos esp32-c3 done'
```

### nRF52 侧片段

```bash
# R06-006 · nRF52 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 事件组与多任务同步 | 适用: nRF52840-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west build -t run
west debug
echo 'verify R06-006 rtos nrf52 done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF52 的「事件组与多任务同步」，先在实板或仿真中测试 P0.05–P0.08（GPIOTE/普通 IO），再对照 device_is_ready() / wdt_setup() / wdt_feed() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-006-cross-pin-toolchain-rtos）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-pin-toolchain-rtos）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-006-cross-pin-toolchain-rtos 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-006-cross-pin-toolchain-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）（本表 R06-006-cross-pin-toolchain-rtos 观察项）。
- 复现边界：R06-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-006-cross-pin-toolchain-rtos）。
- 版本边界：R06-006-cross-pin-toolchain-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-pin-toolchain-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-pin-toolchain-rtos 迁移前先核对「事件组与多任务同步」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P0.05–P0.08（GPIOTE/普通 IO） 与 device_is_ready() / wdt_setup() / wdt_feed()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 nRF52 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 nRF52 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P0.05–P0.08（GPIOTE/普通 IO） 与 device_is_ready() / wdt_setup() / wdt_feed() 的差异（R06-006-cross-pin-toolchain-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 nRF52 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-pin-toolchain-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 portYIELD_FROM_ISR() 改写为 nRF52 的 k_sleep() / k_msleep()，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-pin-toolchain-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界），用 `esptool.py --chip esp32c3 chip_id` 与 `west flash --runner nrfjprog` 留证并定位（R06-006-cross-pin-toolchain-rtos）。
- 步骤 5（验证/回归）：在 nRF52 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-pin-toolchain-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「事件组与多任务同步」在 P0.05–P0.08（GPIOTE/普通 IO） 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并查验 `TIMER_BITMODE` 的读回值（R06-006-cross-pin-toolchain-rtos）。
- 任务 B：以 device_is_ready() / wdt_setup() / wdt_feed() 作交叉核对，对照 `TIMER_PRESCALER` 与 `P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-pin-toolchain-rtos）。
- 任务 C：构造「直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-pin-toolchain-rtos）。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本表 R06-006-cross-pin-toolchain-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 事件组与多任务同步 | 域: RTOS 内核与并发 | 焦点: P0.05–P0.08（GPIOTE/普通 IO）
nrfjprog --recover
nrfutil device list
west build -t run
west debug
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；P0.05–P0.08（GPIOTE/普通 IO） | TIMER_PRESCALER / P0.22–P0.27（SPI/I2C/TWIM 常用） 的复用、电平、调试口与时钟约束 | R06-006-P413 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 10 ms；超时示例 1493 ms | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） / TIMER_BITMODE；示例位域 0x4E，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-006-R906 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2650 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T836 |
| 保护/恢复与错误项 | 错误示例：中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E826 |
| 复核命令与证据 | `west debug` | ESP32-C3 ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-006-C670 |

- 本页核对顺序：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） → POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） → 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） → `west debug`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-pin-toolchain-rtos）。
- 本页唯一编号：R06-006-cross-pin-toolchain-rtos-6962；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.22–P0.27（SPI/I2C/TWIM 常用）（本页 R06-006-cross-pin-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.05–P0.08（GPIOTE/普通 IO） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_work_submit() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `west build -t ram_report` | R06-006-cross-pin-toolchain-rtos-S1-9147 |
| 快照 2（RTOS 内核与并发） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t rom_report` | R06-006-cross-pin-toolchain-rtos-S2-0627 |
| 快照 3（RTOS 内核与并发） | P0.11（按钮/普通 IO 常用） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_thread_stack_space_get() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west --version` | R06-006-cross-pin-toolchain-rtos-S3-6591 |
| 快照 4（RTOS 内核与并发） | P0.13–P0.16（LED/按键/DK 外设） | TIMER0–4 与 RTC0–2 时基/比较通道 | irq_connect_static() / IRQ_CONNECT() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -b nrf52840dk/nrf52840 -p` | R06-006-cross-pin-toolchain-rtos-S4-4255 |
| 快照 5（RTOS 内核与并发） | P0.17–P0.20（P0.18 RESET 复用） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west build -t menuconfig` | R06-006-cross-pin-toolchain-rtos-S5-5908 |
| 快照 6（RTOS 内核与并发） | P0.22–P0.27（SPI/I2C/TWIM 常用） | TIMER_MODE | nrfx_ppi_channel_alloc() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west flash --runner nrfjprog` | R06-006-cross-pin-toolchain-rtos-S6-2752 |
| 快照 7（RTOS 内核与并发） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | TIMER_BITMODE | k_thread_create() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `nrfjprog --ids` | R06-006-cross-pin-toolchain-rtos-S7-4535 |
| 快照 8（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER_PRESCALER | K_THREAD_DEFINE() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `nrfjprog --recover` | R06-006-cross-pin-toolchain-rtos-S8-8130 |
| 快照 9（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_sem_give() / k_sem_take() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `nrfutil device list` | R06-006-cross-pin-toolchain-rtos-S9-9332 |
| 快照 10（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_mutex_lock() / k_mutex_unlock() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t run` | R06-006-cross-pin-toolchain-rtos-S10-0490 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-556 PRIO=6 STACK=2473 QUEUE=17 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V960 |
| V2 | `TASK=ctrl-985 PRIO=6 STACK=1587 QUEUE=16 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V065 |
| V3 | `TASK=ctrl-625 PRIO=16 STACK=3646 QUEUE=18 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V482 |
| V4 | `TASK=ctrl-535 PRIO=15 STACK=2672 QUEUE=13 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V109 |
| V5 | `TASK=ctrl-234 PRIO=17 STACK=803 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V492 |
| V6 | `TASK=ctrl-476 PRIO=12 STACK=3013 QUEUE=16 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V875 |
| V7 | `TASK=ctrl-111 PRIO=14 STACK=2596 QUEUE=9 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V354 |
| V8 | `TASK=ctrl-733 PRIO=5 STACK=3705 QUEUE=29 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V663 |
| V9 | `TASK=ctrl-684 PRIO=18 STACK=1295 QUEUE=16 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V849 |
| V10 | `TASK=ctrl-437 PRIO=8 STACK=3494 QUEUE=10 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V593 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-006-cross-pin-toolchain-rtos）：适用 ESP32-C3 ↔ nRF52，主题「事件组与多任务同步」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-pin-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-cross-pin-toolchain-006.md)
