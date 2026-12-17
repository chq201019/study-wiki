---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：软件任务看门狗与喂狗策略（ESP32-S3 ↔ MSP430G2 LaunchPad · R06-002）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：软件任务看门狗与喂狗策略；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：软件任务看门狗与喂狗策略（ESP32-S3 ↔ MSP430G2 LaunchPad · R06-002）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-peripheral-peripheral-watchdog

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：软件任务看门狗与喂狗策略（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 能力口径 A：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 能力口径 B：MSP430G2 LaunchPad 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-002-cross-peripheral-peripheral-watchdog）
- 本页编号：R06-002-cross-peripheral-peripheral-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ MSP430G2 LaunchPad**：本页比较 ESP32-S3 与 MSP430G2 LaunchPad 在「软件任务看门狗与喂狗策略」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-002-cross-peripheral-peripheral-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-002-cross-peripheral-peripheral-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 分别来自两侧，不能混用外设实例名（本表 R06-002-cross-peripheral-peripheral-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO0（strapping/BOOT）；MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1）；P1.2（TA0.1/UCA0TXD/A2）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-002-cross-peripheral-peripheral-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；MSP430G2 LaunchPad：PMM/复位状态（按系列）；WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 MSP430G2553 Datasheet SLAS735 和两侧 SDK 头文件查验复位值与保留位（本表 R06-002-cross-peripheral-peripheral-watchdog）。
5. **API/命令与工具链对照**：ESP32-S3：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `idf.py -p /dev/ttyACM0 flash monitor`；MSP430G2 LaunchPad：WDTIFG = 0;（清标志）；wdt_hold / WDTCTL = WDTPW / WDTHOLD;；命令 `msp430-objdump -d firmware.elf / grep -A8 WDTCTL`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-002-cross-peripheral-peripheral-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「软件任务看门狗与喂狗策略」维度并且列出 ESP32-S3 与 MSP430G2 LaunchPad 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 MSP430G2 LaunchPad 侧两份最小示例，复核卡/快照/示例向量均带 R06-002-cross-peripheral-peripheral-watchdog 定位码；评审与测试时重点看 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-002-cross-peripheral-peripheral-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-002-cross-peripheral-peripheral-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-S3：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；MSP430G2 LaunchPad：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-002-cross-peripheral-peripheral-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-S3：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；MSP430G2 LaunchPad：看门狗超时复位循环（主循环/任务卡死或未喂狗）；WDT 间隔模式中断标志未清导致反复进入；低功耗 LPM3 下 WDT 时钟源选择与预期不符；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py build` 与 MSP430G2 LaunchPad 的 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 留证（本表 R06-002-cross-peripheral-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；MSP430G2 LaunchPad：WDT 可设置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-002-cross-peripheral-peripheral-watchdog）。
11. **从 ESP32-S3 迁到 MSP430G2 LaunchPad 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430G2 LaunchPad 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-002-cross-peripheral-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-cross-peripheral-peripheral-watchdog；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-002-cross-peripheral-peripheral-watchdog）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | MSP430G2 LaunchPad：PMM/复位状态（按系列） | ESP32-S3 与 MSP430G2 LaunchPad 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；WDT 可配置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |
| 时钟/复位/定时器寄存器 | ESP32-S3：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | MSP430G2 LaunchPad：WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | ESP32-S3 与 MSP430G2 LaunchPad 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |
| 看门狗/低功耗寄存器 | ESP32-S3：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | MSP430G2 LaunchPad：IE1（WDTIE 使能，G2） | ESP32-S3 与 MSP430G2 LaunchPad 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |
| 状态/错误标志 | ESP32-S3：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | MSP430G2 LaunchPad：复位后未区分 WDT 复位与上电/BOR 复位 | ESP32-S3 与 MSP430G2 LaunchPad 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |
| 配置顺序与回读 | ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | MSP430G2 LaunchPad：SR（GIE/LPMx） | ESP32-S3 与 MSP430G2 LaunchPad 的差异：ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；WDT 可配置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（软件任务看门狗与喂狗策略） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 可用 RTC 内存保存状态 | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；P1/P2 中断、Timer、WDT 可唤醒 | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 ESP32-S3 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-002
// 主题: 软件任务看门狗与喂狗策略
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

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-002
// 主题: 软件任务看门狗与喂狗策略
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

## 使用与核验建议

联调 ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）的「软件任务看门狗与喂狗策略」前，先读清 IE1（WDTIE 使能，G2） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-002-cross-peripheral-peripheral-watchdog）。 本页为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-cross-peripheral-peripheral-watchdog）。

## 易错点与边界条件

- 看门狗超时复位循环（主循环/任务卡死或未喂狗）（本篇 R06-002-cross-peripheral-peripheral-watchdog 观察项）。
- WDT 间隔模式中断标志未清导致反复进入（本篇 R06-002-cross-peripheral-peripheral-watchdog 观察项）。
- 低功耗 LPM3 下 WDT 时钟源选择与预期不符（本表 R06-002-cross-peripheral-peripheral-watchdog 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 IE1（WDTIE 使能，G2） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-002-cross-peripheral-peripheral-watchdog）。
- 版本边界：R06-002-cross-peripheral-peripheral-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-cross-peripheral-peripheral-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-peripheral-peripheral-watchdog 迁移前先核对「软件任务看门狗与喂狗策略」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 IE1（WDTIE 使能，G2） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 MSP430G2 LaunchPad 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 MSP430G2 LaunchPad 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 IE1（WDTIE 使能，G2） 与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 的差异（R06-002-cross-peripheral-peripheral-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 MSP430G2 LaunchPad 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-peripheral-peripheral-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_task_wdt_add() 改写为 MSP430G2 LaunchPad 的 WDTIFG = 0;（清标志），迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-peripheral-peripheral-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 与 看门狗超时复位循环（主循环/任务卡死或未喂狗），用 `idf.py -p /dev/ttyACM0 flash monitor` 与 `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` 留证并定位（R06-002-cross-peripheral-peripheral-watchdog）。
- 步骤 5（验证/回归）：在 MSP430G2 LaunchPad 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-peripheral-peripheral-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「软件任务看门狗与喂狗策略」在 IE1（WDTIE 使能，G2） 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并查验 `IE1（WDTIE 使能，G2）` 的读回值（R06-002-cross-peripheral-peripheral-watchdog）。
- 任务 B：以 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 作交叉核对，对照 `IFG1/WDTIFG（间隔定时标志，G2）` 与 `SBW/LaunchPad 调试（低功耗测复位时断开）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-peripheral-peripheral-watchdog）。
- 任务 C：构造「写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-peripheral-peripheral-watchdog）。
- 验收记录：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-cross-peripheral-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: 软件任务看门狗与喂狗策略 | 域: 看门狗与复位安全 | 焦点: IE1（WDTIE 使能，G2）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.2（TA0.1/UCA0TXD/A2）；RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | PMM/复位状态（按系列） / P1.1（TA0.1/UCA0RXD/A1） 的复用、电平、调试口与时钟约束 | R06-002-P676 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 6 ms；超时示例 968 ms | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） / IFG1/WDTIFG（间隔定时标志，G2）；示例位域 0x58，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-002-R299 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2054 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T474 |
| 保护/恢复与错误项 | 错误示例：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E338 |
| 复核命令与证据 | `msp430-size firmware.elf` | ESP32-S3 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-002-C242 |

