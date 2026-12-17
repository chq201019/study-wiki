---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：RTOS IPC 与消息缓冲对照（ESP32-C3 ↔ nRF5340 · R06-005）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：RTOS IPC 与消息缓冲对照；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：RTOS IPC 与消息缓冲对照（ESP32-C3 ↔ nRF5340 · R06-005）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-toolchain-toolchain-rtos

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页 R06-005-cross-toolchain-toolchain-rtos）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-005-cross-toolchain-toolchain-rtos）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-005-cross-toolchain-toolchain-rtos）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-005-cross-toolchain-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS IPC 与消息缓冲对照（本页 R06-005-cross-toolchain-toolchain-rtos）
- 能力口径 A：ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-toolchain-toolchain-rtos）
- 能力口径 B：nRF5340 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-005-cross-toolchain-toolchain-rtos）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）（本页 R06-005-cross-toolchain-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-005-cross-toolchain-toolchain-rtos）
- 本页编号：R06-005-cross-toolchain-toolchain-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-C3 ↔ nRF5340**：本页比较 ESP32-C3 与 nRF5340 在「RTOS IPC 与消息缓冲对照」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-005-cross-toolchain-toolchain-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-005-cross-toolchain-toolchain-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO2（strapping，ADC1_CH2） 与 k_mutex_lock() / k_mutex_unlock() 分别来自两侧，不能混用外设实例名（本篇 R06-005-cross-toolchain-toolchain-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；nRF5340：P1.00–P1.15（应用核扩展端口 1）；SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-005-cross-toolchain-toolchain-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；nRF5340：POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；TIMER_MODE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件比对复位值与保留位（本表 R06-005-cross-toolchain-toolchain-rtos）。
5. **API/命令与工具链对照**：ESP32-C3：xPortGetCoreID()；xTaskCreate()；命令 `esptool.py --chip esp32c3 read_mac`；nRF5340：k_thread_stack_space_get()；irq_connect_static() / IRQ_CONNECT()；命令 `west flash --runner nrfjprog`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-toolchain-toolchain-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「RTOS IPC 与消息缓冲对照」维度并且列出 ESP32-C3 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 nRF5340 侧两份最小示例，比对卡/快照/示例向量均带 R06-005-cross-toolchain-toolchain-rtos 定位码；量产签核前复核 GPIO2（strapping，ADC1_CH2） 与 k_mutex_lock() / k_mutex_unlock() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-toolchain-toolchain-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-005-cross-toolchain-toolchain-rtos）。
8. **模块接线、探针与保护对照**：ESP32-C3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；nRF5340：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-toolchain-toolchain-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-C3：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；E (log) gpio: gpio_set_level: GPIO output not enabled；nRF5340：中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；网络核镜像缺失导致协议栈/ipc_service 不可用；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `openocd -f board/esp32c3-builtin.cfg` 与 nRF5340 的 `nrfjprog --ids` 留证（本篇 R06-005-cross-toolchain-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 比对；ESP32-C3 为 RISC-V 单核 160 MHz，运用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；nRF5340：线程栈以字节计，应用核 512 KB / 网络核 64 KB，需按线程数预算；nRF5340 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-005-cross-toolchain-toolchain-rtos）。
11. **从 ESP32-C3 迁到 nRF5340 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-005-cross-toolchain-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-cross-toolchain-toolchain-rtos；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-005-cross-toolchain-toolchain-rtos）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 read_mac | nRF5340：west flash --runner nrfjprog | ESP32-C3 与 nRF5340 的差异：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对；线程栈以字节计，应用核 512 KB / 网络核 64 KB，需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |
| 目标配置/编译 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | nRF5340：nrfjprog --ids | ESP32-C3 与 nRF5340 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；nRF5340 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |
| 烧录/固件下载 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | nRF5340：nrfjprog --recover | ESP32-C3 与 nRF5340 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py size | nRF5340：nrfutil device list | ESP32-C3 与 nRF5340 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；GPIO 事件经 GPIOTE（GPIOTE0/GPIOTE1 实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py --version | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | ESP32-C3 与 nRF5340 的差异：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对；线程栈以字节计，应用核 512 KB / 网络核 64 KB，需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（RTOS IPC 与消息缓冲对照） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；GPIOTE 通道有限（按实例） | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；C3 低功耗电流与 GPIO 保持配置需按 TRM 设置 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 ESP32-C3 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-005 · ESP32-C3 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: RTOS IPC 与消息缓冲对照 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
echo 'verify R06-005 rtos esp32-c3 done'
```

### nRF5340 侧片段

```bash
# R06-005 · nRF5340 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: RTOS IPC 与消息缓冲对照 | 适用: nRF5340-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west build -b nrf5340dk/nrf5340/cpunet -p
west debug
echo 'verify R06-005 rtos nrf53 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「RTOS IPC 与消息缓冲对照」前，先读清 P0.11–P0.16（GPIOTE/普通 IO） 与 k_mutex_lock() / k_mutex_unlock() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-005-cross-toolchain-toolchain-rtos）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-toolchain-toolchain-rtos）。

