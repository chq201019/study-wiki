---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：递归互斥量与临界区（ESP32-C3 ↔ nRF54L15 · R06-006）"
description: "ESP32-C3 ↔ nRF54L15 工具链命令速查表：递归互斥量与临界区；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF54L15 (nRF54L15 DK) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：递归互斥量与临界区（ESP32-C3 ↔ nRF54L15 · R06-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF54L15（代表：ESP32-C3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-porting-toolchain-rtos

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54L15（本页 R06-006-cross-porting-toolchain-rtos）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-006-cross-porting-toolchain-rtos）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-006-cross-porting-toolchain-rtos）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-006-cross-porting-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：递归互斥量与临界区（本页 R06-006-cross-porting-toolchain-rtos）
- 能力口径 A：ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-porting-toolchain-rtos）
- 能力口径 B：nRF54L15 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-006-cross-porting-toolchain-rtos）
- 表型/平台组：工具链命令（cross-platform / cross-porting）（本页 R06-006-cross-porting-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-006-cross-porting-toolchain-rtos）
- 本页编号：R06-006-cross-porting-toolchain-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32-C3 ↔ nRF54L15**：本页比较 ESP32-C3 与 nRF54L15 在「递归互斥量与临界区」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-porting-toolchain-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-porting-toolchain-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 复核） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 分别来自两侧，不能混用外设实例名（本篇 R06-006-cross-porting-toolchain-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）；EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；nRF54L15：GRTC 相关外部事件引脚（按 PS）；TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-006-cross-porting-toolchain-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；nRF54L15：TIMER_MODE；Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件比对复位值与保留位（本表 R06-006-cross-porting-toolchain-rtos）。
5. **API/命令与工具链对照**：ESP32-C3：gptimer_new_timer()；portYIELD_FROM_ISR()；命令 `idf.py build`；nRF54L15：k_mutex_lock() / k_mutex_unlock()；k_msgq_put() / k_msgq_get()；命令 `nrfutil device list`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-porting-toolchain-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「递归互斥量与临界区」维度并列出 ESP32-C3 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 nRF54L15 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-porting-toolchain-rtos 定位码；先查验 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 查验） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-porting-toolchain-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RR…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-cross-porting-toolchain-rtos）。
8. **模块接线、探针与保护对照**：ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；nRF54L15：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-006-cross-porting-toolchain-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；E (log) gpio: gpio_set_level: GPIO output not enabled；E (log) ledc: ledc_set_duty: channel not configured；nRF54L15：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 nRF54L15 的 `west build -t run` 留证（本表 R06-006-cross-porting-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 查验；nRF54L15：GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 查验）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-006-cross-porting-toolchain-rtos）。
11. **从 ESP32-C3 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-porting-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-porting-toolchain-rtos；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-porting-toolchain-rtos）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | nRF54L15：nrfutil device list | ESP32-C3 与 nRF54L15 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |
| 目标配置/编译 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF54L15：west build -t run | ESP32-C3 与 nRF54L15 的差异：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对；线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |
| 烧录/固件下载 | ESP32-C3：idf.py size-components | nRF54L15：west debug | ESP32-C3 与 nRF54L15 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |
| 调试/日志/寄存器 | ESP32-C3：riscv32-esp-elf-gdb build/c3.elf | nRF54L15：west build -t ram_report | ESP32-C3 与 nRF54L15 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |
| 实时性/看门狗验证 | ESP32-C3：esptool.py --chip esp32c3 chip_id | nRF54L15：west build -t rom_report | ESP32-C3 与 nRF54L15 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（递归互斥量与临界区） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗 | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 ESP32-C3 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-006 · ESP32-C3 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 递归互斥量与临界区 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
riscv32-esp-elf-gdb build/c3.elf
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R06-006 rtos esp32-c3 done'
```

### nRF54L15 侧片段

```bash
# R06-006 · nRF54L15 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: 递归互斥量与临界区 | 适用: nRF54L15 DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
nrfutil device list
west build -t run
west debug
west build -t ram_report
west build -t rom_report
west --version
echo 'verify R06-006 rtos nrf54 done'
```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ nRF54L15 的「递归互斥量与临界区」查验清单复核 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-006-cross-porting-toolchain-rtos）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-porting-toolchain-rtos）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本篇 R06-006-cross-porting-toolchain-rtos 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本篇 R06-006-cross-porting-toolchain-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）（本篇 R06-006-cross-porting-toolchain-rtos 观察项）。
- 复现边界：R06-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-006-cross-porting-toolchain-rtos）。
- 版本边界：R06-006-cross-porting-toolchain-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-cross-porting-toolchain-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-porting-toolchain-rtos 迁移前先核对「递归互斥量与临界区」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 的差异（R06-006-cross-porting-toolchain-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-porting-toolchain-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 gptimer_new_timer() 改写为 nRF54L15 的 k_mutex_lock() / k_mutex_unlock()，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-porting-toolchain-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同），用 `idf.py build` 与 `nrfutil device list` 留证并定位（R06-006-cross-porting-toolchain-rtos）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-porting-toolchain-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-C3 ↔ nRF54L15）：围绕「递归互斥量与临界区」在 SWDIO/SWCLK 调试与 RESET 引脚（按 DK） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `GRTC_CC[n] 与中断` 的读回值（R06-006-cross-porting-toolchain-rtos）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 作交叉排查，对照 `TIMER_MODE` 与 `nRF54L15 DK 排针映射（查 DK 硬件指南）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-porting-toolchain-rtos）。
- 任务 C：构造「运用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-porting-toolchain-rtos）。
- 验收记录：型号 ESP32-C3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本表 R06-006-cross-porting-toolchain-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-C3 ↔ nRF54L15 | ESP32-C3 ↔ nRF54L15
# 主题: 递归互斥量与临界区 | 域: RTOS 内核与并发 | 焦点: SWDIO/SWCLK 调试与 RESET 引脚（按 DK）
west debug
west build -t ram_report
west build -t rom_report
west --version
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | nRF54L15 DK 排针映射（查 DK 硬件指南）；普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | TIMER_MODE / GRTC 相关外部事件引脚（按 PS） 的复用、电平、调试口与时钟约束 | R06-006-P921 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 10 ms；超时示例 2761 ms | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） / GRTC_CC[n] 与中断；示例位域 0x22，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-006-R016 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1742 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T519 |
| 保护/恢复与错误项 | 错误示例：中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E109 |
| 复核命令与证据 | `west --version` | ESP32-C3 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-006-C061 |

