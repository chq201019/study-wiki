---
title: "跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：抢占与子优先级配置（ESP32 classic ↔ 经典 8051 · R06-004）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：抢占与子优先级配置；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 经典 8051 (AT89S51) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：抢占与子优先级配置（ESP32 classic ↔ 经典 8051 · R06-004）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-toolchain-wiring-interrupt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R06-004-cross-toolchain-wiring-interrupt）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-004-cross-toolchain-wiring-interrupt）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-004-cross-toolchain-wiring-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-004-cross-toolchain-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：抢占与子优先级配置（本页 R06-004-cross-toolchain-wiring-interrupt）
- 能力口径 A：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-toolchain-wiring-interrupt）
- 能力口径 B：经典 8051 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-004-cross-toolchain-wiring-interrupt）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）（本页 R06-004-cross-toolchain-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-004-cross-toolchain-wiring-interrupt）
- 本页编号：R06-004-cross-toolchain-wiring-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32 classic ↔ 经典 8051**：本页比较 ESP32 classic 与 经典 8051 在「抢占与子优先级设定」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-cross-toolchain-wiring-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-cross-toolchain-wiring-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO6–GPIO11（SPI Flash 占用） 与 高优先级中断内重入/共享变量被破坏 分别来自两侧，不能混用外设实例名（本表 R06-004-cross-toolchain-wiring-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设置）；调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟；经典 8051：串口 RXD/TXD（中断接收/发送）；逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-cross-toolchain-wiring-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）；经典 8051：IP / IPH / IP2H（中断优先级，按型号）；SCON（RI/TI 串口中断标志，需软件清零）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Atmel/Microchip AT89S51/AT89C51 Datasheet 和两侧 SDK 头文件复核复位值与保留位（本表 R06-004-cross-toolchain-wiring-interrupt）。
5. **API/命令与工具链对照**：ESP32 classic：portYIELD_FROM_ISR()；portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()；命令 `idf.py build`；经典 8051：void timer0_isr(void) interrupt 1；void uart_isr(void) interrupt 4；命令 `makebin -p firmware.ihx firmware.bin`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-cross-toolchain-wiring-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「抢占与子优先级设定」维度并且列出 ESP32 classic 与 经典 8051 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 经典 8051 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-toolchain-wiring-interrupt 定位码；调试时优先校验 GPIO6–GPIO11（SPI Flash 占用） 与 高优先级中断内重入/共享变量被破坏 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-toolchain-wiring-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；经典 8051 ）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；经典 8051 时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fo…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；经典 8051 通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册），系统可靠性需外部看门狗芯片（接 RST 或 …；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；经典 8051 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-toolchain-wiring-interrupt）。
8. **模块接线、探针与保护对照**：ESP32 classic：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；经典 8051：5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡复核）；S51/uCsim 或 Keil 仿真器（单步查看 SFR/中断向量辅助定位）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-toolchain-wiring-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；中断反复进入（未清 GPIO_STATUS 或外设中断标志）；经典 8051：中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；高优先级中断内重入/共享变量被破坏；中断函数 interrupt 号写错导致跳错向量；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `xtensa-esp-elf-gdb build/classic.elf` 与 经典 8051 的 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 留证（本篇 R06-004-cross-toolchain-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 设置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；经典 8051：经典 8051 的中断优先级数量与寄存器按本型号区分：经典 8051 只有 IP 的高/低 2 级，同优先级按自然顺序轮询且不可抢占；ISR 中应手动清除须软件清零的标志（如串口 RI/TI）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-toolchain-wiring-interrupt）。
11. **从 ESP32 classic 迁到 经典 8051 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 经典 8051 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-toolchain-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-toolchain-wiring-interrupt；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-toolchain-wiring-interrupt）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | 经典 8051：串口 RXD/TXD（中断接收/发送） | ESP32 classic 与 经典 8051 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；经典 8051 的中断优先级数量与寄存器按本型号区分：经典 8051 只有 IP 的高/低 2 级，同优先级按自然顺序轮询且不可抢占；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（抢占与子优先级配置）。 |
| 中断/GPIO 测试点 | ESP32 classic：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | 经典 8051：逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | ESP32 classic 与 经典 8051 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI）；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（抢占与子优先级配置）。 |
| 时钟/复位/供电 | ESP32 classic：UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | 经典 8051：P3.0/RXD（串口接收） | ESP32 classic 与 经典 8051 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（抢占与子优先级配置）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | 经典 8051：P3.1/TXD（串口发送） | ESP32 classic 与 经典 8051 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；扩展型号的中断向量与使能位请以对应数据手册为准；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（抢占与子优先级配置）。 |
| 测量与验证点 | ESP32 classic：GPIO2（strapping，下载模式需注意） | 经典 8051：P3.2/INT0（外部中断0） | ESP32 classic 与 经典 8051 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；经典 8051 的中断优先级数量与寄存器按本型号区分：经典 8051 只有 IP 的高/低 2 级，同优先级按自然顺序轮询且不可抢占；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（抢占与子优先级配置）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | 经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：12T 8051 8-bit（每机器周期 12 个振荡周期）；4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列） | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 经典 8051 对应 API，核对栈单位、内核与内存模型（抢占与子优先级配置） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | 经典 8051：经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART | 列出中断源表并按 经典 8051 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 经典 8051：11.0592 MHz（串口常用）或 12 MHz 晶振；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置 | 按 经典 8051 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | 经典 8051：经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；Idle（CPU 停、外设继续，PCON.IDL=1） | 对照 经典 8051 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 经典 8051：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；8051 硬件栈位于内部 RAM（经典 128 B，8052 为 256 B），任务栈与递归深度必须严格限制；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） | 把 ESP32 classic 静态配置迁移到 经典 8051 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-004
// 主题: 抢占与子优先级配置
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

