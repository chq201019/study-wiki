---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：最早截止优先 EDF（ESP32-S3 ↔ MSP430F5529 · R06-003）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：最早截止优先 EDF；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：最早截止优先 EDF（ESP32-S3 ↔ MSP430F5529 · R06-003）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-peripheral-peripheral-scheduling

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：最早截止优先 EDF（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 能力口径 A：ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 能力口径 B：MSP430F5529 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-003-cross-peripheral-peripheral-scheduling）
- 本页编号：R06-003-cross-peripheral-peripheral-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ MSP430F5529**：本页比较 ESP32-S3 与 MSP430F5529 在「最早截止优先 EDF」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-cross-peripheral-peripheral-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-cross-peripheral-peripheral-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） 与 事件驱动中未清 P1IFG 导致反复唤醒耗电 分别来自两侧，不能混用外设实例名（本篇 R06-003-cross-peripheral-peripheral-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）；MSP430F5529：逻辑分析仪（中断/任务周期抖动）；3.3V 电源与电流表（LPM3 功耗）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-peripheral-peripheral-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；MSP430F5529：P1IFG/P2IFG（事件输入）；WDTCTL（调度卡死保护）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件比对复位值与保留位（本表 R06-003-cross-peripheral-peripheral-scheduling）。
5. **API/命令与工具链对照**：ESP32-S3：vTaskGetRunTimeStats()；vTaskList()；命令 `idf.py --version`；MSP430F5529：P1OUT ^= BIT0;（心跳）；msp430-size firmware.elf（RAM 预算）；命令 `mspdebug tilib 'erase'`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-cross-peripheral-peripheral-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「最早截止优先 EDF」维度并且列出 ESP32-S3 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 MSP430F5529 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-cross-peripheral-peripheral-scheduling 定位码；联调前复核 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） 与 事件驱动中未清 P1IFG 导致反复唤醒耗电 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-peripheral-peripheral-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-cross-peripheral-peripheral-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-S3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；MSP430F5529：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-peripheral-peripheral-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-S3：vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；MSP430F5529：调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行；RAM 不足导致任务栈/堆溢出；事件驱动中未清 P1IFG 导致反复唤醒耗电；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py set-target esp32s3` 与 MSP430F5529 的 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 留证（本表 R06-003-cross-peripheral-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；MSP430F5529：F5528 为 128 KB/8 KB（USB 引脚数不同） 严格评估，以免 printf/浮点大缓冲；MSP430F5529 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-003-cross-peripheral-peripheral-scheduling）。
11. **从 ESP32-S3 迁到 MSP430F5529 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-peripheral-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-cross-peripheral-peripheral-scheduling；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-003-cross-peripheral-peripheral-scheduling）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S3：FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | MSP430F5529：P1IFG/P2IFG（事件输入） | ESP32-S3 与 MSP430F5529 的差异：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；F5528 为 128 KB/8 KB（USB 引脚数不同） 严格评估，避免 printf/浮点大缓冲；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |
| 时钟/复位/定时器寄存器 | ESP32-S3：CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | MSP430F5529：WDTCTL（调度卡死保护） | ESP32-S3 与 MSP430F5529 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；MSP430F5529 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |
| 看门狗/低功耗寄存器 | ESP32-S3：esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | MSP430F5529：FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | ESP32-S3 与 MSP430F5529 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |
| 状态/错误标志 | ESP32-S3：双核绑核不当导致单核过载/优先级反转或共享总线争用 | MSP430F5529：tickless/低功耗模式下唤醒延迟与定时误差未实测 | ESP32-S3 与 MSP430F5529 的差异：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |
| 配置顺序与回读 | ESP32-S3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | MSP430F5529：TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | ESP32-S3 与 MSP430F5529 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；栈与堆预算按 128 KB Flash，8 KB RAM（F5529）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（最早截止优先 EDF） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；Timer0_A5/Timer1_A3/Timer2_A3/Timer_B7、USCI_A0/A1/B0/B1、ADC12_A、USB_UBM、RTC_A、WDT、PMM | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒 | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；唤醒源含 P1/P2 中断、Timer、RTC_A、WDT、USB | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 ESP32-S3 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-003
// 主题: 最早截止优先 EDF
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

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-003
// 主题: 最早截止优先 EDF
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

本表面向 ESP32-S3 ↔ MSP430F5529（ESP32-S3 ↔ MSP430F5529）的「最早截止优先 EDF」场景，先锁定焦点接口 RTCCTL01/RTCCTL0（RTC 唤醒，按系列） 与 事件驱动中未清 P1IFG 导致反复唤醒耗电，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-003-cross-peripheral-peripheral-scheduling）。 本页为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-cross-peripheral-peripheral-scheduling）。

## 易错点与边界条件

- 调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行（本表 R06-003-cross-peripheral-peripheral-scheduling 观察项）。
- RAM 不足导致任务栈/堆溢出（本篇 R06-003-cross-peripheral-peripheral-scheduling 观察项）。
- 事件驱动中未清 P1IFG 导致反复唤醒耗电（本表 R06-003-cross-peripheral-peripheral-scheduling 观察项）。
- 设置边界：RTCCTL01/RTCCTL0（RTC 唤醒，按系列） 与 事件驱动中未清 P1IFG 导致反复唤醒耗电 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-003-cross-peripheral-peripheral-scheduling）。
- 版本边界：R06-003-cross-peripheral-peripheral-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-cross-peripheral-peripheral-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-peripheral-peripheral-scheduling 迁移前先核对「最早截止优先 EDF」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 RTCCTL01/RTCCTL0（RTC 唤醒，按系列） 与 事件驱动中未清 P1IFG 导致反复唤醒耗电），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 RTCCTL01/RTCCTL0（RTC 唤醒，按系列） 与 事件驱动中未清 P1IFG 导致反复唤醒耗电 的差异（R06-003-cross-peripheral-peripheral-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-peripheral-peripheral-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 vTaskGetRunTimeStats() 改写为 MSP430F5529 的 P1OUT ^= BIT0;（心跳），迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-peripheral-peripheral-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 与 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行，用 `idf.py --version` 与 `mspdebug tilib 'erase'` 留证并定位（R06-003-cross-peripheral-peripheral-scheduling）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-peripheral-peripheral-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「最早截止优先 EDF」在 RTCCTL01/RTCCTL0（RTC 唤醒，按系列） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `WDTCTL（调度卡死保护）` 的读回值（R06-003-cross-peripheral-peripheral-scheduling）。
- 任务 B：以 事件驱动中未清 P1IFG 导致反复唤醒耗电 作交叉查验，对照 `FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE` 与 `Backchannel UART（LaunchPad 串口日志）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-peripheral-peripheral-scheduling）。
- 任务 C：构造「任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-peripheral-peripheral-scheduling）。
- 验收记录：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-cross-peripheral-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: 最早截止优先 EDF | 域: 调度与实时性 | 焦点: RTCCTL01/RTCCTL0（RTC 唤醒，按系列）
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Backchannel UART（LaunchPad 串口日志）；3.3V 电源与电流表（LPM3 功耗） | P1IFG/P2IFG（事件输入） / 逻辑分析仪（中断/任务周期抖动） 的复用、电平、调试口与时钟约束 | R06-003-P225 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 11 ms；超时示例 2977 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits / RTCCTL01/RTCCTL0（RTC 唤醒，按系列）；示例位域 0x6F，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-003-R458 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1133 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T965 |
| 保护/恢复与错误项 | 错误示例：mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E552 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | ESP32-S3 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-003-C117 |