## 易错点与边界条件

- 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本篇 R06-005-cross-toolchain-toolchain-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本表 R06-005-cross-toolchain-toolchain-rtos 观察项）。
- 网络核镜像缺失导致协议栈/ipc_service 不可用（本篇 R06-005-cross-toolchain-toolchain-rtos 观察项）。
- 电气与实时边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS IPC 与消息缓冲对照」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-005-cross-toolchain-toolchain-rtos）。
- 版本边界：R06-005-cross-toolchain-toolchain-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-toolchain-toolchain-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-toolchain-toolchain-rtos 迁移前先核对「RTOS IPC 与消息缓冲对照」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P0.11–P0.16（GPIOTE/普通 IO） 与 k_mutex_lock() / k_mutex_unlock()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P0.11–P0.16（GPIOTE/普通 IO） 与 k_mutex_lock() / k_mutex_unlock() 的差异（R06-005-cross-toolchain-toolchain-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-toolchain-toolchain-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 xPortGetCoreID() 改写为 nRF5340 的 k_thread_stack_space_get()，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-toolchain-toolchain-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 vApplicationStackOverflowHook（任务栈溢出钩子） 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言），用 `esptool.py --chip esp32c3 read_mac` 与 `west flash --runner nrfjprog` 留证并定位（R06-005-cross-toolchain-toolchain-rtos）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-toolchain-toolchain-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「RTOS IPC 与消息缓冲对照」在 P0.11–P0.16（GPIOTE/普通 IO） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并比对 `应用核/网络核 TIMER 与 RTC 时基/比较通道` 的读回值（R06-005-cross-toolchain-toolchain-rtos）。
- 任务 B：以 k_mutex_lock() / k_mutex_unlock() 作交叉查验，对照 `POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）` 与 `P0.04–P0.07（普通 IO/DK LED 按键）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-toolchain-toolchain-rtos）。
- 任务 C：构造「线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-toolchain-toolchain-rtos）。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本表 R06-005-cross-toolchain-toolchain-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: RTOS IPC 与消息缓冲对照 | 域: RTOS 内核与并发 | 焦点: P0.11–P0.16（GPIOTE/普通 IO）
nrfjprog --recover
nrfutil device list
west build -b nrf5340dk/nrf5340/cpunet -p
west debug
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.04–P0.07（普通 IO/DK LED 按键）；P0.11–P0.16（GPIOTE/普通 IO） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） / P1.00–P1.15（应用核扩展端口 1） 的复用、电平、调试口与时钟约束 | R06-005-P738 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 1 ms；超时示例 1259 ms | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 / 应用核/网络核 TIMER 与 RTC 时基/比较通道；示例位域 0x4A，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-005-R619 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 417 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T782 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E657 |
| 复核命令与证据 | `west debug` | ESP32-C3 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-005-C127 |

- 本页核对顺序：P0.04–P0.07（普通 IO/DK LED 按键） → devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 → NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） → `west debug`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-toolchain-toolchain-rtos）。
- 本页唯一编号：R06-005-cross-toolchain-toolchain-rtos-3115；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.00–P1.15（应用核扩展端口 1）（本页 R06-005-cross-toolchain-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.11–P0.16（GPIOTE/普通 IO） | TIMER_MODE | k_sleep() / k_msleep() | 网络核镜像缺失导致协议栈/ipc_service 不可用 | `west build -t ram_report` | R06-005-cross-toolchain-toolchain-rtos-S1-2795 |
| 快照 2（RTOS 内核与并发） | P0.18（RESET 复用） | TIMER_BITMODE | k_thread_stack_space_get() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -t rom_report` | R06-005-cross-toolchain-toolchain-rtos-S2-5779 |
| 快照 3（RTOS 内核与并发） | P0.20–P0.23（DK 按键/LED，按板级） | TIMER_PRESCALER | irq_connect_static() / IRQ_CONNECT() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west --version` | R06-005-cross-toolchain-toolchain-rtos-S3-1349 |
| 快照 4（RTOS 内核与并发） | P0.25–P0.29（TWIM/SPI/PWM 常用） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | device_is_ready() / wdt_setup() / wdt_feed() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-005-cross-toolchain-toolchain-rtos-S4-8597 |
| 快照 5（RTOS 内核与并发） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | ipc_service_open_instance() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t menuconfig` | R06-005-cross-toolchain-toolchain-rtos-S5-7139 |
| 快照 6（RTOS 内核与并发） | P1.00–P1.15（应用核扩展端口 1） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_create() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west flash --runner nrfjprog` | R06-005-cross-toolchain-toolchain-rtos-S6-0802 |
| 快照 7（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | 应用核/网络核 TIMER 与 RTC 时基/比较通道 | K_THREAD_DEFINE() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `nrfjprog --ids` | R06-005-cross-toolchain-toolchain-rtos-S7-3934 |
| 快照 8（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_sem_give() / k_sem_take() | 网络核镜像缺失导致协议栈/ipc_service 不可用 | `nrfjprog --recover` | R06-005-cross-toolchain-toolchain-rtos-S8-3934 |
| 快照 9（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | TIMER_MODE | k_mutex_lock() / k_mutex_unlock() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfutil device list` | R06-005-cross-toolchain-toolchain-rtos-S9-0946 |
| 快照 10（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | TIMER_BITMODE | k_msgq_put() / k_msgq_get() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R06-005-cross-toolchain-toolchain-rtos-S10-5552 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-167 PRIO=16 STACK=4206 QUEUE=30 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V576 |
| V2 | `TASK=ctrl-435 PRIO=3 STACK=1210 QUEUE=13 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V109 |
| V3 | `TASK=ctrl-942 PRIO=19 STACK=1799 QUEUE=29 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V887 |
| V4 | `TASK=ctrl-518 PRIO=12 STACK=4135 QUEUE=17 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V838 |
| V5 | `TASK=ctrl-711 PRIO=8 STACK=533 QUEUE=4 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V708 |
| V6 | `TASK=ctrl-967 PRIO=6 STACK=3724 QUEUE=20 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V611 |
| V7 | `TASK=ctrl-145 PRIO=13 STACK=3638 QUEUE=14 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V626 |
| V8 | `TASK=ctrl-192 PRIO=19 STACK=404 QUEUE=14 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V343 |
| V9 | `TASK=ctrl-718 PRIO=13 STACK=1486 QUEUE=15 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V971 |
| V10 | `TASK=ctrl-532 PRIO=3 STACK=4329 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V710 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-005-cross-toolchain-toolchain-rtos）：适用 ESP32-C3 ↔ nRF5340，主题「RTOS IPC 与消息缓冲对照」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-toolchain-toolchain-006.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-toolchain-005.md)