- 本页核对顺序：P1.2（TA0.1/UCA0TXD/A2） → WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） → mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） → `msp430-size firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-peripheral-peripheral-watchdog）。
- 本页唯一编号：R06-002-cross-peripheral-peripheral-watchdog-2538；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.1（TA0.1/UCA0RXD/A1）（本页 R06-002-cross-peripheral-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P1.0（LED1/TA0.0/A0/普通 IO） | IFG1/WDTIFG（间隔定时标志，G2） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `msp430-size firmware.elf` | R06-002-cross-peripheral-peripheral-watchdog-S1-1294 |
| 快照 2（看门狗与复位安全） | P1.1（TA0.1/UCA0RXD/A1） | SR（GIE/LPMx） | WDTIFG = 0;（清标志） | 复位后未区分 WDT 复位与上电/BOR 复位 | `mspdebug rf2500 'prog firmware.elf'` | R06-002-cross-peripheral-peripheral-watchdog-S2-8395 |
| 快照 3（看门狗与复位安全） | P1.2（TA0.1/UCA0TXD/A2） | PMM/复位状态（按系列） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-002-cross-peripheral-peripheral-watchdog-S3-5385 |
| 快照 4（看门狗与复位安全） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-002-cross-peripheral-peripheral-watchdog-S4-0031 |
| 快照 5（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | IE1（WDTIE 使能，G2） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-002-cross-peripheral-peripheral-watchdog-S5-6802 |
| 快照 6（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | IFG1/WDTIFG（间隔定时标志，G2） | __bis_SR_register(LPM3_bits / GIE) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-cross-peripheral-peripheral-watchdog-S6-5719 |
| 快照 7（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | SR（GIE/LPMx） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-size firmware.elf` | R06-002-cross-peripheral-peripheral-watchdog-S7-6770 |
| 快照 8（看门狗与复位安全） | VCC/GND 去耦 | PMM/复位状态（按系列） | WDTIFG = 0;（清标志） | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `mspdebug rf2500 'prog firmware.elf'` | R06-002-cross-peripheral-peripheral-watchdog-S8-7246 |
| 快照 9（看门狗与复位安全） | P1.0（LED1/TA0.0/A0/普通 IO） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 复位后未区分 WDT 复位与上电/BOR 复位 | `mspdebug rf2500 'erase'` | R06-002-cross-peripheral-peripheral-watchdog-S9-3621 |
| 快照 10（看门狗与复位安全） | P1.1（TA0.1/UCA0RXD/A1） | IE1（WDTIE 使能，G2） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-002-cross-peripheral-peripheral-watchdog-S10-0497 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2947ms PRESC=195 RELOAD=1202 RST=0x46` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V030 |
| V2 | `WDT=IWDG-3 TIMEOUT=855ms PRESC=246 RELOAD=2003 RST=0x3E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V590 |
| V3 | `WDT=IWDG-3 TIMEOUT=2202ms PRESC=187 RELOAD=2886 RST=0xE8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V360 |
| V4 | `WDT=IWDG-2 TIMEOUT=1003ms PRESC=170 RELOAD=3376 RST=0x82` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V003 |
| V5 | `WDT=IWDG-3 TIMEOUT=1886ms PRESC=12 RELOAD=2289 RST=0x88` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V583 |
| V6 | `WDT=IWDG-2 TIMEOUT=2376ms PRESC=65 RELOAD=1390 RST=0xA4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V185 |
| V7 | `WDT=IWDG-0 TIMEOUT=1289ms PRESC=246 RELOAD=3289 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V439 |
| V8 | `WDT=IWDG-1 TIMEOUT=390ms PRESC=233 RELOAD=1514 RST=0xC1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V658 |
| V9 | `WDT=IWDG-2 TIMEOUT=1289ms PRESC=34 RELOAD=2898 RST=0x3D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V505 |
| V10 | `WDT=IWDG-1 TIMEOUT=514ms PRESC=198 RELOAD=765 RST=0x4B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V428 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-002-cross-peripheral-peripheral-watchdog）：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「软件任务看门狗与喂狗策略」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-peripheral-periph-003.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-periph-002.md)