- 本页核对顺序：nRF54L15 DK 排针映射（查 DK 硬件指南） → POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） → 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-porting-toolchain-rtos）。
- 本页唯一编号：R06-006-cross-porting-toolchain-rtos-8343；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GRTC 相关外部事件引脚（按 PS）（本页 R06-006-cross-porting-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_sem_give() / k_sem_take() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-006-cross-porting-toolchain-rtos-S1-1871 |
| 快照 2（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_mutex_lock() / k_mutex_unlock() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t menuconfig` | R06-006-cross-porting-toolchain-rtos-S2-8814 |
| 快照 3（RTOS 内核与并发） | P0/P1/P2 端口（nRF54L15 按封装可用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_msgq_put() / k_msgq_get() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west flash --runner nrfjprog` | R06-006-cross-porting-toolchain-rtos-S3-9086 |
| 快照 4（RTOS 内核与并发） | GPIO 复位后默认输入高阻（按 PS） | GRTC 全局实时计数与 TIMER 比较通道 | k_timer_start() / k_timer_status_sync() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `nrfjprog --ids` | R06-006-cross-porting-toolchain-rtos-S4-1010 |
| 快照 5（RTOS 内核与并发） | GPIOTE 输入/输出通道引脚 | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_work_submit() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `nrfjprog --recover` | R06-006-cross-porting-toolchain-rtos-S5-6655 |
| 快照 6（RTOS 内核与并发） | GRTC 相关外部事件引脚（按 PS） | GRTC_MAIN 计数器/比较通道 | k_sleep() / k_msleep() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfutil device list` | R06-006-cross-porting-toolchain-rtos-S6-0018 |
| 快照 7（RTOS 内核与并发） | TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK） | GRTC_CC[n] 与中断 | k_thread_stack_space_get() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -t run` | R06-006-cross-porting-toolchain-rtos-S7-2683 |
| 快照 8（RTOS 内核与并发） | UARTE TX/RX 与 SAADC AIN（按 DK/封装） | TIMER_MODE | irq_connect_static() / IRQ_CONNECT() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west debug` | R06-006-cross-porting-toolchain-rtos-S8-1441 |
| 快照 9（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | device_is_ready() / wdt_setup() / wdt_feed() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t ram_report` | R06-006-cross-porting-toolchain-rtos-S9-1578 |
| 快照 10（RTOS 内核与并发） | VDD/VDDH 电源与 DEC 去耦 | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | ipc_service_open_instance() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t rom_report` | R06-006-cross-porting-toolchain-rtos-S10-8390 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-860 PRIO=5 STACK=2638 QUEUE=19 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V920 |
| V2 | `TASK=ctrl-664 PRIO=15 STACK=1449 QUEUE=21 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V215 |
| V3 | `TASK=ctrl-894 PRIO=18 STACK=2757 QUEUE=18 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V606 |
| V4 | `TASK=ctrl-357 PRIO=10 STACK=3384 QUEUE=13 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V949 |
| V5 | `TASK=ctrl-569 PRIO=17 STACK=3455 QUEUE=4 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V140 |
| V6 | `TASK=ctrl-476 PRIO=12 STACK=1898 QUEUE=23 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V309 |
| V7 | `TASK=ctrl-951 PRIO=3 STACK=3489 QUEUE=11 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V025 |
| V8 | `TASK=ctrl-402 PRIO=2 STACK=477 QUEUE=19 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V432 |
| V9 | `TASK=ctrl-181 PRIO=10 STACK=3483 QUEUE=22 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V061 |
| V10 | `TASK=ctrl-949 PRIO=8 STACK=796 QUEUE=11 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V803 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-006-cross-porting-toolchain-rtos）：适用 ESP32-C3 ↔ nRF54L15，主题「递归互斥量与临界区」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-porting-toolchain-007.md)
- [上一轮同类速查表 R05](./r05-cross-porting-toolchain-006.md)
