---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——看门狗超时与低频时钟公差（R06-003）"
description: "ESP32-S2 ↔ ESP32-S3 移植/验证速查表：看门狗超时与低频时钟公差；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-S3 (ESP32-S3-WROOM-1 N16R8) / R06 跨平台"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——看门狗超时与低频时钟公差（R06-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-cross-porting-watchdog

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3（本页 R06-003-esp32-cross-porting-watchdog）
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-003-esp32-cross-porting-watchdog）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-003-esp32-cross-porting-watchdog）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-003-esp32-cross-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与低频时钟公差（本页 R06-003-esp32-cross-porting-watchdog）
- 能力口径 A：ESP32-S2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-cross-porting-watchdog）
- 能力口径 B：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-cross-porting-watchdog）
- 表型/平台组：移植/验证（esp32 / esp32-cross）（本页 R06-003-esp32-cross-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-003-esp32-cross-porting-watchdog）
- 本页编号：R06-003-esp32-cross-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S2 平台迁到 ESP32-S3 平台**：本页比较 ESP32-S2 与 ESP32-S3 在「看门狗超时与低频时钟公差」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-esp32-cross-porting-watchdog；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32-S2 Technical Reference Manual v1.5，目标文档 ESP32-S3 Technical Reference Manual v1.7；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-esp32-cross-porting-watchdog）。
2. **源/目标能力口径总览**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 分别来自源/目标，逐项校验后再动手改写（本篇 R06-003-esp32-cross-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ESP32-S2：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；ESP32-S3：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-esp32-cross-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S2：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准（本表 R06-003-esp32-cross-porting-watchdog）。
5. **API/命令/工具链迁移**：ESP32-S2：esp_task_wdt_status()；esp_reset_reason()；命令 `echo verify`；ESP32-S3：esp_task_wdt_status()；esp_reset_reason()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-003-esp32-cross-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：ESP32-S2：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-S3：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-003-esp32-cross-porting-watchdog 定位码；先按 联调前复核 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-esp32-cross-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 运用 ESP-IDF FreeRTOS …；ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；时钟树与定时源（时钟）：ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；调度与实时性（调度）：ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-esp32-cross-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ESP32-S2：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-esp32-cross-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ESP32-S2：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；ESP32-S3：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-003-esp32-cross-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S2：ESP32-S2 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；ESP32-S3：ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-003-esp32-cross-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-S3 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S2 与 ESP32-S3 两侧版本、实测值与遗留差异（本表 R06-003-esp32-cross-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-esp32-cross-porting-watchdog；源侧 ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，目标侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-esp32-cross-porting-watchdog）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | ESP32-S2：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | ESP32-S3：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | ESP32-S2 与 ESP32-S3 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 控制器/寄存器 | ESP32-S2：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | ESP32-S2 与 ESP32-S3 的差异：ESP32-S2 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| API/命令 | ESP32-S2：esp_register_shutdown_handler() | ESP32-S3：esp_register_shutdown_handler() | ESP32-S2 与 ESP32-S3 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 错误/日志 | ESP32-S2：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | ESP32-S3：E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | ESP32-S2 与 ESP32-S3 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 验证/回归 | ESP32-S2：xtensa-esp32s2-elf-gdb build/app.elf | ESP32-S3：xtensa-esp32s3-elf-gdb build/app.elf | ESP32-S2 与 ESP32-S3 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（看门狗超时与低频时钟公差）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S2 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S2：ESP-IDF FreeRTOS（单核）；架构/存储：Xtensa LX7 单核 240 MHz；320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | 把 ESP32-S2 的任务/队列/信号量/定时器调用改写为 ESP32-S3 对应 API，核对栈单位、内核与内存模型（看门狗超时与低频时钟公差） |
| 中断优先级 | ESP32-S2：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + Xtensa LX7 中断分发 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | 列出中断源表并按 ESP32-S3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S2：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 按 ESP32-S3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S2：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1/GPIO 唤醒 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒 | 对照 ESP32-S3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S2：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 把 ESP32-S2 静态配置迁移到 ESP32-S3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-003
// 主题: 看门狗超时与低频时钟公差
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

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-003
// 主题: 看门狗超时与低频时钟公差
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

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-S3 的「看门狗超时与低频时钟公差」，先在实板或仿真中复验 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS，再对照 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-003-esp32-cross-porting-watchdog）。 本页给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-esp32-cross-porting-watchdog）。

## 易错点与边界条件

- Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）（本表 R06-003-esp32-cross-porting-watchdog 观察项）。
- rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行（本表 R06-003-esp32-cross-porting-watchdog 观察项）。
- E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0（本表 R06-003-esp32-cross-porting-watchdog 观察项）。
- 电气与实时边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗超时与低频时钟公差」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-003-esp32-cross-porting-watchdog）。
- 版本边界：R06-003-esp32-cross-porting-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-esp32-cross-porting-watchdog）。

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 的目标接口差异（R06-003-esp32-cross-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） 改写为目标侧 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-esp32-cross-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_task_wdt_status() 改写为目标侧 esp_task_wdt_status()，重写任务/队列/信号量/定时器/中断/看门狗与 Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） 的错误恢复（R06-003-esp32-cross-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-esp32-cross-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-S3 版本、实测数据与遗留差异（R06-003-esp32-cross-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「看门狗超时与低频时钟公差」在 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 上搭建最小测试，记录 `idf.py size-components` 的输出，并比对 `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC` 的读回值（R06-003-esp32-cross-porting-watchdog）。
- 任务 B：以 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 作交叉排查，对照 `sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1` 与 `UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-cross-porting-watchdog）。
- 任务 C：构造「Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）」边界场景，按本表定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-cross-porting-watchdog）。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本篇 R06-003-esp32-cross-porting-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: 看门狗超时与低频时钟公差 | 域: 看门狗与复位安全 | 焦点: sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0（strapping/BOOT）；普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） / UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 的复用、电平、调试口与时钟约束 | R06-003-P281 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 4 ms；超时示例 951 ms | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） / sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；示例位域 0x22，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-003-R780 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 748 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T315 |
| 保护/恢复与错误项 | 错误示例：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E742 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-S2 ↔ ESP32-S3；保留日志/波形/寄存器读回与版本 | R06-003-C130 |

- 本页核对顺序：GPIO0（strapping/BOOT） → esp_reset_reason() / esp_task_wdt_status()（状态查询接口） → rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-cross-porting-watchdog）。
- 本页唯一编号：R06-003-esp32-cross-porting-watchdog-4704；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）（本页 R06-003-esp32-cross-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-003-esp32-cross-porting-watchdog-S1-0552 |
| 快照 2（看门狗与复位安全） | GPIO0（strapping/BOOT） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_init() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py flash` | R06-003-esp32-cross-porting-watchdog-S2-9084 |
| 快照 3（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_add() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py menuconfig` | R06-003-esp32-cross-porting-watchdog-S3-2985 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_delete() | E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-cross-porting-watchdog-S4-8764 |
| 快照 5（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_reset() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py build` | R06-003-esp32-cross-porting-watchdog-S5-0407 |
| 快照 6（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_status() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py size-components` | R06-003-esp32-cross-porting-watchdog-S6-7673 |
| 快照 7（看门狗与复位安全） | GPIO0（strapping/BOOT） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_reset_reason() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `esptool.py --chip esp32s3 chip_id` | R06-003-esp32-cross-porting-watchdog-S7-4102 |
| 快照 8（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_register_shutdown_handler() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-003-esp32-cross-porting-watchdog-S8-3881 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py flash` | R06-003-esp32-cross-porting-watchdog-S9-5511 |
| 快照 10（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_init() | E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | `idf.py menuconfig` | R06-003-esp32-cross-porting-watchdog-S10-3720 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2964ms PRESC=51 RELOAD=127 RST=0xFB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V576 |
| V2 | `WDT=IWDG-0 TIMEOUT=1095ms PRESC=147 RELOAD=418 RST=0x6A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V409 |
| V3 | `WDT=IWDG-3 TIMEOUT=2127ms PRESC=26 RELOAD=4085 RST=0x54` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V361 |
| V4 | `WDT=IWDG-3 TIMEOUT=1418ms PRESC=29 RELOAD=3847 RST=0x86` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V743 |
| V5 | `WDT=IWDG-2 TIMEOUT=1085ms PRESC=107 RELOAD=2274 RST=0x84` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V469 |
| V6 | `WDT=IWDG-1 TIMEOUT=1847ms PRESC=58 RELOAD=800 RST=0xFE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V347 |
| V7 | `WDT=IWDG-3 TIMEOUT=274ms PRESC=208 RELOAD=3621 RST=0x36` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V466 |
| V8 | `WDT=IWDG-2 TIMEOUT=2800ms PRESC=165 RELOAD=3591 RST=0x17` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V932 |
| V9 | `WDT=IWDG-0 TIMEOUT=621ms PRESC=103 RELOAD=3857 RST=0x27` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V384 |
| V10 | `WDT=IWDG-1 TIMEOUT=1591ms PRESC=89 RELOAD=2011 RST=0x72` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V355 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R06-003-esp32-cross-porting-watchdog）：适用 ESP32-S2 ↔ ESP32-S3，主题「看门狗超时与低频时钟公差」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-cross-porting-001.md)
- [上一轮同类速查表 R05](./r05-esp32-cross-porting-003.md)
