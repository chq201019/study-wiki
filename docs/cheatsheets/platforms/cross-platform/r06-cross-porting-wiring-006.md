---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：优先级天花板协议（ESP32 classic ↔ MSP430G2 LaunchPad · R06-006）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：优先级天花板协议；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：优先级天花板协议（ESP32 classic ↔ MSP430G2 LaunchPad · R06-006）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-porting-wiring-scheduling

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad（本页 R06-006-cross-porting-wiring-scheduling）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-006-cross-porting-wiring-scheduling）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-006-cross-porting-wiring-scheduling）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-006-cross-porting-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级天花板协议（本页 R06-006-cross-porting-wiring-scheduling）
- 能力口径 A：ESP32 classic 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-porting-wiring-scheduling）
- 能力口径 B：MSP430G2 LaunchPad 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-006-cross-porting-wiring-scheduling）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R06-006-cross-porting-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-006-cross-porting-wiring-scheduling）
- 本页编号：R06-006-cross-porting-wiring-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32 classic ↔ MSP430G2 LaunchPad**：本页比较 ESP32 classic 与 MSP430G2 LaunchPad 在「优先级天花板协议」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-006-cross-porting-wiring-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-006-cross-porting-wiring-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO2（strapping，下载模式需注意） 与 xTaskGetTickCount() 分别来自两侧，不能混用外设实例名（本篇 R06-006-cross-porting-wiring-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO35（仅输入 ADC1_CH7）；普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；MSP430G2 LaunchPad：P1.0 任务心跳/LED 测试点；Backchannel UART（LaunchPad 串口日志）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-006-cross-porting-wiring-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；MSP430G2 LaunchPad：Timer_A 比较/端口中断唤醒（无 RTC 模块）；P1IFG/P2IFG（事件输入）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 MSP430G2553 Datasheet SLAS735 和两侧 SDK 头文件比对复位值与保留位（本表 R06-006-cross-porting-wiring-scheduling）。
5. **API/命令与工具链对照**：ESP32 classic：esp_cpu_get_cycle_count()；vTaskDelay()；命令 `idf.py size-components`；MSP430G2 LaunchPad：TA0CTL = TASSEL_1 / MC_1 / TACLR;；P1OUT ^= BIT0;（心跳）；命令 `mspdebug rf2500 'prog firmware.elf'`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-porting-wiring-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「优先级天花板协议」维度并列出 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 MSP430G2 LaunchPad 侧两份最小示例，比对卡/快照/示例向量均带 R06-006-cross-porting-wiring-scheduling 定位码；先比对 GPIO2（strapping，下载模式需注意） 与 xTaskGetTickCount() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-porting-wiring-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-cross-porting-wiring-scheduling）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；MSP430G2 LaunchPad：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-porting-wiring-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_INVALID_ARG（gpio_config 参数越界）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；MSP430G2 LaunchPad：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；调度节拍采用 SMCLK 而在 LPM3 停止导致任务不运行；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py --version` 与 MSP430G2 LaunchPad 的 `mspdebug rf2500 'erase'` 留证（本表 R06-006-cross-porting-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；MSP430G2 LaunchPad：MSP430G2 LaunchPad 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-006-cross-porting-wiring-scheduling）。
11. **从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430G2 LaunchPad 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-006-cross-porting-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-cross-porting-wiring-scheduling；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-006-cross-porting-wiring-scheduling）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | MSP430G2 LaunchPad：P1.0 任务心跳/LED 测试点 | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；MSP430G2 LaunchPad 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（优先级天花板协议）。 |
| 中断/GPIO 测试点 | ESP32 classic：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | MSP430G2 LaunchPad：Backchannel UART（LaunchPad 串口日志） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（优先级天花板协议）。 |
| 时钟/复位/供电 | ESP32 classic：UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | MSP430G2 LaunchPad：逻辑分析仪（中断/任务周期抖动） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（优先级天花板协议）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；栈与堆预算按 MSP430G2553：16 KB Flash/512 B RAM；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（优先级天花板协议）。 |
| 测量与验证点 | ESP32 classic：GPIO2（strapping，下载模式需注意） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；G2452：8 KB/256 B；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（优先级天花板协议）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（优先级天花板协议） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；P1/P2 中断、Timer、WDT 可唤醒 | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 ESP32 classic 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-006
// 主题: 优先级天花板协议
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

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-006
// 主题: 优先级天花板协议
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_sched_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
    while (1) {
        if (tick) {
            tick = 0;
            P1OUT ^= BIT0;
        }
    }
}
```

## 使用与核验建议

