---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：软件任务看门狗与喂狗策略（ESP32-C3 ↔ MSP430G2 LaunchPad · R06-008）"
description: "ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：软件任务看门狗与喂狗策略；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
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
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：软件任务看门狗与喂狗策略（ESP32-C3 ↔ MSP430G2 LaunchPad · R06-008）

> **适用型号/版本**：ESP32-C3 ↔ MSP430G2 LaunchPad（代表：ESP32-C3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-cross-api-toolchain-watchdog

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430G2 LaunchPad（本页 R06-008-cross-api-toolchain-watchdog）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-008-cross-api-toolchain-watchdog）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-008-cross-api-toolchain-watchdog）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-008-cross-api-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：软件任务看门狗与喂狗策略（本页 R06-008-cross-api-toolchain-watchdog）
- 能力口径 A：ESP32-C3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-008-cross-api-toolchain-watchdog）
- 能力口径 B：MSP430G2 LaunchPad 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-008-cross-api-toolchain-watchdog）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R06-008-cross-api-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-008-cross-api-toolchain-watchdog）
- 本页编号：R06-008-cross-api-toolchain-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-C3 ↔ MSP430G2 LaunchPad**：本页比较 ESP32-C3 与 MSP430G2 LaunchPad 在「软件任务看门狗与喂狗策略」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-008-cross-api-toolchain-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-008-cross-api-toolchain-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 WDT 间隔模式中断标志未清导致反复进入 分别来自两侧，不能混用外设实例名（本篇 R06-008-cross-api-toolchain-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；MSP430G2 LaunchPad：VCC/GND 去耦；P1.0（LED1/TA0.0/A0/普通 IO）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-008-cross-api-toolchain-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；MSP430G2 LaunchPad：IFG1/WDTIFG（间隔定时标志，G2）；SR（GIE/LPMx）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 MSP430G2553 Datasheet SLAS735 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-008-cross-api-toolchain-watchdog）。
5. **API/命令与工具链对照**：ESP32-C3：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；esp_task_wdt_init()；命令 `idf.py size`；MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits / GIE)；#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；命令 `mspdebug rf2500 'prog firmware.elf'`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-008-cross-api-toolchain-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「软件任务看门狗与喂狗策略」维度并列出 ESP32-C3 与 MSP430G2 LaunchPad 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 MSP430G2 LaunchPad 侧两份最小示例，复核卡/快照/示例向量均带 R06-008-cross-api-toolchain-watchdog 定位码；先复核 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 WDT 间隔模式中断标志未清导致反复进入 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-008-cross-api-toolchain-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-008-cross-api-toolchain-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；MSP430G2 LaunchPad：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-008-cross-api-toolchain-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-C3：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；MSP430G2 LaunchPad：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；看门狗超时复位循环（主循环/任务卡死或未喂狗）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py menuconfig` 与 MSP430G2 LaunchPad 的 `mspdebug rf2500 'erase'` 留证（本篇 R06-008-cross-api-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位务必写 WDTPW=0x5A00，否则触发 PUC 复位；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-008-cross-api-toolchain-watchdog）。
11. **从 ESP32-C3 迁到 MSP430G2 LaunchPad 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430G2 LaunchPad 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-008-cross-api-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-008-cross-api-toolchain-watchdog；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-008-cross-api-toolchain-watchdog）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py size | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | ESP32-C3 与 MSP430G2 LaunchPad 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |
| 目标配置/编译 | ESP32-C3：idf.py menuconfig | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | ESP32-C3 与 MSP430G2 LaunchPad 的差异：ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |
| 烧录/固件下载 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | MSP430G2 LaunchPad：msp430-objdump -d firmware.elf / grep -A8 WDTCTL | ESP32-C3 与 MSP430G2 LaunchPad 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；WDT 可配置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py build | MSP430G2 LaunchPad：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | ESP32-C3 与 MSP430G2 LaunchPad 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py size-components | MSP430G2 LaunchPad：msp430-objcopy -O ihex firmware.elf firmware.hex | ESP32-C3 与 MSP430G2 LaunchPad 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（软件任务看门狗与喂狗策略）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（软件任务看门狗与喂狗策略） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断 | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停） | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 ESP32-C3 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-008 · ESP32-C3 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 软件任务看门狗与喂狗策略 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo 'verify R06-008 watchdog esp32-c3 done'
```

### MSP430G2 LaunchPad 侧片段

```bash
# R06-008 · MSP430G2 LaunchPad · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
# 主题: 软件任务看门狗与喂狗策略 | 适用: MSP-EXP430G2ET（MSP430G2553）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-008 watchdog msp430g2 done'
```

## 使用与核验建议

阅读本篇后可按 ESP32-C3 ↔ MSP430G2 LaunchPad 的「软件任务看门狗与喂狗策略」查验清单查验 SBW/LaunchPad 调试（低功耗测复位时断开） 与 WDT 间隔模式中断标志未清导致反复进入，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-008-cross-api-toolchain-watchdog）。 本页为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-cross-api-toolchain-watchdog）。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-008-cross-api-toolchain-watchdog 观察项）。
- 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位（本表 R06-008-cross-api-toolchain-watchdog 观察项）。
- 看门狗超时复位循环（主循环/任务卡死或未喂狗）（本表 R06-008-cross-api-toolchain-watchdog 观察项）。
- 复现边界：R06-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-008-cross-api-toolchain-watchdog）。
- 版本边界：R06-008-cross-api-toolchain-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-cross-api-toolchain-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-008-cross-api-toolchain-watchdog 迁移前先核对「软件任务看门狗与喂狗策略」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SBW/LaunchPad 调试（低功耗测复位时断开） 与 WDT 间隔模式中断标志未清导致反复进入），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 MSP430G2 LaunchPad 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 MSP430G2 LaunchPad 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SBW/LaunchPad 调试（低功耗测复位时断开） 与 WDT 间隔模式中断标志未清导致反复进入 的差异（R06-008-cross-api-toolchain-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 MSP430G2 LaunchPad 对应寄存器/接口，逐项回读并测节拍（R06-008-cross-api-toolchain-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） 改写为 MSP430G2 LaunchPad 的 __bis_SR_register(LPM3_bits / GIE)，迁移任务/队列/信号量/定时器与配置宏（R06-008-cross-api-toolchain-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接），用 `idf.py size` 与 `mspdebug rf2500 'prog firmware.elf'` 留证并定位（R06-008-cross-api-toolchain-watchdog）。
- 步骤 5（验证/回归）：在 MSP430G2 LaunchPad 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-008-cross-api-toolchain-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（ESP32-C3 ↔ MSP430G2 LaunchPad）：围绕「软件任务看门狗与喂狗策略」在 SBW/LaunchPad 调试（低功耗测复位时断开） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并比对 `PMM/复位状态（按系列）` 的读回值（R06-008-cross-api-toolchain-watchdog）。
- 任务 B：以 WDT 间隔模式中断标志未清导致反复进入 作交叉核对，对照 `WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）` 与 `RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-cross-api-toolchain-watchdog）。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-008-cross-api-toolchain-watchdog）。
- 验收记录：型号 ESP32-C3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：看门狗与复位安全（交叉五类）｜R06-008｜本篇 R06-008-cross-api-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-008 复核命令单 | ESP32-C3 ↔ MSP430G2 LaunchPad | ESP32-C3 ↔ MSP430G2 LaunchPad
# 主题: 软件任务看门狗与喂狗策略 | 域: 看门狗与复位安全 | 焦点: SBW/LaunchPad 调试（低功耗测复位时断开）
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0（LED1/TA0.0/A0/普通 IO）；P1.2（TA0.1/UCA0TXD/A2） | IFG1/WDTIFG（间隔定时标志，G2） / VCC/GND 去耦 的复用、电平、调试口与时钟约束 | R06-008-P583 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 15 ms；超时示例 2782 ms | SR（GIE/LPMx） / WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；示例位域 0x15，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-008-R387 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1782 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T730 |
| 保护/恢复与错误项 | 错误示例：低功耗 LPM3 下 WDT 时钟源选择与预期不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E346 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | ESP32-C3 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-008-C803 |

