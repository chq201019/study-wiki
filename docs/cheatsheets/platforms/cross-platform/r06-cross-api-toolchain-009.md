---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：最早截止优先 EDF（ESP32-C3 ↔ MSP430F5529 · R06-009）"
description: "ESP32-C3 ↔ MSP430F5529 工具链命令速查表：最早截止优先 EDF；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：最早截止优先 EDF（ESP32-C3 ↔ MSP430F5529 · R06-009）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-api-toolchain-scheduling

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529（本页 R06-009-cross-api-toolchain-scheduling）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-009-cross-api-toolchain-scheduling）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-009-cross-api-toolchain-scheduling）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-009-cross-api-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：最早截止优先 EDF（本页 R06-009-cross-api-toolchain-scheduling）
- 能力口径 A：ESP32-C3 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-009-cross-api-toolchain-scheduling）
- 能力口径 B：MSP430F5529 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-009-cross-api-toolchain-scheduling）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R06-009-cross-api-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-009-cross-api-toolchain-scheduling）
- 本页编号：R06-009-cross-api-toolchain-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-C3 ↔ MSP430F5529**：本页比较 ESP32-C3 与 MSP430F5529 在「最早截止优先 EDF」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本篇编号 R06-009-cross-api-toolchain-scheduling；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-009-cross-api-toolchain-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） 与 msp430-size firmware.elf（RAM 预算） 分别来自两侧，不能混用外设实例名（本表 R06-009-cross-api-toolchain-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；GPIO8（strapping，I2C SDA 常用）；MSP430F5529：Backchannel UART（LaunchPad 串口日志）；逻辑分析仪（中断/任务周期抖动）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-009-cross-api-toolchain-scheduling）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；MSP430F5529：RTCCTL01/RTCCTL0（RTC 唤醒，按系列）；P1IFG/P2IFG（事件输入）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件比对复位值与保留位（本表 R06-009-cross-api-toolchain-scheduling）。
5. **API/命令与工具链对照**：ESP32-C3：esp_cpu_get_cycle_count()；vTaskDelay()；命令 `idf.py size-components`；MSP430F5529：__bis_SR_register(LPM3_bits / GIE)；__bic_SR_register_on_exit(LPM3_bits)；命令 `mspdebug tilib 'prog firmware.elf'`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-009-cross-api-toolchain-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「最早截止优先 EDF」维度并列出 ESP32-C3 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 MSP430F5529 侧两份最小示例，查验卡/快照/示例向量均带 R06-009-cross-api-toolchain-scheduling 定位码；先查验 esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） 与 msp430-size firmware.elf（RAM 预算） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-009-cross-api-toolchain-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-009-cross-api-toolchain-scheduling）。
8. **模块接线、探针与保护对照**：ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；MSP430F5529：USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-009-cross-api-toolchain-scheduling）。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；MSP430F5529：PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py --version` 与 MSP430F5529 的 `mspdebug tilib 'erase'` 留证（本篇 R06-009-cross-api-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；MSP430F5529：周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获；栈与堆预算按 128 KB Flash，8 KB RAM（F5529）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-009-cross-api-toolchain-scheduling）。
11. **从 ESP32-C3 迁到 MSP430F5529 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-009-cross-api-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-cross-api-toolchain-scheduling；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，MSP430F5529 根据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-009-cross-api-toolchain-scheduling）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py size-components | MSP430F5529：mspdebug tilib 'prog firmware.elf' | ESP32-C3 与 MSP430F5529 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |
| 目标配置/编译 | ESP32-C3：idf.py --version | MSP430F5529：mspdebug tilib 'erase' | ESP32-C3 与 MSP430F5529 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；栈与堆预算按 128 KB Flash，8 KB RAM（F5529）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |
| 烧录/固件下载 | ESP32-C3：idf.py set-target esp32c3 | MSP430F5529：msp430-objdump -d firmware.elf / grep -A8 TA0CTL | ESP32-C3 与 MSP430F5529 的差异：高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配；F5528 为 128 KB/8 KB（USB 引脚数不同） 严格评估，避免 printf/浮点大缓冲；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py menuconfig | MSP430F5529：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c | ESP32-C3 与 MSP430F5529 的差异：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；MSP430F5529 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py build | MSP430F5529：msp430-objcopy -O ihex firmware.elf firmware.hex | ESP32-C3 与 MSP430F5529 的差异：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（最早截止优先 EDF）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（最早截止优先 EDF） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；C3 低功耗电流与 GPIO 保持配置需按 TRM 设置 | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；通过 SR 位进入 | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 ESP32-C3 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-009 · ESP32-C3 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 最早截止优先 EDF | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-009 scheduling esp32-c3 done'
```

### MSP430F5529 侧片段

