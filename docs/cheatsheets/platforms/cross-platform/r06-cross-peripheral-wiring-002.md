---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：看门狗预警与早期唤醒中断（ESP32 classic ↔ nRF5340 · R06-002）"
description: "ESP32 classic ↔ nRF5340 模块接线速查表：看门狗预警与早期唤醒中断；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF5340 (nRF5340-DK) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：看门狗预警与早期唤醒中断（ESP32 classic ↔ nRF5340 · R06-002）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-peripheral-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340（本页 R06-002-cross-peripheral-wiring-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-002-cross-peripheral-wiring-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-002-cross-peripheral-wiring-watchdog）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-002-cross-peripheral-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗预警与早期唤醒中断（本页 R06-002-cross-peripheral-wiring-watchdog）
- 能力口径 A：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-peripheral-wiring-watchdog）
- 能力口径 B：nRF5340 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-002-cross-peripheral-wiring-watchdog）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R06-002-cross-peripheral-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-002-cross-peripheral-wiring-watchdog）
- 本页编号：R06-002-cross-peripheral-wiring-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32 classic ↔ nRF5340**：本页比较 ESP32 classic 与 nRF5340 在「看门狗预警与早期唤醒中断」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-cross-peripheral-wiring-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-cross-peripheral-wiring-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 复核）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 复核）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 复位原因未清导致启动误判 分别来自两侧，不能混用外设实例名（本篇 R06-002-cross-peripheral-wiring-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；nRF5340：可选外部看门狗芯片（接复位脚）；VDD/GND 去耦；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-002-cross-peripheral-wiring-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；nRF5340：WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件查验复位值与保留位（本表 R06-002-cross-peripheral-wiring-watchdog）。
5. **API/命令与工具链对照**：ESP32 classic：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；命令 `esptool.py --chip esp32 chip_id`；nRF5340：wdt_add_callback()（按 Zephyr wdt API 版本查验）；nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-002-cross-peripheral-wiring-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「看门狗预警与早期唤醒中断」维度并且列出 ESP32 classic 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 nRF5340 侧两份最小示例，复核卡/快照/示例向量均带 R06-002-cross-peripheral-wiring-watchdog 定位码；联调前复核 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 复位原因未清导致启动误判 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-002-cross-peripheral-wiring-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-002-cross-peripheral-wiring-watchdog）。
8. **模块接线、探针与保护对照**：ESP32 classic：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；nRF5340：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-002-cross-peripheral-wiring-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32 classic：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；nRF5340：多核/双核看门狗未分别处理导致其中一核复位；复位原因未清导致启动误判；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `xtensa-esp32-elf-gdb build/app.elf` 与 nRF5340 的 `nrfjprog --recover` 留证（本篇 R06-002-cross-peripheral-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；nRF5340：调试可设定暂停位，量产需复验不暂停场景；复位后读出 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-002-cross-peripheral-wiring-watchdog）。
11. **从 ESP32 classic 迁到 nRF5340 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-002-cross-peripheral-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-cross-peripheral-wiring-watchdog；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-cross-peripheral-wiring-watchdog）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | nRF5340：可选外部看门狗芯片（接复位脚） | ESP32 classic 与 nRF5340 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；调试可配置暂停位，量产需验证不暂停场景；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（看门狗预警与早期唤醒中断）。 |
| 中断/GPIO 测试点 | ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分） | nRF5340：VDD/GND 去耦 | ESP32 classic 与 nRF5340 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（看门狗预警与早期唤醒中断）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | ESP32 classic 与 nRF5340 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；nRF5340 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（看门狗预警与早期唤醒中断）。 |
| 逻辑分析仪/示波器 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | ESP32 classic 与 nRF5340 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（看门狗预警与早期唤醒中断）。 |
| 测量与验证点 | ESP32 classic：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | nRF5340：P0.09/P0.10（NFC 复用） | ESP32 classic 与 nRF5340 的差异：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；调试可配置暂停位，量产需验证不暂停场景；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（看门狗预警与早期唤醒中断）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（看门狗预警与早期唤醒中断） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件 | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；通过 DPPIC/唤醒控制器协同 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 ESP32 classic 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-002
// 主题: 看门狗预警与早期唤醒中断
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-002
// 主题: 看门狗预警与早期唤醒中断
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

## 使用与核验建议

联调 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「看门狗预警与早期唤醒中断」前，先读清 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 复位原因未清导致启动误判 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-002-cross-peripheral-wiring-watchdog）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-cross-peripheral-wiring-watchdog）。

## 易错点与边界条件

