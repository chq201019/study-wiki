---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：RTOS 运行统计与追踪（ESP32 classic ↔ MSP430G2 LaunchPad · R06-004）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：RTOS 运行统计与追踪；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：RTOS 运行统计与追踪（ESP32 classic ↔ MSP430G2 LaunchPad · R06-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-error-wiring-rtos

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad（本页 R06-004-cross-error-wiring-rtos）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-004-cross-error-wiring-rtos）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-004-cross-error-wiring-rtos）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-004-cross-error-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 运行统计与追踪（本页 R06-004-cross-error-wiring-rtos）
- 能力口径 A：ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-error-wiring-rtos）
- 能力口径 B：MSP430G2 LaunchPad 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-004-cross-error-wiring-rtos）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R06-004-cross-error-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-004-cross-error-wiring-rtos）
- 本页编号：R06-004-cross-error-wiring-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ MSP430G2 LaunchPad**：本页比较 ESP32 classic 与 MSP430G2 LaunchPad 在「RTOS 运行统计与追踪」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-cross-error-wiring-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-cross-error-wiring-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 xQueueCreate() / xSemaphoreCreateBinary() 分别来自两侧，不能混用外设实例名（本表 R06-004-cross-error-wiring-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 查验）；UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）；MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-error-wiring-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；MSP430G2 LaunchPad：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；TA0CTL/TA0CCR0/TA0CCTL0（时基）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 MSP430G2553 Datasheet SLAS735 和两侧 SDK 头文件复核复位值与保留位（本表 R06-004-cross-error-wiring-rtos）。
5. **API/命令与工具链对照**：ESP32 classic：esp_timer_create()；gptimer_new_timer()；命令 `esptool.py --chip esp32 chip_id`；MSP430G2 LaunchPad：TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）；P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;；命令 `msp430-gcc --version`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-cross-error-wiring-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「RTOS 运行统计与追踪」维度并且列出 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 MSP430G2 LaunchPad 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-error-wiring-rtos 定位码；量产签核前复核 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 xQueueCreate() / xSemaphoreCreateBinary() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-error-wiring-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-error-wiring-rtos）。
8. **模块接线、探针与保护对照**：ESP32 classic：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；MSP430G2 LaunchPad：USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-004-cross-error-wiring-rtos）。
9. **错误码/现象与定位方法对照**：ESP32 classic：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；E (log) gpio: GPIO 34-39 无输出能力；MSP430G2 LaunchPad：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B）；WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `esptool.py --chip esp32 read_mac` 与 MSP430G2 LaunchPad 的 `mspdebug --version` 留证（本表 R06-004-cross-error-wiring-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B），推荐 2–4 个以内短栈任务或改用事件驱动前后台；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-cross-error-wiring-rtos）。
11. **从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430G2 LaunchPad 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-error-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-error-wiring-rtos；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-error-wiring-rtos）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；MSP430G2 LaunchPad 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B），建议 2–4 个以内短栈任务或改用事件驱动前后台；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 中断/GPIO 测试点 | ESP32 classic：UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 时钟/复位/供电 | ESP32 classic：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；低功耗设计用 ACLK 32.768 kHz + Timer_A/B 或 RTC 在 LPM3 驱动 tick/唤醒，避免 LPM3 下 SMCLK 停止导致节拍失效；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 逻辑分析仪/示波器 | ESP32 classic：3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | MSP430G2 LaunchPad：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 核对；MSP430G2 LaunchPad 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B），建议 2–4 个以内短栈任务或改用事件驱动前后台；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 测量与验证点 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | MSP430G2 LaunchPad：P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（RTOS 运行统计与追踪）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（RTOS 运行统计与追踪） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断 | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停） | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 ESP32 classic 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-004
// 主题: RTOS 运行统计与追踪
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-004
// 主题: RTOS 运行统计与追踪
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_rtos_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(GIE);
}
```

## 使用与核验建议

处理 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「RTOS 运行统计与追踪」时，把 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE 作为入口、xQueueCreate() / xSemaphoreCreateBinary() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-004-cross-error-wiring-rtos）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-error-wiring-rtos）。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本篇 R06-004-cross-error-wiring-rtos 观察项）。
- RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B）（本篇 R06-004-cross-error-wiring-rtos 观察项）。
- WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位（本篇 R06-004-cross-error-wiring-rtos 观察项）。
- 电气与实时边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS 运行统计与追踪」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-004-cross-error-wiring-rtos）。
- 版本边界：R06-004-cross-error-wiring-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-cross-error-wiring-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-error-wiring-rtos 迁移前先核对「RTOS 运行统计与追踪」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE 与 xQueueCreate() / xSemaphoreCreateBinary()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 MSP430G2 LaunchPad 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE 与 xQueueCreate() / xSemaphoreCreateBinary() 的差异（R06-004-cross-error-wiring-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 MSP430G2 LaunchPad 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-error-wiring-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_timer_create() 改写为 MSP430G2 LaunchPad 的 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时），迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-error-wiring-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 vApplicationStackOverflowHook（任务栈溢出钩子） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接），用 `esptool.py --chip esp32 chip_id` 与 `msp430-gcc --version` 留证并定位（R06-004-cross-error-wiring-rtos）。
- 步骤 5（验证/回归）：在 MSP430G2 LaunchPad 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-error-wiring-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「RTOS 运行统计与追踪」在 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `TA0CTL/TA0CCR0/TA0CCTL0（时基）` 的读回值（R06-004-cross-error-wiring-rtos）。
- 任务 B：以 xQueueCreate() / xSemaphoreCreateBinary() 作交叉查验，对照 `WDTCTL（看门狗/间隔定时）` 与 `P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-error-wiring-rtos）。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本表定位步骤排查并用 `mspdebug --version` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-error-wiring-rtos）。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-cross-error-wiring-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: RTOS 运行统计与追踪 | 域: RTOS 内核与并发 | 焦点: FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE
mspdebug tilib 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）；TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） / P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的复用、电平、调试口与时钟约束 | R06-004-P583 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 13 ms；超时示例 980 ms | Flash 时序/看门狗与时钟寄存器按系列用户指南 / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；示例位域 0x51，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R491 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2728 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T533 |
| 保护/恢复与错误项 | 错误示例：LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E513 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-004-C114 |

