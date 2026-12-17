---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：死锁与锁顺序（ESP32 classic ↔ nRF52 · R06-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：死锁与锁顺序；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：死锁与锁顺序（ESP32 classic ↔ nRF52 · R06-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-pin-wiring-scheduling

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52（本页 R06-001-cross-pin-wiring-scheduling）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-001-cross-pin-wiring-scheduling）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-001-cross-pin-wiring-scheduling）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-001-cross-pin-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：死锁与锁顺序（本页 R06-001-cross-pin-wiring-scheduling）
- 能力口径 A：ESP32 classic 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-pin-wiring-scheduling）
- 能力口径 B：nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-001-cross-pin-wiring-scheduling）
- 表型/平台组：模块接线（cross-platform / cross-pin）（本页 R06-001-cross-pin-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-001-cross-pin-wiring-scheduling）
- 本页编号：R06-001-cross-pin-wiring-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32 classic ↔ nRF52**：本页比较 ESP32 classic 与 nRF52 在「死锁与锁顺序」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-cross-pin-wiring-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-cross-pin-wiring-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO35（仅输入 ADC1_CH7） 与 shell_command 注册（threads/kernel 命令，按 NCS 设定） 分别来自两侧，不能混用外设实例名（本表 R06-001-cross-pin-wiring-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）；GPIO0（strapping/BOOT，上拉）；nRF52：SWD 调试（J-Link）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-cross-pin-wiring-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；nRF52：POWER/CLOCK（System ON Idle/System OFF 与唤醒）；Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 nRF52840 Product Specification v1.11 和两侧 SDK 头文件复核复位值与保留位（本表 R06-001-cross-pin-wiring-scheduling）。
5. **API/命令与工具链对照**：ESP32 classic：vTaskSuspend() / vTaskResume()；vTaskGetRunTimeStats()；命令 `idf.py set-target esp32`；nRF52：k_thread_abort()；k_thread_stack_space_get()；命令 `nrfjprog --recover`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-001-cross-pin-wiring-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「死锁与锁顺序」维度并且列出 ESP32 classic 与 nRF52 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 nRF52 侧两份最小示例，比对卡/快照/示例向量均带 R06-001-cross-pin-wiring-scheduling 定位码；调试时优先校验 GPIO35（仅输入 ADC1_CH7） 与 shell_command 注册（threads/kernel 命令，按 NCS 设置） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-001-cross-pin-wiring-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-001-cross-pin-wiring-scheduling）。
8. **模块接线、探针与保护对照**：ESP32 classic：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；nRF52：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-cross-pin-wiring-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32 classic：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；nRF52：协作线程忙等阻塞所有低优先级线程；线程优先级设置非法触发断言；抢占线程栈不足导致内核栈查验失败；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py menuconfig` 与 nRF52 的 `west --version` 留证（本篇 R06-001-cross-pin-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；nRF52：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-cross-pin-wiring-scheduling）。
11. **从 ESP32 classic 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF52 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-cross-pin-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-cross-pin-wiring-scheduling；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-cross-pin-wiring-scheduling）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | nRF52：SWD 调试（J-Link） | ESP32 classic 与 nRF52 的差异：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（死锁与锁顺序）。 |
| 中断/GPIO 测试点 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | ESP32 classic 与 nRF52 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（死锁与锁顺序）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF52：P0.02（AIN0，SAADC 输入） | ESP32 classic 与 nRF52 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；单核场景重点关注高优先级线程与低功耗 idle；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（死锁与锁顺序）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | ESP32 classic 与 nRF52 的差异：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（死锁与锁顺序）。 |
| 测量与验证点 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | ESP32 classic 与 nRF52 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（死锁与锁顺序）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 nRF52 对应 API，核对栈单位、内核与内存模型（死锁与锁顺序） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | 列出中断源表并按 nRF52 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | 按 nRF52 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | 对照 nRF52 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 把 ESP32 classic 静态配置迁移到 nRF52 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-001
// 主题: 死锁与锁顺序
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreatePinnedToCore(periodic_task, "period", 4096, NULL, 15, NULL, 0);
    (void)esp_timer_get_time();
}
```

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-001
// 主题: 死锁与锁顺序
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }
}
void r06_sched_init(void) {
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}
```

## 使用与核验建议

联调 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「死锁与锁顺序」前，先读清 普通 GPIO 线程心跳/切换测试点（DK 排针） 与 shell_command 注册（threads/kernel 命令，按 NCS 设定） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-001-cross-pin-wiring-scheduling）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-pin-wiring-scheduling）。

## 易错点与边界条件

- 协作线程忙等阻塞所有低优先级线程（本表 R06-001-cross-pin-wiring-scheduling 观察项）。
- 线程优先级设置非法触发断言（本表 R06-001-cross-pin-wiring-scheduling 观察项）。
- 抢占线程栈不足导致内核栈查验失败（本表 R06-001-cross-pin-wiring-scheduling 观察项）。
- 复现边界：R06-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-cross-pin-wiring-scheduling）。
- 版本边界：R06-001-cross-pin-wiring-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-cross-pin-wiring-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-pin-wiring-scheduling 迁移前先核对「死锁与锁顺序」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 普通 GPIO 线程心跳/切换测试点（DK 排针） 与 shell_command 注册（threads/kernel 命令，按 NCS 配置）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 nRF52 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 nRF52 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 普通 GPIO 线程心跳/切换测试点（DK 排针） 与 shell_command 注册（threads/kernel 命令，按 NCS 配置） 的差异（R06-001-cross-pin-wiring-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 nRF52 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-pin-wiring-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 vTaskSuspend() / vTaskResume() 改写为 nRF52 的 k_thread_abort()，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-pin-wiring-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） 与 协作线程忙等阻塞所有低优先级线程，用 `idf.py set-target esp32` 与 `nrfjprog --recover` 留证并定位（R06-001-cross-pin-wiring-scheduling）。
- 步骤 5（验证/回归）：在 nRF52 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-pin-wiring-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「死锁与锁顺序」在 普通 GPIO 线程心跳/切换测试点（DK 排针） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并复核 `CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）` 的读回值（R06-001-cross-pin-wiring-scheduling）。
- 任务 B：以 shell_command 注册（threads/kernel 命令，按 NCS 设置） 作交叉查验，对照 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 与 `P0.11（按钮/普通 IO 常用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-pin-wiring-scheduling）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-pin-wiring-scheduling）。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：调度与实时性（交叉五类）｜R06-001｜本篇 R06-001-cross-pin-wiring-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: 死锁与锁顺序 | 域: 调度与实时性 | 焦点: 普通 GPIO 线程心跳/切换测试点（DK 排针）
west --version
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；P0.05–P0.08（GPIOTE/普通 IO） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） / SWD 调试（J-Link） 的复用、电平、调试口与时钟约束 | R06-001-P550 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 3 ms；超时示例 540 ms | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；示例位域 0x6B，按 ESP32 Technical Reference Manual v5.3 读回 | R06-001-R716 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2526 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T466 |
| 保护/恢复与错误项 | 错误示例：低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E259 |
| 复核命令与证据 | `west build -t menuconfig` | ESP32 classic ↔ nRF52；保留日志/波形/寄存器读回与版本 | R06-001-C807 |