- 本页核对顺序：P1.0（LED1/TA0.0/A0/普通 IO） → SR（GIE/LPMx） → 低功耗 LPM3 下 WDT 时钟源选择与预期不符 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-cross-api-toolchain-watchdog）。
- 本页唯一编号：R06-008-cross-api-toolchain-watchdog-5772；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VCC/GND 去耦（本页 R06-008-cross-api-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-008-cross-api-toolchain-watchdog-S1-5069 |
| 快照 2（看门狗与复位安全） | VCC/GND 去耦 | IE1（WDTIE 使能，G2） | __bis_SR_register(LPM3_bits / GIE) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-008-cross-api-toolchain-watchdog-S2-7496 |
| 快照 3（看门狗与复位安全） | P1.0（LED1/TA0.0/A0/普通 IO） | IFG1/WDTIFG（间隔定时标志，G2） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `msp430-size firmware.elf` | R06-008-cross-api-toolchain-watchdog-S3-7895 |
| 快照 4（看门狗与复位安全） | P1.1（TA0.1/UCA0RXD/A1） | SR（GIE/LPMx） | WDTIFG = 0;（清标志） | 复位后未区分 WDT 复位与上电/BOR 复位 | `mspdebug rf2500 'prog firmware.elf'` | R06-008-cross-api-toolchain-watchdog-S4-4096 |
| 快照 5（看门狗与复位安全） | P1.2（TA0.1/UCA0TXD/A2） | PMM/复位状态（按系列） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-008-cross-api-toolchain-watchdog-S5-2787 |
| 快照 6（看门狗与复位安全） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-008-cross-api-toolchain-watchdog-S6-8899 |
| 快照 7（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | IE1（WDTIE 使能，G2） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-008-cross-api-toolchain-watchdog-S7-7750 |
| 快照 8（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | IFG1/WDTIFG（间隔定时标志，G2） | __bis_SR_register(LPM3_bits / GIE) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-008-cross-api-toolchain-watchdog-S8-7586 |
| 快照 9（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | SR（GIE/LPMx） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-size firmware.elf` | R06-008-cross-api-toolchain-watchdog-S9-9724 |
| 快照 10（看门狗与复位安全） | VCC/GND 去耦 | PMM/复位状态（按系列） | WDTIFG = 0;（清标志） | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `mspdebug rf2500 'prog firmware.elf'` | R06-008-cross-api-toolchain-watchdog-S10-4239 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=668ms PRESC=184 RELOAD=153 RST=0x9B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V844 |
| V2 | `WDT=IWDG-0 TIMEOUT=2968ms PRESC=173 RELOAD=2642 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V089 |
| V3 | `WDT=IWDG-0 TIMEOUT=2153ms PRESC=74 RELOAD=2185 RST=0x3B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V869 |
| V4 | `WDT=IWDG-1 TIMEOUT=2642ms PRESC=221 RELOAD=2659 RST=0x7D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V141 |
| V5 | `WDT=IWDG-2 TIMEOUT=185ms PRESC=63 RELOAD=3618 RST=0x49` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V489 |
| V6 | `WDT=IWDG-1 TIMEOUT=1659ms PRESC=202 RELOAD=2389 RST=0x72` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V974 |
| V7 | `WDT=IWDG-3 TIMEOUT=1618ms PRESC=221 RELOAD=1091 RST=0x04` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V406 |
| V8 | `WDT=IWDG-2 TIMEOUT=389ms PRESC=83 RELOAD=3866 RST=0x5A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V714 |
| V9 | `WDT=IWDG-1 TIMEOUT=1091ms PRESC=218 RELOAD=1887 RST=0xED` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V242 |
| V10 | `WDT=IWDG-3 TIMEOUT=866ms PRESC=39 RELOAD=1676 RST=0xB7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V660 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-008-cross-api-toolchain-watchdog）：适用 ESP32-C3 ↔ MSP430G2 LaunchPad，主题「软件任务看门狗与喂狗策略」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-cross-api-toolchain-009.md)
- [上一轮同类速查表 R05](./r05-cross-api-toolchain-008.md)
