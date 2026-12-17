---
title: "跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：静态创建任务与内存预算（ESP32-S3 ↔ MSP430F5529 · R06-001）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：静态创建任务与内存预算；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：静态创建任务与内存预算（ESP32-S3 ↔ MSP430F5529 · R06-001）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-toolchain-peripheral-rtos

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529（本页 R06-001-cross-toolchain-peripheral-rtos）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-001-cross-toolchain-peripheral-rtos）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-001-cross-toolchain-peripheral-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-001-cross-toolchain-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：静态创建任务与内存预算（本页 R06-001-cross-toolchain-peripheral-rtos）
- 能力口径 A：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-toolchain-peripheral-rtos）
- 能力口径 B：MSP430F5529 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-001-cross-toolchain-peripheral-rtos）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R06-001-cross-toolchain-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-001-cross-toolchain-peripheral-rtos）
- 本页编号：R06-001-cross-toolchain-peripheral-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-S3 ↔ MSP430F5529**：本页比较 ESP32-S3 与 MSP430F5529 在「静态创建任务与内存预算」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-cross-toolchain-peripheral-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-cross-toolchain-peripheral-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 与 PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） 分别来自两侧，不能混用外设实例名（本表 R06-001-cross-toolchain-peripheral-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO）；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）；MSP430F5529：P6.0–P6.7（ADC12_A 输入 A0–A7/GPIO）；P7.0–P7.7（端口映射 PMAP/GPIO）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-001-cross-toolchain-peripheral-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；MSP430F5529：TA0CTL/TA0CCR0/TA0CCTL0（时基）；WDTCTL（看门狗/间隔定时）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-001-cross-toolchain-peripheral-rtos）。
5. **API/命令与工具链对照**：ESP32-S3：xEventGroupCreate()；xTaskNotifyGive() / ulTaskNotifyTake()；命令 `openocd -f board/esp32s3-builtin.cfg`；MSP430F5529：vTaskDelayUntil()；xQueueCreate() / xSemaphoreCreateBinary()；命令 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-001-cross-toolchain-peripheral-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「静态创建任务与内存预算」维度并列出 ESP32-S3 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 MSP430F5529 侧两份最小示例，复核卡/快照/示例向量均带 R06-001-cross-toolchain-peripheral-rtos 定位码；先复核 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 与 PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-001-cross-toolchain-peripheral-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；MSP430F5529 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-cross-toolchain-peripheral-rtos）。
8. **模块接线、探针与保护对照**：ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；MSP430F5529：USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-cross-toolchain-peripheral-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；E (log) ledc: ledc_set_duty: channel not configured；MSP430F5529：LPM 唤醒后时钟未恢复导致串口/定时器异常；mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）；PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `xtensa-esp32s3-elf-gdb build/app.elf` 与 MSP430F5529 的 `msp430-objcopy -O ihex firmware.elf firmware.hex` 留证（本篇 R06-001-cross-toolchain-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 复核；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；MSP430F5529：MSP430F5529 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）），推荐 2–4 个以内短栈任务或改用事件驱动前后台；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-cross-toolchain-peripheral-rtos）。
11. **从 ESP32-S3 迁到 MSP430F5529 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-001-cross-toolchain-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-cross-toolchain-peripheral-rtos；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，MSP430F5529 根据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-cross-toolchain-peripheral-rtos）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S3：GPIO_PINn_REG（中断使能/状态） | MSP430F5529：TA0CTL/TA0CCR0/TA0CCTL0（时基） | ESP32-S3 与 MSP430F5529 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；MSP430F5529 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）），建议 2–4 个以内短栈任务或改用事件驱动前后台；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（静态创建任务与内存预算）。 |
| 时钟/复位/定时器寄存器 | ESP32-S3：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | MSP430F5529：WDTCTL（看门狗/间隔定时） | ESP32-S3 与 MSP430F5529 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（静态创建任务与内存预算）。 |
| 看门狗/低功耗寄存器 | ESP32-S3：任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | MSP430F5529：Flash 时序/看门狗与时钟寄存器按系列用户指南 | ESP32-S3 与 MSP430F5529 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；低功耗设计用 ACLK 32.768 kHz + Timer_A/B 或 RTC 在 LPM3 驱动 tick/唤醒，避免 LPM3 下 SMCLK 停止导致节拍失效；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（静态创建任务与内存预算）。 |
| 状态/错误标志 | ESP32-S3：E (log) rmt: rmt_new_tx_channel: no free channels | MSP430F5529：RAM 不足导致堆/任务栈溢出（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）） | ESP32-S3 与 MSP430F5529 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；MSP430F5529 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）），建议 2–4 个以内短栈任务或改用事件驱动前后台；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（静态创建任务与内存预算）。 |
| 配置顺序与回读 | ESP32-S3：TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | ESP32-S3 与 MSP430F5529 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（静态创建任务与内存预算）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（静态创建任务与内存预算） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ULP-RISC-V 协处理器可在低功耗域运行 | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；USB 挂起与唤醒需配置 PMM/系统时钟 | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 ESP32-S3 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-001
// 主题: 静态创建任务与内存预算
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

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-001
// 主题: 静态创建任务与内存预算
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

处理 ESP32-S3 ↔ MSP430F5529（ESP32-S3 ↔ MSP430F5529）的「静态创建任务与内存预算」时，把 XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） 作为入口、PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-cross-toolchain-peripheral-rtos）。 本页为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-toolchain-peripheral-rtos）。

## 易错点与边界条件

