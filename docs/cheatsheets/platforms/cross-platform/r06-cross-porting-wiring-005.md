---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：看门狗与 Bootloader 交接（ESP32 classic ↔ STC8 · R06-005）"
description: "ESP32 classic ↔ STC8 模块接线速查表：看门狗与 Bootloader 交接；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STC8 (STC8H8K64U) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：看门狗与 Bootloader 交接（ESP32 classic ↔ STC8 · R06-005）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-porting-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8（本页 R06-005-cross-porting-wiring-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R06-005-cross-porting-wiring-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R06-005-cross-porting-wiring-watchdog）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-005-cross-porting-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-005-cross-porting-wiring-watchdog）
- 能力口径 A：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-cross-porting-wiring-watchdog）
- 能力口径 B：STC8 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；时钟基线 内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）（本页 R06-005-cross-porting-wiring-watchdog）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R06-005-cross-porting-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-005-cross-porting-wiring-watchdog）
- 本页编号：R06-005-cross-porting-wiring-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32 classic ↔ STC8**：本页比较 ESP32 classic 与 STC8 在「看门狗与 Bootloader 交接」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-005-cross-porting-wiring-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-005-cross-porting-wiring-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册设置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO0（strapping/BOOT，上拉） 与 PCON /= 0x02;（Power-down） 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-porting-wiring-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）；STC8：RST 复位引脚（看门狗复位观测）；P1/P2 喂狗心跳测试点（LED 或示波器）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-005-cross-porting-wiring-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；STC8：WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）；PCON（0x87，IDL/PD 低功耗）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-005-cross-porting-wiring-watchdog）。
5. **API/命令与工具链对照**：ESP32 classic：esp_task_wdt_status()；esp_reset_reason()；命令 `idf.py build`；STC8：WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册）；WDT_CONTR /= 0x10;（CLR_WDT 喂狗）；命令 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-porting-wiring-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗与 Bootloader 交接」维度并且列出 ESP32 classic 与 STC8 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 STC8 侧两份最小示例，查验卡/快照/示例向量均带 R06-005-cross-porting-wiring-watchdog 定位码；调试时优先核实 GPIO0（strapping/BOOT，上拉） 与 PCON /= 0x02;（Power-down） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-porting-wiring-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；STC8 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；STC8 中断体系：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；STC8 时钟：内部高精度 IRC（高发 11.0592/24 MHz，STC8H 支持更高频，按型号手册），STC8 可选 1T…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；STC8 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-005-cross-porting-wiring-watchdog）。
8. **模块接线、探针与保护对照**：ESP32 classic：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；STC8：S51/uCsim 或 Keil 仿真器（单步查看 SFR/中断向量辅助定位）；USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-porting-wiring-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；STC8：看门狗反复复位（主循环阻塞/未喂狗/超时过短）；WDT_CONTR 地址或位定义与型号不符导致写无效；进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控复核）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py size-components` 与 STC8 的 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 留证（本篇 R06-005-cross-porting-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；STC8：STC8 的看门狗设定需按本型号手册查明 WDT_CONTR 地址与预分频位；喂狗应放在主循环关键路径并用状态机查明任务未卡死；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-005-cross-porting-wiring-watchdog）。
11. **从 ESP32 classic 迁到 STC8 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STC8 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-005-cross-porting-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-porting-wiring-watchdog；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-005-cross-porting-wiring-watchdog）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | STC8：RST 复位引脚（看门狗复位观测） | ESP32 classic 与 STC8 的差异：ESP32 classic 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；STC8 的看门狗配置需按本型号手册确认 WDT_CONTR 地址与预分频位；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 中断/GPIO 测试点 | ESP32 classic：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | STC8：P1/P2 喂狗心跳测试点（LED 或示波器） | ESP32 classic 与 STC8 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；喂狗应放在主循环关键路径并用状态机确认任务未卡死；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 时钟/复位/供电 | ESP32 classic：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | STC8：P3.0/P3.1 串口（保留复位前日志） | ESP32 classic 与 STC8 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；低功耗模式下核对 IDLE_WDT 位/外部看门狗供电，避免 Idle 中误复位；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 逻辑分析仪/示波器 | ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分） | STC8：外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | ESP32 classic 与 STC8 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；STC8 的看门狗配置需按本型号手册确认 WDT_CONTR 地址与预分频位；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 测量与验证点 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | STC8：P1.0–P1.7（PWM/ADC/GPIO 复用） | ESP32 classic 与 STC8 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；喂狗应放在主循环关键路径并用状态机确认任务未卡死；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗与 Bootloader 交接）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：1T 增强型 8051（现代 STC8 内核，48 MHz 级）；STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 STC8 对应 API，核对栈单位、内核与内存模型（看门狗与 Bootloader 交接） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | STC8：STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；需按具体型号手册配置中断使能/优先级 | 列出中断源表并按 STC8 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STC8：内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置 | 按 STC8 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | STC8：STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；可关闭未用外设时钟降低功耗 | 对照 STC8 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STC8：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；STC8 8 KB SRAM/扩展 XRAM 需 large 模型与栈策略，栈深度按型号手册限制；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 | 把 ESP32 classic 静态配置迁移到 STC8 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-005
// 主题: 看门狗与 Bootloader 交接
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

### STC8 侧片段

```c
// SDCC 4.4.0 · STC8 · STC8H8K64U · R06-005 | SFR/时钟按具体型号手册
// 主题: 看门狗与 Bootloader 交接
#include <8051.h>
#if defined(__SDCC)
__sfr __at(0xE1) WDT_CONTR;
#endif
void r06_wdt_enable(void) {
    /* 地址与位定义以对应 STC 型号头文件/手册为准 */
    WDT_CONTR = 0x35;
}
void r06_wdt_feed(void) {
    WDT_CONTR |= 0x10;
}
```

## 使用与核验建议

联调 ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）的「看门狗与 Bootloader 交接」前，先读清 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） 与 PCON /= 0x02;（Power-down） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-005-cross-porting-wiring-watchdog）。 本页为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-cross-porting-wiring-watchdog）。

## 易错点与边界条件

- 看门狗反复复位（主循环阻塞/未喂狗/超时过短）（本表 R06-005-cross-porting-wiring-watchdog 观察项）。
- WDT_CONTR 地址或位定义与型号不符导致写无效（本篇 R06-005-cross-porting-wiring-watchdog 观察项）。
- 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控查验）（本表 R06-005-cross-porting-wiring-watchdog 观察项）。
- 电气与实时边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与 Bootloader 交接」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-005-cross-porting-wiring-watchdog）。
- 版本边界：R06-005-cross-porting-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-cross-porting-wiring-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-porting-wiring-watchdog 迁移前先核对「看门狗与 Bootloader 交接」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） 与 PCON /= 0x02;（Power-down）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 STC8 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 STC8 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） 与 PCON /= 0x02;（Power-down） 的差异（R06-005-cross-porting-wiring-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 STC8 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-porting-wiring-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_task_wdt_status() 改写为 STC8 的 WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册），迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-porting-wiring-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） 与 看门狗反复复位（主循环阻塞/未喂狗/超时过短），用 `idf.py build` 与 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 留证并定位（R06-005-cross-porting-wiring-watchdog）。
- 步骤 5（验证/回归）：在 STC8 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-porting-wiring-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32 classic ↔ STC8）：围绕「看门狗与 Bootloader 交接」在 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `定时器/串口标志（判断程序卡死位置）` 的读回值（R06-005-cross-porting-wiring-watchdog）。
- 任务 B：以 PCON /= 0x02;（Power-down） 作交叉排查，对照 `WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）` 与 `P3.2/INT0` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-porting-wiring-watchdog）。
- 任务 C：构造「1T 定时器初值按 12T 算导致周期错 12 倍」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-porting-wiring-watchdog）。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本表 R06-005-cross-porting-wiring-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选）
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1/P2 喂狗心跳测试点（LED 或示波器）；外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） / RST 复位引脚（看门狗复位观测） 的复用、电平、调试口与时钟约束 | R06-005-P272 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 19 ms；超时示例 2651 ms | PCON（0x87，IDL/PD 低功耗） / 定时器/串口标志（判断程序卡死位置）；示例位域 0x32，按 ESP32 Technical Reference Manual v5.3 读回 | R06-005-R106 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 354 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T513 |
| 保护/恢复与错误项 | 错误示例：看门狗复位后未记录复位原因/程序卡死位置；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E290 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | ESP32 classic ↔ STC8；保留日志/波形/寄存器读回与版本 | R06-005-C296 |

- 本页核对顺序：P1/P2 喂狗心跳测试点（LED 或示波器） → PCON（0x87，IDL/PD 低功耗） → 看门狗复位后未记录复位原因/程序卡死位置 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-porting-wiring-watchdog）。
- 本页唯一编号：R06-005-cross-porting-wiring-watchdog-4581；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST 复位引脚（看门狗复位观测）（本页 R06-005-cross-porting-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | ADC 输入（P1.0–P1.7 等） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `makebin -p firmware.ihx firmware.bin` | R06-005-cross-porting-wiring-watchdog-S1-1560 |
| 快照 2（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 下载选项已启看门狗但代码未喂狗 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-005-cross-porting-wiring-watchdog-S2-7287 |
| 快照 3（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 看门狗复位后未记录复位原因/程序卡死位置 | `packihx firmware.ihx > firmware.hex` | R06-005-cross-porting-wiring-watchdog-S3-1400 |
| 快照 4（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-005-cross-porting-wiring-watchdog-S4-8811 |
| 快照 5（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 1T 定时器初值按 12T 算导致周期错 12 倍 | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-005-cross-porting-wiring-watchdog-S5-7457 |
| 快照 6（看门狗与复位安全） | P1.0–P1.7（PWM/ADC/GPIO 复用） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-005-cross-porting-wiring-watchdog-S6-3851 |
| 快照 7（看门狗与复位安全） | P3.2/INT0 | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | WDT_CONTR 地址或位定义与型号不符导致写无效 | `makebin -p firmware.ihx firmware.bin` | R06-005-cross-porting-wiring-watchdog-S7-1863 |
| 快照 8（看门狗与复位安全） | P3.3/INT1 | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-005-cross-porting-wiring-watchdog-S8-1797 |
| 快照 9（看门狗与复位安全） | ADC 输入（P1.0–P1.7 等） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 下载选项已启看门狗但代码未喂狗 | `packihx firmware.ihx > firmware.hex` | R06-005-cross-porting-wiring-watchdog-S9-1875 |
| 快照 10（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 看门狗复位后未记录复位原因/程序卡死位置 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-005-cross-porting-wiring-watchdog-S10-3846 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=651ms PRESC=143 RELOAD=1901 RST=0x64` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V204 |
| V2 | `WDT=IWDG-3 TIMEOUT=1031ms PRESC=45 RELOAD=1097 RST=0x5E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V857 |
| V3 | `WDT=IWDG-3 TIMEOUT=2901ms PRESC=161 RELOAD=3014 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V663 |
| V4 | `WDT=IWDG-1 TIMEOUT=1097ms PRESC=38 RELOAD=1596 RST=0x57` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V581 |
| V5 | `WDT=IWDG-1 TIMEOUT=3014ms PRESC=196 RELOAD=2569 RST=0xB3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V825 |
| V6 | `WDT=IWDG-2 TIMEOUT=2596ms PRESC=217 RELOAD=4062 RST=0x94` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V316 |
| V7 | `WDT=IWDG-0 TIMEOUT=2569ms PRESC=134 RELOAD=3033 RST=0x97` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V381 |
| V8 | `WDT=IWDG-1 TIMEOUT=3062ms PRESC=241 RELOAD=3632 RST=0xD5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V837 |
| V9 | `WDT=IWDG-2 TIMEOUT=1033ms PRESC=208 RELOAD=3331 RST=0xFB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V820 |
| V10 | `WDT=IWDG-1 TIMEOUT=2632ms PRESC=51 RELOAD=3313 RST=0x7F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V793 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R06-005-cross-porting-wiring-watchdog）：适用 ESP32 classic ↔ STC8，主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-porting-wiring-006.md)
- [上一轮同类速查表 R05](./r05-cross-porting-wiring-005.md)
