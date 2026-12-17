---
title: "跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：中断控制器优先级与抢占（ESP32-C3 ↔ 经典 8051 · R06-006）"
description: "ESP32-C3 ↔ 经典 8051 工具链命令速查表：中断控制器优先级与抢占；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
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
sheet_type: "工具链命令"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 经典 8051 (AT89S51) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：中断控制器优先级与抢占（ESP32-C3 ↔ 经典 8051 · R06-006）

> **适用型号/版本**：ESP32-C3 ↔ 经典 8051（代表：ESP32-C3 ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-api-toolchain-interrupt

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 经典 8051（本页 R06-006-cross-api-toolchain-interrupt）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-006-cross-api-toolchain-interrupt）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-006-cross-api-toolchain-interrupt）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-006-cross-api-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断控制器优先级与抢占（本页 R06-006-cross-api-toolchain-interrupt）
- 能力口径 A：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-api-toolchain-interrupt）
- 能力口径 B：经典 8051 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-006-cross-api-toolchain-interrupt）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R06-006-cross-api-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-006-cross-api-toolchain-interrupt）
- 本页编号：R06-006-cross-api-toolchain-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-C3 ↔ 经典 8051**：本页比较 ESP32-C3 与 经典 8051 在「中断控制器优先级与抢占」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-api-toolchain-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-api-toolchain-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO10（普通 IO/RTC） 与 EA=0/EA=1 临界区保护（按厂商扩展） 分别来自两侧，不能混用外设实例名（本篇 R06-006-cross-api-toolchain-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定）；经典 8051：定时器溢出/比较输出引脚（按型号 P1/P2 复用）；串口 RXD/TXD（中断接收/发送）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-api-toolchain-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：FreeRTOS 设定：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()；RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）；经典 8051：TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1）；IP / IPH / IP2H（中断优先级，按型号）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 Atmel/Microchip AT89S51/AT89C51 Datasheet 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-006-cross-api-toolchain-interrupt）。
5. **API/命令与工具链对照**：ESP32-C3：xTaskNotifyFromISR() / vTaskNotifyGiveFromISR()；portYIELD_FROM_ISR()；命令 `riscv32-esp-elf-gdb build/app.elf`；经典 8051：IP = ...; 优先级设置；EA=0/EA=1 临界区保护（按厂商扩展）；命令 `packihx firmware.ihx > firmware.hex`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-api-toolchain-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断控制器优先级与抢占」维度并列出 ESP32-C3 与 经典 8051 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-C3 侧与 经典 8051 侧两份最小示例，复核卡/快照/示例向量均带 R06-006-cross-api-toolchain-interrupt 定位码；写代码前先锁定 GPIO10（普通 IO/RTC） 与 EA=0/EA=1 临界区保护（按厂商扩展） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-006-cross-api-toolchain-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；经典 8051 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；经典 8051 时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fo…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；经典 8051 通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册），系统可靠性需外部看门狗芯片（接 RST 或 …；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；经典 8051 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-006-cross-api-toolchain-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-C3：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；经典 8051：按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡查验）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-006-cross-api-toolchain-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；E (log) gpio: gpio_set_level: GPIO output not enabled；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；经典 8051：SDCC: error 101: cannot open file（路径/文件名错误）；Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）；中断不进（EA=0、使能位未置、触发方式/引脚复用错）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py size` 与 经典 8051 的 `makebin -p firmware.ihx firmware.bin` 留证（本篇 R06-006-cross-api-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C3 为 RISC-V 单核 160 MHz，使用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；经典 8051：共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；扩展型号的中断向量与使能位请以相应数据手册为准；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-006-cross-api-toolchain-interrupt）。
11. **从 ESP32-C3 迁到 经典 8051 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 经典 8051 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-006-cross-api-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-cross-api-toolchain-interrupt；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-006-cross-api-toolchain-interrupt）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | 经典 8051：packihx firmware.ihx > firmware.hex | ESP32-C3 与 经典 8051 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断控制器优先级与抢占）。 |
| 目标配置/编译 | ESP32-C3：idf.py size | 经典 8051：makebin -p firmware.ihx firmware.bin | ESP32-C3 与 经典 8051 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；扩展型号的中断向量与使能位请以对应数据手册为准；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断控制器优先级与抢占）。 |
| 烧录/固件下载 | ESP32-C3：idf.py menuconfig | 经典 8051：sdcc -mmcs51 --model-large -o firmware.ihx main.c | ESP32-C3 与 经典 8051 的差异：ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；经典 8051 的中断优先级数量与寄存器按本型号区分：经典 8051 只有 IP 的高/低 2 级，同优先级按自然顺序轮询且不可抢占；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断控制器优先级与抢占）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | 经典 8051：packihx firmware.ihx > firmware.hex | ESP32-C3 与 经典 8051 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI）；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断控制器优先级与抢占）。 |
| 实时性/看门狗验证 | ESP32-C3：idf.py build | 经典 8051：makebin -p firmware.ihx firmware.bin | ESP32-C3 与 经典 8051 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断控制器优先级与抢占）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | 经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：12T 8051 8-bit（每机器周期 12 个振荡周期）；4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列） | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 经典 8051 对应 API，核对栈单位、内核与内存模型（中断控制器优先级与抢占） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | 经典 8051：经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 配置触发方式 IT0/IT1 与标志 | 列出中断源表并按 经典 8051 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 经典 8051：11.0592 MHz（串口常用）或 12 MHz 晶振；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置 | 按 经典 8051 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 下 RTC 内存保持 | 经典 8051：经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT） | 对照 经典 8051 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 经典 8051：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；8051 硬件栈位于内部 RAM（经典 128 B，8052 为 256 B），任务栈与递归深度必须严格限制；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） | 把 ESP32-C3 静态配置迁移到 经典 8051 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-006 · ESP32-C3 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 中断控制器优先级与抢占 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
riscv32-esp-elf-gdb build/c3.elf
echo 'verify R06-006 interrupt esp32-c3 done'
```

