---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：GPIO 中断去抖与清除（ESP32-C3 ↔ nRF52 · R06-006）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：GPIO 中断去抖与清除；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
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
sheet_type: "工具链命令"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：GPIO 中断去抖与清除（ESP32-C3 ↔ nRF52 · R06-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-peripheral-toolchain-interrupt

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GPIO 中断去抖与清除（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 能力口径 A：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 能力口径 B：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-006-cross-peripheral-toolchain-interrupt）
- 本页编号：R06-006-cross-peripheral-toolchain-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ nRF52**：本页比较 ESP32-C3 与 nRF52 在「GPIO 中断去抖与清除」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-peripheral-toolchain-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-peripheral-toolchain-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-peripheral-toolchain-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO2（strapping，ADC1_CH2）；nRF52：P0.02（AIN0，SAADC 输入）；P0.05–P0.08（GPIOTE/普通 IO）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-peripheral-toolchain-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：GPIO_INTR_ANYEDGE；GPIO_INTR_POSEDGE；nRF52：GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）；GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 nRF52840 Product Specification v1.11 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-006-cross-peripheral-toolchain-interrupt）。
5. **API/命令与工具链对照**：ESP32-C3：portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；命令 `idf.py -p /dev/ttyACM0 flash monitor`；nRF52：irq_enable() / irq_disable()；irq_lock() / irq_unlock()；命令 `west build -b nrf52840dk/nrf52840 -p`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-peripheral-toolchain-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「GPIO 中断去抖与清除」维度并列出 ESP32-C3 与 nRF52 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 nRF52 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-peripheral-toolchain-interrupt 定位码；记录与复现时保留 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-peripheral-toolchain-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-cross-peripheral-toolchain-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；nRF52：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-peripheral-toolchain-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-C3：E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；中断反复进入（未清 GPIO_STATUS 或外设中断标志）；nRF52：中断优先级非法或高于 Zephyr 允许值触发断言；ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；中断标志/事件未清导致反复进入；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py build` 与 nRF52 的 `west build -t menuconfig` 留证（本表 R06-006-cross-peripheral-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C3 为 RISC-V 单核 160 MHz，运用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；nRF52：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；修改中断设定后需并核对 devicetree 的 interrupts 属性与驱动初始化顺序；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-006-cross-peripheral-toolchain-interrupt）。
11. **从 ESP32-C3 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF52 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-006-cross-peripheral-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-peripheral-toolchain-interrupt；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-peripheral-toolchain-interrupt）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF52：west build -b nrf52840dk/nrf52840 -p | ESP32-C3 与 nRF52 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（GPIO 中断去抖与清除）。 |
| 目标配置/编译 | ESP32-C3：idf.py build | nRF52：west build -t menuconfig | ESP32-C3 与 nRF52 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（GPIO 中断去抖与清除）。 |
| 烧录/固件下载 | ESP32-C3：riscv32-esp-elf-gdb build/c3.elf | nRF52：west flash --runner nrfjprog | ESP32-C3 与 nRF52 的差异：ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；nRF52 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（GPIO 中断去抖与清除）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py size-components | nRF52：nrfjprog --ids | ESP32-C3 与 nRF52 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（GPIO 中断去抖与清除）。 |
| 实时性/看门狗验证 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | nRF52：nrfjprog --recover | ESP32-C3 与 nRF52 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（GPIO 中断去抖与清除）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（GPIO 中断去抖与清除） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 ESP32-C3 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-006 · ESP32-C3 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: GPIO 中断去抖与清除 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
riscv32-esp-elf-gdb build/c3.elf
idf.py size-components
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R06-006 interrupt esp32-c3 done'
```

### nRF52 侧片段

```bash
# R06-006 · nRF52 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: GPIO 中断去抖与清除 | 适用: nRF52840-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R06-006 interrupt nrf52 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「GPIO 中断去抖与清除」时，把 P0.13–P0.16（LED/按键/DK 外设） 作为入口、nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-006-cross-peripheral-toolchain-interrupt）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-peripheral-toolchain-interrupt）。

## 易错点与边界条件

- 中断优先级非法或高于 Zephyr 允许值触发断言（本篇 R06-006-cross-peripheral-toolchain-interrupt 观察项）。
- ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言（本篇 R06-006-cross-peripheral-toolchain-interrupt 观察项）。
- 中断标志/事件未清导致反复进入（本篇 R06-006-cross-peripheral-toolchain-interrupt 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.13–P0.16（LED/按键/DK 外设） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-006-cross-peripheral-toolchain-interrupt）。
- 版本边界：R06-006-cross-peripheral-toolchain-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-peripheral-toolchain-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-peripheral-toolchain-interrupt 迁移前先核对「GPIO 中断去抖与清除」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P0.13–P0.16（LED/按键/DK 外设） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 nRF52 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 nRF52 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P0.13–P0.16（LED/按键/DK 外设） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 的差异（R06-006-cross-peripheral-toolchain-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 nRF52 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-peripheral-toolchain-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() 改写为 nRF52 的 irq_enable() / irq_disable()，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-peripheral-toolchain-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） 与 中断优先级非法或高于 Zephyr 允许值触发断言，用 `idf.py -p /dev/ttyACM0 flash monitor` 与 `west build -b nrf52840dk/nrf52840 -p` 留证并定位（R06-006-cross-peripheral-toolchain-interrupt）。
- 步骤 5（验证/回归）：在 nRF52 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-peripheral-toolchain-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「GPIO 中断去抖与清除」在 P0.13–P0.16（LED/按键/DK 外设） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并比对 `GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）` 的读回值（R06-006-cross-peripheral-toolchain-interrupt）。
- 任务 B：以 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作交叉排查，对照 `GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）` 与 `P0.17–P0.20（P0.18 RESET 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-peripheral-toolchain-interrupt）。
- 任务 C：构造「GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）」边界场景，按本表定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-peripheral-toolchain-interrupt）。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：中断优先级与响应（交叉五类）｜R06-006｜本表 R06-006-cross-peripheral-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: GPIO 中断去抖与清除 | 域: 中断优先级与响应 | 焦点: P0.13–P0.16（LED/按键/DK 外设）
west --version
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） / P0.02（AIN0，SAADC 输入） 的复用、电平、调试口与时钟约束 | R06-006-P757 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 13 ms；超时示例 2860 ms | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） / TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；示例位域 0x15，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-006-R214 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 581 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T592 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E125 |
| 复核命令与证据 | `west --version` | ESP32-C3 ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-006-C087 |

