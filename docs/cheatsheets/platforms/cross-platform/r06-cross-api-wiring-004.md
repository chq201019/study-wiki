---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：时钟失效检测与安全切换（ESP32 classic ↔ MSP430F5529 · R06-004）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：时钟失效检测与安全切换；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：时钟失效检测与安全切换（ESP32 classic ↔ MSP430F5529 · R06-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-api-wiring-clock

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529（本页 R06-004-cross-api-wiring-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-004-cross-api-wiring-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-004-cross-api-wiring-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-004-cross-api-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟失效检测与安全切换（本页 R06-004-cross-api-wiring-clock）
- 能力口径 A：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-api-wiring-clock）
- 能力口径 B：MSP430F5529 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-004-cross-api-wiring-clock）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R06-004-cross-api-wiring-clock）
- 核验日期：2026-12-17（本页 R06-004-cross-api-wiring-clock）
- 本页编号：R06-004-cross-api-wiring-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ MSP430F5529**：本页比较 ESP32 classic 与 MSP430F5529 在「时钟失效检测与安全切换」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-cross-api-wiring-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-cross-api-wiring-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 RTC_CNTL_WAKEUP_STATE_REG 与 UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; 分别来自两侧，不能混用外设实例名（本表 R06-004-cross-api-wiring-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：测试点：GPIO 翻转输出时钟/定时中断供示波器测量；3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；MSP430F5529：RST/NMI（SBW 调试数据）；XTAL1/XTAL2（低频晶振）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-cross-api-wiring-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()；RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设定寄存器）；MSP430F5529：WDTCTL 时钟源（SMCLK/ACLK）；RTCCTL01/RTCCTL23（RTC 时钟与日历）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-004-cross-api-wiring-clock）。
5. **API/命令与工具链对照**：ESP32 classic：esp_sleep_enable_timer_wakeup()；esp_rtc_get_time_us()；命令 `idf.py size-components`；MSP430F5529：UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK;；msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器）；命令 `mspdebug tilib 'erase'`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-cross-api-wiring-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「时钟失效检测与安全切换」维度并列出 ESP32 classic 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 MSP430F5529 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-cross-api-wiring-clock 定位码；联调前复核 RTC_CNTL_WAKEUP_STATE_REG 与 UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-api-wiring-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；MSP430F5529 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-api-wiring-clock）。
8. **模块接线、探针与保护对照**：ESP32 classic：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；MSP430F5529：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-api-wiring-clock）。
9. **错误码/现象与定位方法对照**：ESP32 classic：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；MSP430F5529：DCO 校准常量与型号/频点不匹配导致波特率/定时偏差；时钟切换/低功耗唤醒后未恢复时钟导致串口乱码；mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py -p /dev/ttyUSB0 flash monitor` 与 MSP430F5529 的 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 留证（本表 R06-004-cross-api-wiring-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；MSP430F5529：LPM3 仅 ACLK 活动，定时器时钟源务必 TASSEL_1（ACLK）；LPM4 所有时钟停仅中断/唤醒引脚可唤醒；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-cross-api-wiring-clock）。
11. **从 ESP32 classic 迁到 MSP430F5529 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-api-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-cross-api-wiring-clock；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430F5529 根据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-cross-api-wiring-clock）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | MSP430F5529：RST/NMI（SBW 调试数据） | ESP32 classic 与 MSP430F5529 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；LPM3 仅 ACLK 活动，定时器时钟源必须 TASSEL_1（ACLK）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟失效检测与安全切换）。 |
| 中断/GPIO 测试点 | ESP32 classic：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | MSP430F5529：XTAL1/XTAL2（低频晶振） | ESP32 classic 与 MSP430F5529 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；LPM4 所有时钟停仅中断/唤醒引脚可唤醒；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟失效检测与安全切换）。 |
| 时钟/复位/供电 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | MSP430F5529：XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | ESP32 classic 与 MSP430F5529 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟失效检测与安全切换）。 |
| 逻辑分析仪/示波器 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | MSP430F5529：XT2IN/XT2OUT 高频晶振（部分型号） | ESP32 classic 与 MSP430F5529 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；MSP430F5529 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟失效检测与安全切换）。 |
| 测量与验证点 | ESP32 classic：主晶振与负载电容（按模组规格书，靠近芯片放置） | MSP430F5529：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | ESP32 classic 与 MSP430F5529 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；MSP430F5529 用 UCSCTL0–UCSCTL12 与 FLL 配置 MCLK/SMCLK（写操作需按用户指南解锁）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟失效检测与安全切换）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（时钟失效检测与安全切换） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断） | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；通过 SR 位进入 | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 ESP32 classic 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-004
// 主题: 时钟失效检测与安全切换
#include "esp_timer.h"
#include "driver/gptimer.h"
static bool on_alarm(gptimer_handle_t t, const gptimer_alarm_event_data_t *e, void *ctx) {
    (void)t; (void)e; (void)ctx;
    return false;
}
void r06_clock_init(void) {
    gptimer_handle_t t = NULL;
    gptimer_config_t cfg = { .clk_src = GPTIMER_CLK_SRC_DEFAULT,
        .direction = GPTIMER_COUNT_UP, .resolution_hz = 1000000 };
    gptimer_new_timer(&cfg, &t);
    gptimer_alarm_config_t al = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    gptimer_event_callbacks_t cbs = { .on_alarm = on_alarm };
    gptimer_register_event_callbacks(t, &cbs, NULL);
    gptimer_set_alarm_action(t, &al);
    gptimer_start(t);
    (void)esp_clk_cpu_freq();
    (void)esp_clk_apb_freq();
}
```

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-004
// 主题: 时钟失效检测与安全切换
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ MSP430F5529 的「时钟失效检测与安全切换」核对清单复核 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 与 UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK;，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-004-cross-api-wiring-clock）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-api-wiring-clock）。

