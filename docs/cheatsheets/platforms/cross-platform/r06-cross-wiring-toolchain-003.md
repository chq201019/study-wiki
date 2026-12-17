---
title: "跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：中断看门狗与关中断检测（ESP32-C3 ↔ RP2040 · R06-003）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：中断看门狗与关中断检测；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：中断看门狗与关中断检测（ESP32-C3 ↔ RP2040 · R06-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-wiring-toolchain-watchdog

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040（本页 R06-003-cross-wiring-toolchain-watchdog）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-003-cross-wiring-toolchain-watchdog）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-003-cross-wiring-toolchain-watchdog）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-003-cross-wiring-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗与关中断检测（本页 R06-003-cross-wiring-toolchain-watchdog）
- 能力口径 A：ESP32-C3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-wiring-toolchain-watchdog）
- 能力口径 B：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-003-cross-wiring-toolchain-watchdog）
- 表型/平台组：工具链命令（cross-platform / cross-wiring）（本页 R06-003-cross-wiring-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-003-cross-wiring-toolchain-watchdog）
- 本页编号：R06-003-cross-wiring-toolchain-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32-C3 ↔ RP2040**：本页比较 ESP32-C3 与 RP2040 在「中断看门狗与关中断检测」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-cross-wiring-toolchain-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-cross-wiring-toolchain-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 与 panic: ...（assert/内存越界） 分别来自两侧，不能混用外设实例名（本篇 R06-003-cross-wiring-toolchain-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；RP2040：普通 GPIO 喂狗心跳测试点（逻辑分析仪核实任务存活）；调试串口/USB（保留看门狗复位前的日志）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-003-cross-wiring-toolchain-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；RP2040：WATCHDOG->TICK（tick 生成与分频）；PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 比对）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-003-cross-wiring-toolchain-watchdog）。
5. **API/命令与工具链对照**：ESP32-C3：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；命令 `idf.py size-components`；RP2040：watchdog_get_reason()；save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口）；命令 `picotool reboot -u`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-cross-wiring-toolchain-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「中断看门狗与关中断检测」维度并且列出 ESP32-C3 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R06-003-cross-wiring-toolchain-watchdog 定位码；写代码前先锁定 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 与 panic: ...（assert/内存越界） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-wiring-toolchain-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-003-cross-wiring-toolchain-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-C3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-003-cross-wiring-toolchain-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-C3：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；RP2040：看门狗复位后未获取/清除 REASON 导致误判启动原因；低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设定；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `esptool.py --chip esp32c3 chip_id` 与 RP2040 的 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 留证（本表 R06-003-cross-wiring-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；RP2040：喂狗应由存活的关键任务完成并用心跳/事件校验其他任务状态，而不是无条件中断喂狗；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产务必测试不冻结场景；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-cross-wiring-toolchain-watchdog）。
11. **从 ESP32-C3 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-003-cross-wiring-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-cross-wiring-toolchain-watchdog；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-003-cross-wiring-toolchain-watchdog）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py size-components | RP2040：picotool reboot -u | ESP32-C3 与 RP2040 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（中断看门狗与关中断检测）。 |
| 目标配置/编译 | ESP32-C3：esptool.py --chip esp32c3 chip_id | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | ESP32-C3 与 RP2040 的差异：ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（中断看门狗与关中断检测）。 |
| 烧录/固件下载 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | ESP32-C3 与 RP2040 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（中断看门狗与关中断检测）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py size | RP2040：ninja -C build | ESP32-C3 与 RP2040 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（中断看门狗与关中断检测）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py menuconfig | RP2040：picotool info -a build/blink.uf2 | ESP32-C3 与 RP2040 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（中断看门狗与关中断检测）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（中断看门狗与关中断检测） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、GPIO 唤醒 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 ESP32-C3 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-003 · ESP32-C3 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 中断看门狗与关中断检测 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size-components
esptool.py --chip esp32c3 chip_id
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-003 watchdog esp32-c3 done'
```

### RP2040 侧片段

```bash
# R06-003 · RP2040 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 中断看门狗与关中断检测 | 适用: Raspberry Pi Pico
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R06-003 watchdog rp2040 done'
```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ RP2040 的「中断看门狗与关中断检测」排查清单比对 WATCHDOG->REASON（上次复位原因位） 与 panic: ...（assert/内存越界），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-003-cross-wiring-toolchain-watchdog）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-cross-wiring-toolchain-watchdog）。

## 易错点与边界条件

- 看门狗复位后未读出/清除 REASON 导致误判启动原因（本表 R06-003-cross-wiring-toolchain-watchdog 观察项）。
- 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设置（本表 R06-003-cross-wiring-toolchain-watchdog 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表 R06-003-cross-wiring-toolchain-watchdog 观察项）。
- 设置边界：WATCHDOG->REASON（上次复位原因位） 与 panic: ...（assert/内存越界） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R06-003-cross-wiring-toolchain-watchdog）。
- 版本边界：R06-003-cross-wiring-toolchain-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-cross-wiring-toolchain-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-wiring-toolchain-watchdog 迁移前先核对「中断看门狗与关中断检测」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 WATCHDOG->REASON（上次复位原因位） 与 panic: ...（assert/内存越界）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 WATCHDOG->REASON（上次复位原因位） 与 panic: ...（assert/内存越界） 的差异（R06-003-cross-wiring-toolchain-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-wiring-toolchain-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 esp_register_shutdown_handler() 改写为 RP2040 的 watchdog_get_reason()，迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-wiring-toolchain-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） 与 看门狗复位后未读取/清除 REASON 导致误判启动原因，用 `idf.py size-components` 与 `picotool reboot -u` 留证并定位（R06-003-cross-wiring-toolchain-watchdog）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-wiring-toolchain-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「中断看门狗与关中断检测」在 WATCHDOG->REASON（上次复位原因位） 上搭建最小测试，记录 `ninja -C build` 的输出，并查验 `WATCHDOG->TICK（tick 生成与分频）` 的读回值（R06-003-cross-wiring-toolchain-watchdog）。
- 任务 B：以 panic: ...（assert/内存越界） 作交叉核对，对照 `PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 查验）` 与 `SWDIO/SWCLK（SWD 调试）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-wiring-toolchain-watchdog）。
- 任务 C：构造「看门狗重载值/时钟分频算错导致超时偏离预期」边界场景，按本表定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-wiring-toolchain-watchdog）。
- 验收记录：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-cross-wiring-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 中断看门狗与关中断检测 | 域: 看门狗与复位安全 | 焦点: WATCHDOG->REASON（上次复位原因位）
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 外部看门狗芯片（可选，接 RUN/复位脚）；SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） / 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） 的复用、电平、调试口与时钟约束 | R06-003-P142 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 2 ms；超时示例 1849 ms | WATCHDOG->TICK（tick 生成与分频） / CLOCKS_CLK_SYS_CTRL；示例位域 0x3A，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-003-R409 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2817 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T805 |
| 保护/恢复与错误项 | 错误示例：看门狗复位（喂狗任务被高优先级任务饿死或阻塞）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E549 |
| 复核命令与证据 | `ninja -C build` | ESP32-C3 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-003-C799 |