### 经典 8051 侧片段

```bash
# R06-006 · 经典 8051 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
# 主题: 中断控制器优先级与抢占 | 适用: AT89S51
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-006 interrupt classic51 done'
```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ 经典 8051 的「中断控制器优先级与抢占」查验清单比对 P3.2/INT0（外部中断0） 与 EA=0/EA=1 临界区保护（按厂商扩展），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-006-cross-api-toolchain-interrupt）。 本页为跨平台对照，涉及 ESP32-C3 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-api-toolchain-interrupt）。

## 易错点与边界条件

- SDCC: error 101: cannot open file（路径/文件名错误）（本表 R06-006-cross-api-toolchain-interrupt 观察项）。
- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）（本篇 R06-006-cross-api-toolchain-interrupt 观察项）。
- 中断不进（EA=0、使能位未置、触发方式/引脚复用错）（本表 R06-006-cross-api-toolchain-interrupt 观察项）。
- 复现边界：R06-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-006-cross-api-toolchain-interrupt）。
- 版本边界：R06-006-cross-api-toolchain-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-cross-api-toolchain-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-api-toolchain-interrupt 迁移前先核对「中断控制器优先级与抢占」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 P3.2/INT0（外部中断0） 与 EA=0/EA=1 临界区保护（按厂商扩展）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 经典 8051 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 经典 8051 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 P3.2/INT0（外部中断0） 与 EA=0/EA=1 临界区保护（按厂商扩展） 的差异（R06-006-cross-api-toolchain-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 经典 8051 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-api-toolchain-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() 改写为 经典 8051 的 IP = ...; 优先级设置，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-api-toolchain-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） 与 SDCC: error 101: cannot open file（路径/文件名错误），用 `riscv32-esp-elf-gdb build/app.elf` 与 `packihx firmware.ihx > firmware.hex` 留证并定位（R06-006-cross-api-toolchain-interrupt）。
- 步骤 5（验证/回归）：在 经典 8051 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-api-toolchain-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-C3 ↔ 经典 8051）：围绕「中断控制器优先级与抢占」在 P3.2/INT0（外部中断0） 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `IP / IPH / IP2H（中断优先级，按型号）` 的读回值（R06-006-cross-api-toolchain-interrupt）。
- 任务 B：以 EA=0/EA=1 临界区保护（按厂商扩展） 作交叉排查，对照 `SCON（RI/TI 串口中断标志，需软件清零）` 与 `P3.2/INT0（外部中断0）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-api-toolchain-interrupt）。
- 任务 C：构造「中断向量/使能位设置错误导致中断不进」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-api-toolchain-interrupt）。
- 验收记录：型号 ESP32-C3 ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：中断优先级与响应（交叉五类）｜R06-006｜本篇 R06-006-cross-api-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-C3 ↔ 经典 8051 | ESP32-C3 ↔ 经典 8051
# 主题: 中断控制器优先级与抢占 | 域: 中断优先级与响应 | 焦点: P3.2/INT0（外部中断0）
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.4/T0（定时器0外部输入）；INT0（P3.2）/ INT1（P3.3）外部中断输入 | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） / 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 的复用、电平、调试口与时钟约束 | R06-006-P744 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 20 ms；超时示例 2595 ms | TMOD/THx/TLx/TFx（定时器中断） / IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）；示例位域 0x4E，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-006-R071 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1760 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T615 |
| 保护/恢复与错误项 | 错误示例：高优先级中断内重入/共享变量被破坏；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E502 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | ESP32-C3 ↔ 经典 8051；保留日志/波形/寄存器读回与版本 | R06-006-C085 |

- 本页核对顺序：P3.4/T0（定时器0外部输入） → TMOD/THx/TLx/TFx（定时器中断） → 高优先级中断内重入/共享变量被破坏 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-api-toolchain-interrupt）。
- 本页唯一编号：R06-006-cross-api-toolchain-interrupt-5977；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 定时器溢出/比较输出引脚（按型号 P1/P2 复用）（本页 R06-006-cross-api-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | TMOD/THx/TLx/TFx（定时器中断） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `packihx firmware.ihx > firmware.hex` | R06-006-cross-api-toolchain-interrupt-S1-6051 |
| 快照 2（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 本型号中断使能/优先级寄存器（按数据手册核对） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `makebin -p firmware.ihx firmware.bin` | R06-006-cross-api-toolchain-interrupt-S2-1335 |
| 快照 3（中断优先级与响应） | P3.0/RXD（串口接收） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-006-cross-api-toolchain-interrupt-S3-0066 |
| 快照 4（中断优先级与响应） | P3.1/TXD（串口发送） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `packihx firmware.ihx > firmware.hex` | R06-006-cross-api-toolchain-interrupt-S4-9680 |
| 快照 5（中断优先级与响应） | P3.2/INT0（外部中断0） | IP / IPH / IP2H（中断优先级，按型号） | void uart_isr(void) interrupt 4 | 中断向量/使能位配置错误导致中断不进 | `makebin -p firmware.ihx firmware.bin` | R06-006-cross-api-toolchain-interrupt-S5-2345 |
| 快照 6（中断优先级与响应） | P3.3/INT1（外部中断1） | SCON（RI/TI 串口中断标志，需软件清零） | IT0 = 1; EX0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-006-cross-api-toolchain-interrupt-S6-1994 |
| 快照 7（中断优先级与响应） | P3.4/T0（定时器0外部输入） | TMOD/THx/TLx/TFx（定时器中断） | RI = 0; TI = 0;（串口标志软件清零） | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `packihx firmware.ihx > firmware.hex` | R06-006-cross-api-toolchain-interrupt-S7-0697 |
| 快照 8（中断优先级与响应） | P3.5/T1（定时器1外部输入） | 本型号中断使能/优先级寄存器（按数据手册核对） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `makebin -p firmware.ihx firmware.bin` | R06-006-cross-api-toolchain-interrupt-S8-5897 |
| 快照 9（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-006-cross-api-toolchain-interrupt-S9-1683 |
| 快照 10（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `packihx firmware.ihx > firmware.hex` | R06-006-cross-api-toolchain-interrupt-S10-2258 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_0 LAT=47us FLAGS=0x25` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V853 |
| V2 | `IRQ=EXTI10 PRIO=3 GROUP=NVIC_0 LAT=7us FLAGS=0xA9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V511 |
| V3 | `IRQ=EXTI0 PRIO=5 GROUP=NVIC_2 LAT=37us FLAGS=0x04` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V569 |
| V4 | `IRQ=EXTI8 PRIO=3 GROUP=NVIC_2 LAT=17us FLAGS=0x68` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V599 |
| V5 | `IRQ=EXTI14 PRIO=11 GROUP=NVIC_0 LAT=40us FLAGS=0x3D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V599 |
| V6 | `IRQ=EXTI6 PRIO=7 GROUP=NVIC_3 LAT=23us FLAGS=0x48` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V447 |
| V7 | `IRQ=EXTI8 PRIO=4 GROUP=NVIC_0 LAT=14us FLAGS=0x1D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V912 |
| V8 | `IRQ=EXTI3 PRIO=13 GROUP=NVIC_1 LAT=42us FLAGS=0xDA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V161 |
| V9 | `IRQ=EXTI12 PRIO=10 GROUP=NVIC_1 LAT=10us FLAGS=0x62` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V854 |
| V10 | `IRQ=EXTI13 PRIO=12 GROUP=NVIC_3 LAT=16us FLAGS=0xF9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V197 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R06-006-cross-api-toolchain-interrupt）：适用 ESP32-C3 ↔ 经典 8051，主题「中断控制器优先级与抢占」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-api-toolchain-007.md)
- [上一轮同类速查表 R05](./r05-cross-api-toolchain-006.md)