```bash
# R06-009 · MSP430F5529 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 最早截止优先 EDF | 适用: MSP-EXP430F5529LP LaunchPad
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-009 scheduling msp430f5529 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）的「最早截止优先 EDF」时，把 P1.0 任务心跳/LED 测试点 作为入口、msp430-size firmware.elf（RAM 预算） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-009-cross-api-toolchain-scheduling）。 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-cross-api-toolchain-scheduling）。

## 易错点与边界条件

- PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）（本表 R06-009-cross-api-toolchain-scheduling 观察项）。
- 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标（本篇 R06-009-cross-api-toolchain-scheduling 观察项）。
- 调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行（本表 R06-009-cross-api-toolchain-scheduling 观察项）。
- 复现边界：R06-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-009-cross-api-toolchain-scheduling）。
- 版本边界：R06-009-cross-api-toolchain-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-009-cross-api-toolchain-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-009-cross-api-toolchain-scheduling 迁移前先核对「最早截止优先 EDF」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P1.0 任务心跳/LED 测试点 与 msp430-size firmware.elf（RAM 预算）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P1.0 任务心跳/LED 测试点 与 msp430-size firmware.elf（RAM 预算） 的差异（R06-009-cross-api-toolchain-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-009-cross-api-toolchain-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 esp_cpu_get_cycle_count() 改写为 MSP430F5529 的 __bis_SR_register(LPM3_bits / GIE)，迁移任务/队列/信号量/定时器与配置宏（R06-009-cross-api-toolchain-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） 与 PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW），用 `idf.py size-components` 与 `mspdebug tilib 'prog firmware.elf'` 留证并定位（R06-009-cross-api-toolchain-scheduling）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-009-cross-api-toolchain-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「最早截止优先 EDF」在 P1.0 任务心跳/LED 测试点 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并复核 `P1IFG/P2IFG（事件输入）` 的读回值（R06-009-cross-api-toolchain-scheduling）。
- 任务 B：以 msp430-size firmware.elf（RAM 预算） 作交叉核对，对照 `WDTCTL（调度卡死保护）` 与 `P1.0 任务心跳/LED 测试点` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-api-toolchain-scheduling）。
- 任务 C：构造「mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-api-toolchain-scheduling）。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：调度与实时性（交叉五类）｜R06-009｜本篇 R06-009-cross-api-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-009 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: 最早截止优先 EDF | 域: 调度与实时性 | 焦点: P1.0 任务心跳/LED 测试点
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0 任务心跳/LED 测试点；逻辑分析仪（中断/任务周期抖动） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） / Backchannel UART（LaunchPad 串口日志） 的复用、电平、调试口与时钟约束 | R06-009-P074 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 8 ms；超时示例 2613 ms | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE / TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）；示例位域 0x66，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-009-R933 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1944 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T886 |
| 保护/恢复与错误项 | 错误示例：事件驱动中未清 P1IFG 导致反复唤醒耗电；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E786 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | ESP32-C3 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-009-C529 |

- 本页核对顺序：P1.0 任务心跳/LED 测试点 → FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE → 事件驱动中未清 P1IFG 导致反复唤醒耗电 → `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-api-toolchain-scheduling）。
- 本页唯一编号：R06-009-cross-api-toolchain-scheduling-2423；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 Backchannel UART（LaunchPad 串口日志）（本页 R06-009-cross-api-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | P1OUT ^= BIT0;（心跳） | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-009-cross-api-toolchain-scheduling-S1-5763 |
| 快照 2（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | msp430-size firmware.elf（RAM 预算） | RAM 不足导致任务栈/堆溢出 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-009-cross-api-toolchain-scheduling-S2-1697 |
| 快照 3（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | vTaskDelay() / vTaskDelayUntil() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-size firmware.elf` | R06-009-cross-api-toolchain-scheduling-S3-1136 |
| 快照 4（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | xTaskGetTickCount() | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `mspdebug tilib 'prog firmware.elf'` | R06-009-cross-api-toolchain-scheduling-S4-5606 |
| 快照 5（调度与实时性） | P1.0 任务心跳/LED 测试点 | P1IFG/P2IFG（事件输入） | uxTaskGetStackHighWaterMark() | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `mspdebug tilib 'erase'` | R06-009-cross-api-toolchain-scheduling-S5-4420 |
| 快照 6（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | WDTCTL（调度卡死保护） | __bis_SR_register(LPM3_bits / GIE) | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-009-cross-api-toolchain-scheduling-S6-0945 |
| 快照 7（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | __bic_SR_register_on_exit(LPM3_bits) | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-009-cross-api-toolchain-scheduling-S7-7509 |
| 快照 8（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | TA0CTL = TASSEL_1 / MC_1 / TACLR; | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-009-cross-api-toolchain-scheduling-S8-8797 |
| 快照 9（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | P1OUT ^= BIT0;（心跳） | RAM 不足导致任务栈/堆溢出 | `msp430-size firmware.elf` | R06-009-cross-api-toolchain-scheduling-S9-4592 |
| 快照 10（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | msp430-size firmware.elf（RAM 预算） | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `mspdebug tilib 'prog firmware.elf'` | R06-009-cross-api-toolchain-scheduling-S10-4188 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=32ms JITTER=169us LOAD=91% SWITCH=27us DL=0x53` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V461 |
| V2 | `PERIOD=19ms JITTER=127us LOAD=91% SWITCH=9us DL=0xD5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V146 |
| V3 | `PERIOD=27ms JITTER=17us LOAD=13% SWITCH=11us DL=0xFE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V696 |
| V4 | `PERIOD=17ms JITTER=109us LOAD=75% SWITCH=12us DL=0x37` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V595 |
| V5 | `PERIOD=9ms JITTER=141us LOAD=16% SWITCH=11us DL=0x0E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V047 |
| V6 | `PERIOD=41ms JITTER=62us LOAD=45% SWITCH=30us DL=0xF4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V689 |
| V7 | `PERIOD=12ms JITTER=131us LOAD=34% SWITCH=16us DL=0x4A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V626 |
| V8 | `PERIOD=31ms JITTER=10us LOAD=50% SWITCH=3us DL=0x6B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V143 |
| V9 | `PERIOD=10ms JITTER=66us LOAD=7% SWITCH=6us DL=0x70` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V257 |
| V10 | `PERIOD=16ms JITTER=73us LOAD=70% SWITCH=25us DL=0x28` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V161 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-009-cross-api-toolchain-scheduling）：适用 ESP32-C3 ↔ MSP430F5529，主题「最早截止优先 EDF」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-api-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-cross-api-toolchain-009.md)