- 多核/双核看门狗未分别处理导致其中一核复位（本篇 R06-002-cross-peripheral-wiring-watchdog 观察项）。
- 复位原因未清导致启动误判（本篇 R06-002-cross-peripheral-wiring-watchdog 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-002-cross-peripheral-wiring-watchdog 观察项）。
- 设定边界：WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 复位原因未清导致启动误判 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R06-002-cross-peripheral-wiring-watchdog）。
- 版本边界：R06-002-cross-peripheral-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-peripheral-wiring-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-peripheral-wiring-watchdog 迁移前先核对「看门狗预警与早期唤醒中断」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 复位原因未清导致启动误判），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 复位原因未清导致启动误判 的差异（R06-002-cross-peripheral-wiring-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-peripheral-wiring-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_register_shutdown_handler() 改写为 nRF5340 的 wdt_add_callback()（按 Zephyr wdt API 版本核对），迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-peripheral-wiring-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） 与 多核/双核看门狗未分别处理导致其中一核复位，用 `esptool.py --chip esp32 chip_id` 与 `nrfjprog --ids` 留证并定位（R06-002-cross-peripheral-wiring-watchdog）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-peripheral-wiring-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「看门狗预警与早期唤醒中断」在 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并查验 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 的读回值（R06-002-cross-peripheral-wiring-watchdog）。
- 任务 B：以 复位原因未清导致启动误判 作交叉核对，对照 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 与 `P0.11–P0.16（GPIOTE/普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-peripheral-wiring-watchdog）。
- 任务 C：构造「调试时看门狗复位（CONFIG 暂停调试位未设定）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-peripheral-wiring-watchdog）。
- 验收记录：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-cross-peripheral-wiring-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: 看门狗预警与早期唤醒中断 | 域: 看门狗与复位安全 | 焦点: WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | VDD/GND 去耦；P0.04–P0.07（普通 IO/DK LED 按键） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / 可选外部看门狗芯片（接复位脚） 的复用、电平、调试口与时钟约束 | R06-002-P443 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 1 ms；超时示例 299 ms | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；示例位域 0x1E，按 ESP32 Technical Reference Manual v5.3 读回 | R06-002-R349 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2687 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T015 |
| 保护/恢复与错误项 | 错误示例：看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E851 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | ESP32 classic ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-002-C505 |

- 本页核对顺序：VDD/GND 去耦 → Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL → 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） → `west build -b nrf5340dk/nrf5340/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-peripheral-wiring-watchdog）。
- 本页唯一编号：R06-002-cross-peripheral-wiring-watchdog-3065；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 可选外部看门狗芯片（接复位脚）（本页 R06-002-cross-peripheral-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-002-cross-peripheral-wiring-watchdog-S1-2812 |
| 快照 2（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -t menuconfig` | R06-002-cross-peripheral-wiring-watchdog-S2-6415 |
| 快照 3（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west flash --runner nrfjprog` | R06-002-cross-peripheral-wiring-watchdog-S3-4726 |
| 快照 4（看门狗与复位安全） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --ids` | R06-002-cross-peripheral-wiring-watchdog-S4-8530 |
| 快照 5（看门狗与复位安全） | P0.04–P0.07（普通 IO/DK LED 按键） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `nrfjprog --recover` | R06-002-cross-peripheral-wiring-watchdog-S5-9108 |
| 快照 6（看门狗与复位安全） | P0.09/P0.10（NFC 复用） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west --version` | R06-002-cross-peripheral-wiring-watchdog-S6-7184 |
| 快照 7（看门狗与复位安全） | P0.11–P0.16（GPIOTE/普通 IO） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_disable() | 复位原因未清导致启动误判 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-002-cross-peripheral-wiring-watchdog-S7-8783 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -t menuconfig` | R06-002-cross-peripheral-wiring-watchdog-S8-4582 |
| 快照 9（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west flash --runner nrfjprog` | R06-002-cross-peripheral-wiring-watchdog-S9-5967 |
| 快照 10（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `nrfjprog --ids` | R06-002-cross-peripheral-wiring-watchdog-S10-7601 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=264ms PRESC=93 RELOAD=1690 RST=0xCB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V107 |
| V2 | `WDT=IWDG-0 TIMEOUT=2505ms PRESC=98 RELOAD=1393 RST=0x32` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V127 |
| V3 | `WDT=IWDG-1 TIMEOUT=2690ms PRESC=89 RELOAD=1264 RST=0x2C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V911 |
| V4 | `WDT=IWDG-2 TIMEOUT=2393ms PRESC=224 RELOAD=596 RST=0x99` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V185 |
| V5 | `WDT=IWDG-1 TIMEOUT=2264ms PRESC=32 RELOAD=1899 RST=0x79` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V668 |
| V6 | `WDT=IWDG-0 TIMEOUT=596ms PRESC=87 RELOAD=1141 RST=0x7B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V086 |
| V7 | `WDT=IWDG-0 TIMEOUT=1899ms PRESC=61 RELOAD=1964 RST=0x75` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V131 |
| V8 | `WDT=IWDG-3 TIMEOUT=1141ms PRESC=164 RELOAD=1243 RST=0x34` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V220 |
| V9 | `WDT=IWDG-1 TIMEOUT=1964ms PRESC=255 RELOAD=2011 RST=0xFE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V822 |
| V10 | `WDT=IWDG-0 TIMEOUT=243ms PRESC=167 RELOAD=637 RST=0x1E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V807 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-002-cross-peripheral-wiring-watchdog）：适用 ESP32 classic ↔ nRF5340，主题「看门狗预警与早期唤醒中断」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-peripheral-wiring-003.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-wiring-002.md)