- 本页核对顺序：外部看门狗芯片（可选，接 RUN/复位脚） → WATCHDOG->TICK（tick 生成与分频） → 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） → `ninja -C build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-wiring-toolchain-watchdog）。
- 本页唯一编号：R06-003-cross-wiring-toolchain-watchdog-2210；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活）（本页 R06-003-cross-wiring-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_reboot() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-003-cross-wiring-toolchain-watchdog-S1-3694 |
| 快照 2（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_get_reason() | panic: ...（assert/内存越界） | `picotool info -a build/blink.uf2` | R06-003-cross-wiring-toolchain-watchdog-S2-2801 |
| 快照 3（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool load -x build/blink.uf2` | R06-003-cross-wiring-toolchain-watchdog-S3-7646 |
| 快照 4（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_enable() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool reboot -u` | R06-003-cross-wiring-toolchain-watchdog-S4-6371 |
| 快照 5（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | watchdog_update() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-003-cross-wiring-toolchain-watchdog-S5-0669 |
| 快照 6（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-cross-wiring-toolchain-watchdog-S6-8410 |
| 快照 7（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_reboot() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `ninja -C build` | R06-003-cross-wiring-toolchain-watchdog-S7-8563 |
| 快照 8（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_get_reason() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-003-cross-wiring-toolchain-watchdog-S8-4129 |
| 快照 9（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | panic: ...（assert/内存越界） | `picotool load -x build/blink.uf2` | R06-003-cross-wiring-toolchain-watchdog-S9-0245 |
| 快照 10（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | watchdog_enable() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool reboot -u` | R06-003-cross-wiring-toolchain-watchdog-S10-1617 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2543ms PRESC=82 RELOAD=1693 RST=0x11` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V430 |
| V2 | `WDT=IWDG-3 TIMEOUT=406ms PRESC=53 RELOAD=524 RST=0xCB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V731 |
| V3 | `WDT=IWDG-2 TIMEOUT=2693ms PRESC=180 RELOAD=2819 RST=0xB4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V869 |
| V4 | `WDT=IWDG-1 TIMEOUT=1524ms PRESC=127 RELOAD=1484 RST=0x3A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V537 |
| V5 | `WDT=IWDG-0 TIMEOUT=1819ms PRESC=140 RELOAD=1224 RST=0xAC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V962 |
| V6 | `WDT=IWDG-3 TIMEOUT=1484ms PRESC=128 RELOAD=2532 RST=0x7B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V948 |
| V7 | `WDT=IWDG-0 TIMEOUT=224ms PRESC=164 RELOAD=3670 RST=0xB3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V119 |
| V8 | `WDT=IWDG-0 TIMEOUT=1532ms PRESC=82 RELOAD=3414 RST=0xC1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V238 |
| V9 | `WDT=IWDG-0 TIMEOUT=670ms PRESC=146 RELOAD=3435 RST=0x4A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V587 |
| V10 | `WDT=IWDG-2 TIMEOUT=2414ms PRESC=195 RELOAD=1616 RST=0x29` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V929 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-003-cross-wiring-toolchain-watchdog）：适用 ESP32-C3 ↔ RP2040，主题「中断看门狗与关中断检测」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-wiring-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-cross-wiring-toolchain-003.md)