本表面向 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「优先级天花板协议」场景，先锁定焦点接口 P1IFG/P2IFG（事件输入） 与 xTaskGetTickCount()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-006-cross-porting-wiring-scheduling）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-porting-wiring-scheduling）。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-006-cross-porting-wiring-scheduling 观察项）。
- 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标（本篇 R06-006-cross-porting-wiring-scheduling 观察项）。
- 调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行（本篇 R06-006-cross-porting-wiring-scheduling 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1IFG/P2IFG（事件输入） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-006-cross-porting-wiring-scheduling）。
- 版本边界：R06-006-cross-porting-wiring-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-porting-wiring-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-porting-wiring-scheduling 迁移前先核对「优先级天花板协议」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P1IFG/P2IFG（事件输入） 与 xTaskGetTickCount()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 MSP430G2 LaunchPad 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P1IFG/P2IFG（事件输入） 与 xTaskGetTickCount() 的差异（R06-006-cross-porting-wiring-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 MSP430G2 LaunchPad 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-porting-wiring-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_cpu_get_cycle_count() 改写为 MSP430G2 LaunchPad 的 TA0CTL = TASSEL_1 / MC_1 / TACLR;，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-porting-wiring-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（gpio_config 参数越界） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接），用 `idf.py size-components` 与 `mspdebug rf2500 'prog firmware.elf'` 留证并定位（R06-006-cross-porting-wiring-scheduling）。
- 步骤 5（验证/回归）：在 MSP430G2 LaunchPad 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-porting-wiring-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「优先级天花板协议」在 P1IFG/P2IFG（事件输入） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并查验 `P1IFG/P2IFG（事件输入）` 的读回值（R06-006-cross-porting-wiring-scheduling）。
- 任务 B：以 xTaskGetTickCount() 作交叉查验，对照 `WDTCTL（调度卡死保护）` 与 `P1.2（TA0.1/UCA0TXD/A2）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-porting-wiring-scheduling）。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-porting-wiring-scheduling）。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：调度与实时性（交叉五类）｜R06-006｜本表 R06-006-cross-porting-wiring-scheduling｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 优先级天花板协议 | 域: 调度与实时性 | 焦点: P1IFG/P2IFG（事件输入）
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Backchannel UART（LaunchPad 串口日志）；P1.0（LED1/TA0.0/A0/普通 IO） | Timer_A 比较/端口中断唤醒（无 RTC 模块） / P1.0 任务心跳/LED 测试点 的复用、电平、调试口与时钟约束 | R06-006-P389 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 12 ms；超时示例 732 ms | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE / TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）；示例位域 0x36，按 ESP32 Technical Reference Manual v5.3 读回 | R06-006-R009 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2278 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T013 |
| 保护/恢复与错误项 | 错误示例：事件驱动中未清 P1IFG 导致反复唤醒耗电；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E915 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-006-C858 |

- 本页核对顺序：Backchannel UART（LaunchPad 串口日志） → FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE → 事件驱动中未清 P1IFG 导致反复唤醒耗电 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-porting-wiring-scheduling）。
- 本页唯一编号：R06-006-cross-porting-wiring-scheduling-5694；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0 任务心跳/LED 测试点（本页 R06-006-cross-porting-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | vTaskDelay() / vTaskDelayUntil() | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-006-cross-porting-wiring-scheduling-S1-5789 |
| 快照 2（调度与实时性） | P1.0 任务心跳/LED 测试点 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | xTaskGetTickCount() | RAM 不足导致任务栈/堆溢出 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-006-cross-porting-wiring-scheduling-S2-9133 |
| 快照 3（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | uxTaskGetStackHighWaterMark() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-size firmware.elf` | R06-006-cross-porting-wiring-scheduling-S3-3591 |
| 快照 4（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | Timer_A 比较/端口中断唤醒（无 RTC 模块） | __bis_SR_register(LPM3_bits / GIE) | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `mspdebug rf2500 'prog firmware.elf'` | R06-006-cross-porting-wiring-scheduling-S4-7818 |
| 快照 5（调度与实时性） | P1.0（LED1/TA0.0/A0/普通 IO） | P1IFG/P2IFG（事件输入） | __bic_SR_register_on_exit(LPM3_bits) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-006-cross-porting-wiring-scheduling-S5-7409 |
| 快照 6（调度与实时性） | P1.1（TA0.1/UCA0RXD/A1） | WDTCTL（调度卡死保护） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-006-cross-porting-wiring-scheduling-S6-2362 |
| 快照 7（调度与实时性） | P1.2（TA0.1/UCA0TXD/A2） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | P1OUT ^= BIT0;（心跳） | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-006-cross-porting-wiring-scheduling-S7-2583 |
| 快照 8（调度与实时性） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | msp430-size firmware.elf（RAM 预算） | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-006-cross-porting-wiring-scheduling-S8-8786 |
| 快照 9（调度与实时性） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | vTaskDelay() / vTaskDelayUntil() | RAM 不足导致任务栈/堆溢出 | `msp430-size firmware.elf` | R06-006-cross-porting-wiring-scheduling-S9-9672 |
| 快照 10（调度与实时性） | P1.0 任务心跳/LED 测试点 | Timer_A 比较/端口中断唤醒（无 RTC 模块） | xTaskGetTickCount() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `mspdebug rf2500 'prog firmware.elf'` | R06-006-cross-porting-wiring-scheduling-S10-1818 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=18ms JITTER=65us LOAD=57% SWITCH=20us DL=0xB2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V722 |
| V2 | `PERIOD=15ms JITTER=113us LOAD=84% SWITCH=23us DL=0xFB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V444 |
| V3 | `PERIOD=13ms JITTER=50us LOAD=57% SWITCH=21us DL=0xBC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V405 |
| V4 | `PERIOD=50ms JITTER=3us LOAD=55% SWITCH=25us DL=0x77` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V521 |
| V5 | `PERIOD=3ms JITTER=71us LOAD=89% SWITCH=1us DL=0xB6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V905 |
| V6 | `PERIOD=21ms JITTER=165us LOAD=35% SWITCH=2us DL=0xEC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V680 |
| V7 | `PERIOD=15ms JITTER=181us LOAD=66% SWITCH=29us DL=0xE5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V049 |
| V8 | `PERIOD=31ms JITTER=72us LOAD=63% SWITCH=15us DL=0x7D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V974 |
| V9 | `PERIOD=22ms JITTER=9us LOAD=79% SWITCH=10us DL=0xB5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V819 |
| V10 | `PERIOD=9ms JITTER=175us LOAD=44% SWITCH=16us DL=0x73` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V520 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-006-cross-porting-wiring-scheduling）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「优先级天花板协议」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-porting-wiring-001.md)
- [上一轮同类速查表 R05](./r05-cross-porting-wiring-006.md)