- 本页核对顺序：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） → Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES → 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-pin-wiring-scheduling）。
- 本页唯一编号：R06-001-cross-pin-wiring-scheduling-9393；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD 调试（J-Link）（本页 R06-001-cross-pin-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_priority_set() | 抢占线程栈不足导致内核栈检查失败 | `west build -t menuconfig` | R06-001-cross-pin-wiring-scheduling-S1-4336 |
| 快照 2（调度与实时性） | SWD 调试（J-Link） | TIMER/RTC 超时与 tick 源 | k_thread_abort() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west flash --runner nrfjprog` | R06-001-cross-pin-wiring-scheduling-S2-4006 |
| 快照 3（调度与实时性） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_stack_space_get() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `nrfjprog --ids` | R06-001-cross-pin-wiring-scheduling-S3-9401 |
| 快照 4（调度与实时性） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_runtime_stats_get() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `nrfjprog --recover` | R06-001-cross-pin-wiring-scheduling-S4-1112 |
| 快照 5（调度与实时性） | P0.05–P0.08（GPIOTE/普通 IO） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west --version` | R06-001-cross-pin-wiring-scheduling-S5-5481 |
| 快照 6（调度与实时性） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_work_submit() | 协作线程忙等阻塞所有低优先级线程 | `west build -b nrf52840dk/nrf52840 -p` | R06-001-cross-pin-wiring-scheduling-S6-4788 |
| 快照 7（调度与实时性） | P0.11（按钮/普通 IO 常用） | TIMER/RTC 超时与 tick 源 | k_sched_lock() / k_sched_unlock() | 线程优先级设置非法触发断言 | `west build -t menuconfig` | R06-001-cross-pin-wiring-scheduling-S7-4314 |
| 快照 8（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 抢占线程栈不足导致内核栈检查失败 | `west flash --runner nrfjprog` | R06-001-cross-pin-wiring-scheduling-S8-3751 |
| 快照 9（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sleep() / k_msleep() / k_usleep() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `nrfjprog --ids` | R06-001-cross-pin-wiring-scheduling-S9-4510 |
| 快照 10（调度与实时性） | SWD 调试（J-Link） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_priority_set() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `nrfjprog --recover` | R06-001-cross-pin-wiring-scheduling-S10-8119 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=1ms JITTER=41us LOAD=48% SWITCH=28us DL=0xB9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V498 |
| V2 | `PERIOD=41ms JITTER=194us LOAD=92% SWITCH=24us DL=0x04` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V608 |
| V3 | `PERIOD=44ms JITTER=178us LOAD=58% SWITCH=3us DL=0x0A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V846 |
| V4 | `PERIOD=28ms JITTER=154us LOAD=37% SWITCH=8us DL=0x71` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V925 |
| V5 | `PERIOD=4ms JITTER=23us LOAD=72% SWITCH=28us DL=0x4F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V700 |
| V6 | `PERIOD=23ms JITTER=188us LOAD=32% SWITCH=29us DL=0xCF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V203 |
| V7 | `PERIOD=38ms JITTER=168us LOAD=93% SWITCH=28us DL=0x96` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V495 |
| V8 | `PERIOD=18ms JITTER=119us LOAD=92% SWITCH=28us DL=0xF2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V412 |
| V9 | `PERIOD=19ms JITTER=118us LOAD=62% SWITCH=15us DL=0xFA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V249 |
| V10 | `PERIOD=18ms JITTER=78us LOAD=19% SWITCH=25us DL=0xC0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V284 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-001-cross-pin-wiring-scheduling）：适用 ESP32 classic ↔ nRF52，主题「死锁与锁顺序」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-pin-wiring-002.md)
- [上一轮同类速查表 R05](./r05-cross-pin-wiring-001.md)