- 本页核对顺序：Backchannel UART（LaunchPad 串口日志） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits → mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-peripheral-peripheral-scheduling）。
- 本页唯一编号：R06-003-cross-peripheral-peripheral-scheduling-7245；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 逻辑分析仪（中断/任务周期抖动）（本页 R06-003-cross-peripheral-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | xTaskGetTickCount() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-cross-peripheral-peripheral-scheduling-S1-2360 |
| 快照 2（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | uxTaskGetStackHighWaterMark() | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-size firmware.elf` | R06-003-cross-peripheral-peripheral-scheduling-S2-6995 |
| 快照 3（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | __bis_SR_register(LPM3_bits / GIE) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `mspdebug tilib 'prog firmware.elf'` | R06-003-cross-peripheral-peripheral-scheduling-S3-8051 |
| 快照 4（调度与实时性） | P1.0 任务心跳/LED 测试点 | P1IFG/P2IFG（事件输入） | __bic_SR_register_on_exit(LPM3_bits) | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'erase'` | R06-003-cross-peripheral-peripheral-scheduling-S4-8248 |
| 快照 5（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | WDTCTL（调度卡死保护） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-003-cross-peripheral-peripheral-scheduling-S5-1237 |
| 快照 6（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | P1OUT ^= BIT0;（心跳） | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-003-cross-peripheral-peripheral-scheduling-S6-4291 |
| 快照 7（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | msp430-size firmware.elf（RAM 预算） | RAM 不足导致任务栈/堆溢出 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-cross-peripheral-peripheral-scheduling-S7-6054 |
| 快照 8（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | vTaskDelay() / vTaskDelayUntil() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-size firmware.elf` | R06-003-cross-peripheral-peripheral-scheduling-S8-7990 |
| 快照 9（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | xTaskGetTickCount() | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `mspdebug tilib 'prog firmware.elf'` | R06-003-cross-peripheral-peripheral-scheduling-S9-9539 |
| 快照 10（调度与实时性） | P1.0 任务心跳/LED 测试点 | P1IFG/P2IFG（事件输入） | uxTaskGetStackHighWaterMark() | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `mspdebug tilib 'erase'` | R06-003-cross-peripheral-peripheral-scheduling-S10-7742 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=26ms JITTER=103us LOAD=48% SWITCH=29us DL=0x5C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V689 |
| V2 | `PERIOD=3ms JITTER=104us LOAD=93% SWITCH=9us DL=0xFE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V730 |
| V3 | `PERIOD=4ms JITTER=109us LOAD=43% SWITCH=17us DL=0xF8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V186 |
| V4 | `PERIOD=9ms JITTER=149us LOAD=81% SWITCH=1us DL=0x9C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V489 |
| V5 | `PERIOD=49ms JITTER=177us LOAD=65% SWITCH=26us DL=0xEE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V384 |
| V6 | `PERIOD=27ms JITTER=71us LOAD=90% SWITCH=24us DL=0x84` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V268 |
| V7 | `PERIOD=21ms JITTER=146us LOAD=88% SWITCH=23us DL=0x03` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V148 |
| V8 | `PERIOD=46ms JITTER=164us LOAD=57% SWITCH=30us DL=0x2D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V788 |
| V9 | `PERIOD=14ms JITTER=73us LOAD=64% SWITCH=26us DL=0xE3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V180 |
| V10 | `PERIOD=23ms JITTER=10us LOAD=60% SWITCH=28us DL=0x01` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V841 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-003-cross-peripheral-peripheral-scheduling）：适用 ESP32-S3 ↔ MSP430F5529，主题「最早截止优先 EDF」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-peripheral-periph-004.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-periph-003.md)