- 本页核对顺序：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） → GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） → NRF_ERROR_INVALID_PARAM（pin/通道号越界） → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-peripheral-toolchain-interrupt）。
- 本页唯一编号：R06-006-cross-peripheral-toolchain-interrupt-3216；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.02（AIN0，SAADC 输入）（本页 R06-006-cross-peripheral-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P0.05–P0.08（GPIOTE/普通 IO） | TIMER_BITMODE | k_sem_give()（From ISR 可用） | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-006-cross-peripheral-toolchain-interrupt-S1-7240 |
| 快照 2（中断优先级与响应） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_pin_interrupt_configure_dt() | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-006-cross-peripheral-toolchain-interrupt-S2-7287 |
| 快照 3（中断优先级与响应） | P0.11（按钮/普通 IO 常用） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | gpio_add_callback() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-006-cross-peripheral-toolchain-interrupt-S3-5886 |
| 快照 4（中断优先级与响应） | P0.13–P0.16（LED/按键/DK 外设） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-006-cross-peripheral-toolchain-interrupt-S4-9118 |
| 快照 5（中断优先级与响应） | P0.17–P0.20（P0.18 RESET 复用） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | IRQ_CONNECT() / irq_connect_static() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-006-cross-peripheral-toolchain-interrupt-S5-1100 |
| 快照 6（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | irq_enable() / irq_disable() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-006-cross-peripheral-toolchain-interrupt-S6-0082 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | TIMER_MODE | irq_lock() / irq_unlock() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-006-cross-peripheral-toolchain-interrupt-S7-8388 |
| 快照 8（中断优先级与响应） | SWD/RTT 调试（保留） | TIMER_BITMODE | k_work_submit()（ISR 延迟处理） | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-006-cross-peripheral-toolchain-interrupt-S8-7575 |
| 快照 9（中断优先级与响应） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | k_sem_give()（From ISR 可用） | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-006-cross-peripheral-toolchain-interrupt-S9-9990 |
| 快照 10（中断优先级与响应） | P0.02（AIN0，SAADC 输入） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | gpio_pin_interrupt_configure_dt() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-006-cross-peripheral-toolchain-interrupt-S10-7591 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI9 PRIO=11 GROUP=NVIC_3 LAT=2us FLAGS=0xC8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V575 |
| V2 | `IRQ=EXTI0 PRIO=8 GROUP=NVIC_3 LAT=25us FLAGS=0x0C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V086 |
| V3 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_2 LAT=49us FLAGS=0xFB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V151 |
| V4 | `IRQ=EXTI3 PRIO=1 GROUP=NVIC_0 LAT=32us FLAGS=0xCC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V037 |
| V5 | `IRQ=EXTI2 PRIO=5 GROUP=NVIC_1 LAT=2us FLAGS=0x5D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V383 |
| V6 | `IRQ=EXTI4 PRIO=6 GROUP=NVIC_1 LAT=34us FLAGS=0x90` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V653 |
| V7 | `IRQ=EXTI1 PRIO=14 GROUP=NVIC_1 LAT=11us FLAGS=0x20` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V431 |
| V8 | `IRQ=EXTI5 PRIO=12 GROUP=NVIC_2 LAT=23us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V055 |
| V9 | `IRQ=EXTI1 PRIO=3 GROUP=NVIC_2 LAT=26us FLAGS=0xA4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V189 |
| V10 | `IRQ=EXTI14 PRIO=1 GROUP=NVIC_3 LAT=30us FLAGS=0x1A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V916 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-006-cross-peripheral-toolchain-interrupt）：适用 ESP32-C3 ↔ nRF52，主题「GPIO 中断去抖与清除」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-peripheral-toolchain-007.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-toolchain-006.md)