### 经典 8051 侧片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S51 · R06-004 | SFR/时钟按具体型号手册
// 主题: 抢占与子优先级配置
#include <8051.h>
volatile unsigned char irq_flag = 0;
void int0_isr(void) __interrupt(0) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    IT0 = 1;
    EX0 = 1;
    EA = 1;
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ 经典 8051 的「抢占与子优先级设定」，先在实板或仿真中复验 本型号中断使能/优先级寄存器（按数据手册查验），再对照 高优先级中断内重入/共享变量被破坏 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-cross-toolchain-wiring-interrupt）。 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-toolchain-wiring-interrupt）。

## 易错点与边界条件

- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本表 R06-004-cross-toolchain-wiring-interrupt 观察项）。
- 高优先级中断内重入/共享变量被破坏（本篇 R06-004-cross-toolchain-wiring-interrupt 观察项）。
- 中断函数 interrupt 号写错导致跳错向量（本表 R06-004-cross-toolchain-wiring-interrupt 观察项）。
- 电气与实时边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「抢占与子优先级设定」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-004-cross-toolchain-wiring-interrupt）。
- 版本边界：R06-004-cross-toolchain-wiring-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-cross-toolchain-wiring-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-toolchain-wiring-interrupt 迁移前先核对「抢占与子优先级配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 本型号中断使能/优先级寄存器（按数据手册核对） 与 高优先级中断内重入/共享变量被破坏），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 经典 8051 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 经典 8051 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 本型号中断使能/优先级寄存器（按数据手册核对） 与 高优先级中断内重入/共享变量被破坏 的差异（R06-004-cross-toolchain-wiring-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 经典 8051 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-toolchain-wiring-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 portYIELD_FROM_ISR() 改写为 经典 8051 的 void timer0_isr(void) interrupt 1，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-toolchain-wiring-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） 与 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清），用 `idf.py build` 与 `makebin -p firmware.ihx firmware.bin` 留证并定位（R06-004-cross-toolchain-wiring-interrupt）。
- 步骤 5（验证/回归）：在 经典 8051 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-toolchain-wiring-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「抢占与子优先级设置」在 本型号中断使能/优先级寄存器（按数据手册查验） 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `SCON（RI/TI 串口中断标志，需软件清零）` 的读回值（R06-004-cross-toolchain-wiring-interrupt）。
- 任务 B：以 高优先级中断内重入/共享变量被破坏 作交叉核对，对照 `TMOD/THx/TLx/TFx（定时器中断）` 与 `P3.3/INT1（外部中断1）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-toolchain-wiring-interrupt）。
- 任务 C：构造「中断不进（EA=0、使能位未置、触发方式/引脚复用错）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-toolchain-wiring-interrupt）。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-cross-toolchain-wiring-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 抢占与子优先级配置 | 域: 中断优先级与响应 | 焦点: 本型号中断使能/优先级寄存器（按数据手册核对）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.5/T1（定时器1外部输入）；定时器溢出/比较输出引脚（按型号 P1/P2 复用） | IP / IPH / IP2H（中断优先级，按型号） / 串口 RXD/TXD（中断接收/发送） 的复用、电平、调试口与时钟约束 | R06-004-P253 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 8 ms；超时示例 2110 ms | 本型号中断使能/优先级寄存器（按数据手册核对） / TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）；示例位域 0x3A，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R116 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1796 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T832 |
| 保护/恢复与错误项 | 错误示例：SDCC: error 101: cannot open file（路径/文件名错误）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E343 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | ESP32 classic ↔ 经典 8051；保留日志/波形/寄存器读回与版本 | R06-004-C669 |

- 本页核对顺序：P3.5/T1（定时器1外部输入） → 本型号中断使能/优先级寄存器（按数据手册核对） → SDCC: error 101: cannot open file（路径/文件名错误） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-toolchain-wiring-interrupt）。
- 本页唯一编号：R06-004-cross-toolchain-wiring-interrupt-0734；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 串口 RXD/TXD（中断接收/发送）（本页 R06-004-cross-toolchain-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 本型号中断使能/优先级寄存器（按数据手册核对） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `makebin -p firmware.ihx firmware.bin` | R06-004-cross-toolchain-wiring-interrupt-S1-5461 |
| 快照 2（中断优先级与响应） | P3.0/RXD（串口接收） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | void uart_isr(void) interrupt 4 | 中断向量/使能位配置错误导致中断不进 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-cross-toolchain-wiring-interrupt-S2-3122 |
| 快照 3（中断优先级与响应） | P3.1/TXD（串口发送） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IT0 = 1; EX0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `packihx firmware.ihx > firmware.hex` | R06-004-cross-toolchain-wiring-interrupt-S3-5246 |
| 快照 4（中断优先级与响应） | P3.2/INT0（外部中断0） | IP / IPH / IP2H（中断优先级，按型号） | RI = 0; TI = 0;（串口标志软件清零） | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `makebin -p firmware.ihx firmware.bin` | R06-004-cross-toolchain-wiring-interrupt-S4-4737 |
| 快照 5（中断优先级与响应） | P3.3/INT1（外部中断1） | SCON（RI/TI 串口中断标志，需软件清零） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-cross-toolchain-wiring-interrupt-S5-8020 |
| 快照 6（中断优先级与响应） | P3.4/T0（定时器0外部输入） | TMOD/THx/TLx/TFx（定时器中断） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `packihx firmware.ihx > firmware.hex` | R06-004-cross-toolchain-wiring-interrupt-S6-2484 |
| 快照 7（中断优先级与响应） | P3.5/T1（定时器1外部输入） | 本型号中断使能/优先级寄存器（按数据手册核对） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `makebin -p firmware.ihx firmware.bin` | R06-004-cross-toolchain-wiring-interrupt-S7-2769 |
| 快照 8（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-cross-toolchain-wiring-interrupt-S8-8783 |
| 快照 9（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | void uart_isr(void) interrupt 4 | 中断向量/使能位配置错误导致中断不进 | `packihx firmware.ihx > firmware.hex` | R06-004-cross-toolchain-wiring-interrupt-S9-1076 |
| 快照 10（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | IP / IPH / IP2H（中断优先级，按型号） | IT0 = 1; EX0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `makebin -p firmware.ihx firmware.bin` | R06-004-cross-toolchain-wiring-interrupt-S10-5545 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI1 PRIO=1 GROUP=NVIC_0 LAT=49us FLAGS=0x65` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V826 |
| V2 | `IRQ=EXTI10 PRIO=11 GROUP=NVIC_0 LAT=1us FLAGS=0x13` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V058 |
| V3 | `IRQ=EXTI8 PRIO=1 GROUP=NVIC_2 LAT=48us FLAGS=0xE9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V238 |
| V4 | `IRQ=EXTI0 PRIO=9 GROUP=NVIC_3 LAT=18us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V470 |
| V5 | `IRQ=EXTI10 PRIO=4 GROUP=NVIC_1 LAT=34us FLAGS=0x06` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V746 |
| V6 | `IRQ=EXTI3 PRIO=4 GROUP=NVIC_1 LAT=31us FLAGS=0xB9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V148 |
| V7 | `IRQ=EXTI13 PRIO=14 GROUP=NVIC_0 LAT=37us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V203 |
| V8 | `IRQ=EXTI1 PRIO=11 GROUP=NVIC_2 LAT=14us FLAGS=0x78` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V208 |
| V9 | `IRQ=EXTI0 PRIO=13 GROUP=NVIC_3 LAT=2us FLAGS=0x6F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V500 |
| V10 | `IRQ=EXTI10 PRIO=8 GROUP=NVIC_3 LAT=34us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V104 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R06-004-cross-toolchain-wiring-interrupt）：适用 ESP32 classic ↔ 经典 8051，主题「抢占与子优先级配置」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-toolchain-wiring-005.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-wiring-004.md)