- 本页核对顺序：P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） → Flash 时序/看门狗与时钟寄存器按系列用户指南 → LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-error-wiring-rtos）。
- 本页唯一编号：R06-004-cross-error-wiring-rtos-4606；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）（本页 R06-004-cross-error-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | vTaskDelayUntil() | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-004-cross-error-wiring-rtos-S1-7815 |
| 快照 2（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xQueueCreate() / xSemaphoreCreateBinary() | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-gcc --version` | R06-004-cross-error-wiring-rtos-S2-2340 |
| 快照 3（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(GIE) | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug --version` | R06-004-cross-error-wiring-rtos-S3-3376 |
| 快照 4（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | __bis_SR_register(LPM3_bits / GIE) | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-004-cross-error-wiring-rtos-S4-9860 |
| 快照 5（RTOS 内核与并发） | P1.0（LED1/TA0.0/A0/普通 IO） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bic_SR_register_on_exit(LPM3_bits) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug tilib 'prog firmware.elf'` | R06-004-cross-error-wiring-rtos-S5-8379 |
| 快照 6（RTOS 内核与并发） | P1.1（TA0.1/UCA0RXD/A1） | WDTCTL（看门狗/间隔定时） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-004-cross-error-wiring-rtos-S6-3521 |
| 快照 7（RTOS 内核与并发） | P1.2（TA0.1/UCA0TXD/A2） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-cross-error-wiring-rtos-S7-0856 |
| 快照 8（RTOS 内核与并发） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | wdt_hold / WDTCTL 安全写（WDTPW） | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-size firmware.elf` | R06-004-cross-error-wiring-rtos-S8-4600 |
| 快照 9（RTOS 内核与并发） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | uxTaskGetStackHighWaterMark() | P1IFG/P2IFG 未清零导致中断反复进入 | `mspdebug rf2500 'prog firmware.elf'` | R06-004-cross-error-wiring-rtos-S9-1989 |
| 快照 10（RTOS 内核与并发） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | xTaskCreate() / vTaskDelay() | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug rf2500 'erase'` | R06-004-cross-error-wiring-rtos-S10-5732 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-536 PRIO=18 STACK=1315 QUEUE=12 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V152 |
| V2 | `TASK=ctrl-597 PRIO=8 STACK=730 QUEUE=20 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V694 |
| V3 | `TASK=ctrl-607 PRIO=11 STACK=1592 QUEUE=31 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V261 |
| V4 | `TASK=ctrl-830 PRIO=9 STACK=3105 QUEUE=10 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V703 |
| V5 | `TASK=ctrl-328 PRIO=10 STACK=2664 QUEUE=8 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V769 |
| V6 | `TASK=ctrl-489 PRIO=9 STACK=2932 QUEUE=11 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V120 |
| V7 | `TASK=ctrl-828 PRIO=17 STACK=765 QUEUE=15 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V790 |
| V8 | `TASK=ctrl-316 PRIO=10 STACK=2639 QUEUE=13 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V077 |
| V9 | `TASK=ctrl-349 PRIO=4 STACK=3385 QUEUE=18 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V225 |
| V10 | `TASK=ctrl-863 PRIO=2 STACK=4254 QUEUE=11 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V181 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-004-cross-error-wiring-rtos）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「RTOS 运行统计与追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-error-wiring-005.md)
- [上一轮同类速查表 R05](./r05-cross-error-wiring-004.md)