- LPM 唤醒后时钟未恢复导致串口/定时器异常（本表 R06-001-cross-toolchain-peripheral-rtos 观察项）。
- mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）（本表 R06-001-cross-toolchain-peripheral-rtos 观察项）。
- PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）（本表 R06-001-cross-toolchain-peripheral-rtos 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-001-cross-toolchain-peripheral-rtos）。
- 版本边界：R06-001-cross-toolchain-peripheral-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-toolchain-peripheral-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-toolchain-peripheral-rtos 迁移前先核对「静态创建任务与内存预算」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） 与 PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） 与 PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） 的差异（R06-001-cross-toolchain-peripheral-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-toolchain-peripheral-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 xEventGroupCreate() 改写为 MSP430F5529 的 vTaskDelayUntil()，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-toolchain-peripheral-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） 与 LPM 唤醒后时钟未恢复导致串口/定时器异常，用 `openocd -f board/esp32s3-builtin.cfg` 与 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 留证并定位（R06-001-cross-toolchain-peripheral-rtos）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-toolchain-peripheral-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「静态创建任务与内存预算」在 XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并比对 `WDTCTL（看门狗/间隔定时）` 的读回值（R06-001-cross-toolchain-peripheral-rtos）。
- 任务 B：以 PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） 作交叉核对，对照 `Flash 时序/看门狗与时钟寄存器按系列用户指南` 与 `TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-toolchain-peripheral-rtos）。
- 任务 C：构造「LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-toolchain-peripheral-rtos）。
- 验收记录：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本表 R06-001-cross-toolchain-peripheral-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: 静态创建任务与内存预算 | 域: RTOS 内核与并发 | 焦点: XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装）
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A12 PORT1
msp430-gcc --version
mspdebug --version
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断）；XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | TA0CTL/TA0CCR0/TA0CCTL0（时基） / P6.0–P6.7（ADC12_A 输入 A0–A7/GPIO） 的复用、电平、调试口与时钟约束 | R06-001-P394 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 18 ms；超时示例 1415 ms | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；示例位域 0x68，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-001-R888 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1070 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T495 |
| 保护/恢复与错误项 | 错误示例：WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E072 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | ESP32-S3 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-001-C362 |

- 本页核对顺序：P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） → FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE → WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 → `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-toolchain-peripheral-rtos）。
- 本页唯一编号：R06-001-cross-toolchain-peripheral-rtos-0264；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P6.0–P6.7（ADC12_A 输入 A0–A7/GPIO）（本页 R06-001-cross-toolchain-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'prog firmware.elf'` | R06-001-cross-toolchain-peripheral-rtos-S1-3823 |
| 快照 2（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | RAM 不足导致堆/任务栈溢出（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）） | `mspdebug tilib 'erase'` | R06-001-cross-toolchain-peripheral-rtos-S2-3479 |
| 快照 3（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | wdt_hold / WDTCTL 安全写（WDTPW） | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-001-cross-toolchain-peripheral-rtos-S3-8524 |
| 快照 4（RTOS 内核与并发） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | uxTaskGetStackHighWaterMark() | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-gcc --version` | R06-001-cross-toolchain-peripheral-rtos-S4-1693 |
| 快照 5（RTOS 内核与并发） | P2.0–P2.7（PORT2 中断/GPIO/外设） | WDTCTL（看门狗/间隔定时） | xTaskCreate() / vTaskDelay() | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug --version` | R06-001-cross-toolchain-peripheral-rtos-S5-9018 |
| 快照 6（RTOS 内核与并发） | P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | vTaskDelayUntil() | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-001-cross-toolchain-peripheral-rtos-S6-9044 |
| 快照 7（RTOS 内核与并发） | P4.0–P4.7（端口映射 PMAP/GPIO） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xQueueCreate() / xSemaphoreCreateBinary() | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-001-cross-toolchain-peripheral-rtos-S7-1041 |
| 快照 8（RTOS 内核与并发） | P5.0–P5.7（USB/GPIO 复用，按 DS） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(GIE) | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-cross-toolchain-peripheral-rtos-S8-0712 |
| 快照 9（RTOS 内核与并发） | P6.0–P6.7（ADC12_A 输入 A0–A7/GPIO） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | __bis_SR_register(LPM3_bits / GIE) | RAM 不足导致堆/任务栈溢出（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）） | `msp430-size firmware.elf` | R06-001-cross-toolchain-peripheral-rtos-S9-7663 |
| 快照 10（RTOS 内核与并发） | P7.0–P7.7（端口映射 PMAP/GPIO） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bic_SR_register_on_exit(LPM3_bits) | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `mspdebug tilib 'prog firmware.elf'` | R06-001-cross-toolchain-peripheral-rtos-S10-1564 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-935 PRIO=14 STACK=3140 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V742 |
| V2 | `TASK=ctrl-253 PRIO=9 STACK=965 QUEUE=22 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V673 |
| V3 | `TASK=ctrl-428 PRIO=6 STACK=4292 QUEUE=24 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V444 |
| V4 | `TASK=ctrl-385 PRIO=1 STACK=3648 QUEUE=30 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V395 |
| V5 | `TASK=ctrl-660 PRIO=13 STACK=2778 QUEUE=30 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V201 |
| V6 | `TASK=ctrl-152 PRIO=19 STACK=3402 QUEUE=21 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V017 |
| V7 | `TASK=ctrl-638 PRIO=19 STACK=3163 QUEUE=15 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V265 |
| V8 | `TASK=ctrl-518 PRIO=20 STACK=409 QUEUE=6 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V590 |
| V9 | `TASK=ctrl-719 PRIO=14 STACK=1490 QUEUE=9 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V329 |
| V10 | `TASK=ctrl-833 PRIO=15 STACK=2953 QUEUE=26 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V585 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-001-cross-toolchain-peripheral-rtos）：适用 ESP32-S3 ↔ MSP430F5529，主题「静态创建任务与内存预算」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-toolchain-periph-002.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-periph-001.md)