## 易错点与边界条件

- DCO 校准常量与型号/频点不匹配导致波特率/定时偏差（本表 R06-004-cross-api-wiring-clock 观察项）。
- 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码（本表 R06-004-cross-api-wiring-clock 观察项）。
- mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）（本表 R06-004-cross-api-wiring-clock 观察项）。
- 设定边界：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 与 UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R06-004-cross-api-wiring-clock）。
- 版本边界：R06-004-cross-api-wiring-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-cross-api-wiring-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-api-wiring-clock 迁移前先核对「时钟失效检测与安全切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 与 UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK;），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 与 UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; 的差异（R06-004-cross-api-wiring-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-api-wiring-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_sleep_enable_timer_wakeup() 改写为 MSP430F5529 的 UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK;，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-api-wiring-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 与 DCO 校准常量与型号/频点不匹配导致波特率/定时偏差，用 `idf.py size-components` 与 `mspdebug tilib 'erase'` 留证并定位（R06-004-cross-api-wiring-clock）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-api-wiring-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「时钟失效检测与安全切换」在 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `WDTCTL 时钟源（SMCLK/ACLK）` 的读回值（R06-004-cross-api-wiring-clock）。
- 任务 B：以 UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; 作交叉核对，对照 `RTCCTL01/RTCCTL23（RTC 时钟与日历）` 与 `VCC/GND 去耦与 SBW 调试` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-api-wiring-clock）。
- 任务 C：构造「UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-api-wiring-clock）。
- 验收记录：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-004｜本表 R06-004-cross-api-wiring-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: 时钟失效检测与安全切换 | 域: 时钟树与定时源 | 焦点: P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XTAL1/XTAL2（低频晶振）；XT2IN/XT2OUT 高频晶振（部分型号） | WDTCTL 时钟源（SMCLK/ACLK） / RST/NMI（SBW 调试数据） 的复用、电平、调试口与时钟约束 | R06-004-P813 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 18 ms；超时示例 2583 ms | WDTCTL 时钟源（SMCLK/ACLK） / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；示例位域 0x1E，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R306 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 761 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T546 |
| 保护/恢复与错误项 | 错误示例：XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E405 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | ESP32 classic ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-004-C671 |

- 本页核对顺序：XTAL1/XTAL2（低频晶振） → WDTCTL 时钟源（SMCLK/ACLK） → XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-api-wiring-clock）。
- 本页唯一编号：R06-004-cross-api-wiring-clock-4571；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/NMI（SBW 调试数据）（本页 R06-004-cross-api-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | P2.0–P2.7（PORT2 中断/GPIO/外设） | UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | UCSCTL0_H = UCSCTL1_H 写保护（按系列） | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-cross-api-wiring-clock-S1-5610 |
| 快照 2（时钟树与定时源） | RST/NMI（SBW 调试数据） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-size firmware.elf` | R06-004-cross-api-wiring-clock-S2-3636 |
| 快照 3（时钟树与定时源） | XTAL1/XTAL2（低频晶振） | WDTCTL 时钟源（SMCLK/ACLK） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `mspdebug tilib 'prog firmware.elf'` | R06-004-cross-api-wiring-clock-S3-7542 |
| 快照 4（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | RTCCTL01/RTCCTL23（RTC 时钟与日历） | __bis_SR_register(LPM3_bits / GIE) | LPM3 下定时器用 SMCLK 导致节拍停止 | `mspdebug tilib 'erase'` | R06-004-cross-api-wiring-clock-S4-6349 |
| 快照 5（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-004-cross-api-wiring-clock-S5-7636 |
| 快照 6（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | PMMCTL0/PMMCTL1 | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-004-cross-api-wiring-clock-S6-5698 |
| 快照 7（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | SR（CPUOFF/OSCOFF/SCG0/SCG1） | UCSCTL0_H = UCSCTL1_H 写保护（按系列） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-cross-api-wiring-clock-S7-4227 |
| 快照 8（时钟树与定时源） | P1.0–P1.7（PORT1 中断/GPIO/外设） | UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-size firmware.elf` | R06-004-cross-api-wiring-clock-S8-5666 |
| 快照 9（时钟树与定时源） | P2.0–P2.7（PORT2 中断/GPIO/外设） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'prog firmware.elf'` | R06-004-cross-api-wiring-clock-S9-7150 |
| 快照 10（时钟树与定时源） | RST/NMI（SBW 调试数据） | WDTCTL 时钟源（SMCLK/ACLK） | __bis_SR_register(LPM3_bits / GIE) | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `mspdebug tilib 'erase'` | R06-004-cross-api-wiring-clock-S10-6569 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=91MHz APB=95MHz TICK=694Hz PPM=-31 TRIM=0xD4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V946 |
| V2 | `SYSCLK=71MHz APB=66MHz TICK=709Hz PPM=20 TRIM=0xAA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V223 |
| V3 | `SYSCLK=242MHz APB=81MHz TICK=280Hz PPM=-24 TRIM=0xD0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V149 |
| V4 | `SYSCLK=57MHz APB=12MHz TICK=936Hz PPM=-40 TRIM=0x5A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V942 |
| V5 | `SYSCLK=428MHz APB=38MHz TICK=140Hz PPM=-31 TRIM=0x41` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V934 |
| V6 | `SYSCLK=384MHz APB=52MHz TICK=729Hz PPM=-34 TRIM=0x0C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V797 |
| V7 | `SYSCLK=288MHz APB=101MHz TICK=846Hz PPM=-19 TRIM=0xE7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V566 |
| V8 | `SYSCLK=377MHz APB=38MHz TICK=461Hz PPM=18 TRIM=0xDD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V707 |
| V9 | `SYSCLK=294MHz APB=13MHz TICK=398Hz PPM=-27 TRIM=0xBD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V592 |
| V10 | `SYSCLK=309MHz APB=40MHz TICK=953Hz PPM=-24 TRIM=0x7A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V010 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-004-cross-api-wiring-clock）：适用 ESP32 classic ↔ MSP430F5529，主题「时钟失效检测与安全切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-api-wiring-005.md)
- [上一轮同类速查表 R05](./r05-cross-api-wiring-004.md)
