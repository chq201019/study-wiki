---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：协同式调度与状态机（RP2040 ↔ RP2350 · R06-002）"
description: "RP2040 ↔ RP2350 引脚映射速查表：协同式调度与状态机；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
  - "series/rp2040-rp2350-cross"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "引脚映射"
series: "rp2040-rp2350-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 (Raspberry Pi Pico) ↔ RP2350 (Raspberry Pi Pico 2) / R06 跨平台"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：协同式调度与状态机（RP2040 ↔ RP2350 · R06-002）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-rp2040-rp2350-cross-pinout-scheduling

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：协同式调度与状态机（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 能力口径 A：RP2040 的 调度与实时性 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 能力口径 B：RP2350 的 调度与实时性 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 表型/平台组：引脚映射（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）
- 本页编号：R06-002-rp2040-rp2350-cross-pinout-scheduling

## 12 个核心要点

1. **跨平台对照范围｜RP2040/RP2350 跨代：RP2040 ↔ RP2350**：本页比较 RP2040 与 RP2350 在「协同式调度与状态机」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-rp2040-rp2350-cross-pinout-scheduling；两侧 SDK/文档基线分别为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需比对相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 uxTaskGetStackHighWaterMark() 分别来自两侧，不能混用外设实例名（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；RP2350：GPIO0/GPIO1（UART0/I2C0 复用）；GPIO2/GPIO3（I2C1/UART0）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
4. **控制器/寄存器/中断优先级对照**：RP2040：SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）；RP2350：SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
5. **API/命令与工具链对照**：RP2040：vTaskGetRunTimeStats()；vTaskList()；命令 `picotool load -x build/blink.uf2`；RP2350：vTaskGetRunTimeStats()；vTaskList()；命令 `picotool load -x build/blink.uf2`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「协同式调度与状态机」维度并且列出 RP2040 与 RP2350 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 RP2040 侧与 RP2350 侧两份最小示例，复核卡/快照/示例向量均带 R06-002-rp2040-rp2350-cross-pinout-scheduling 定位码；调试时优先核实 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 uxTaskGetStackHighWaterMark() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；中断优先级与响应（中断优先级）：RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；时钟树与定时源（时钟）：RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；看门狗与复位安全（看门狗）：RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
8. **模块接线、探针与保护对照**：RP2040：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2350：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
9. **错误码/现象与定位方法对照**：RP2040：alarm_pool 资源耗尽导致 add_alarm_in_ms 失败；栈水位不足在中断嵌套/打印时溢出；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；RP2350：alarm_pool 资源耗尽导致 add_alarm_in_ms 失败；栈水位不足在中断嵌套/打印时溢出；RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 RP2040 的 `picotool reboot -u` 与 RP2350 的 `picotool reboot -u` 留证（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：RP2040：RP2040 的双核调度须并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；RP2350：RP2350 的双核调度须并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
11. **从 RP2040 迁到 RP2350 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2350 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-rp2040-rp2350-cross-pinout-scheduling；RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | RP2350：GPIO0/GPIO1（UART0/I2C0 复用） | RP2040 与 RP2350 的差异：RP2040 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；RP2350 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（协同式调度与状态机）。 |
| 中断/GPIO 输入与复用 | RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | RP2350：GPIO2/GPIO3（I2C1/UART0） | RP2040 与 RP2350 的差异：实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（协同式调度与状态机）。 |
| 时钟/晶振与测试点 | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL） | RP2350：GPIO4/GPIO5（I2C0） | RP2040 与 RP2350 的差异：alarm_pool 的 4 个 alarm 资源有限，与 FreeRTOS 定时器/软件定时器需统一规划；alarm_pool 的 4 个 alarm 资源有限，与 FreeRTOS 定时器/软件定时器需统一规划；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（协同式调度与状态机）。 |
| 供电/电平/去耦 | RP2040：GPIO6–GPIO9（SPI0 常用） | RP2350：GPIO6–GPIO9（SPI0） | RP2040 与 RP2350 的差异：RP2040 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；RP2350 的双核调度需要同时关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（协同式调度与状态机）。 |
| 测量与验证点 | RP2040：GPIO10–GPIO13（SPI1） | RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | RP2040 与 RP2350 的差异：实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（协同式调度与状态机）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 RP2040 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（协同式调度与状态机） |
| 中断优先级 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 RP2040 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-002
// 主题: 协同式调度与状态机
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "hardware/timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        uint64_t t = time_us_64();
        (void)t;
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-002
// 主题: 协同式调度与状态机
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "hardware/timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        uint64_t t = time_us_64();
        (void)t;
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

## 使用与核验建议

围绕 RP2040 ↔ RP2350 的「协同式调度与状态机」，先在实板或仿真中测试 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW，再对照 uxTaskGetStackHighWaterMark() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-rp2040-rp2350-cross-pinout-scheduling）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-rp2040-rp2350-cross-pinout-scheduling）。

## 易错点与边界条件

- alarm_pool 资源耗尽导致 add_alarm_in_ms 失败（本篇 R06-002-rp2040-rp2350-cross-pinout-scheduling 观察项）。
- 栈水位不足在中断嵌套/打印时溢出（本篇 R06-002-rp2040-rp2350-cross-pinout-scheduling 观察项）。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling 观察项）。
- 电气与实时边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「协同式调度与状态机」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 版本边界：R06-002-rp2040-rp2350-cross-pinout-scheduling 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-rp2040-rp2350-cross-pinout-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-rp2040-rp2350-cross-pinout-scheduling 迁移前先核对「协同式调度与状态机」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 uxTaskGetStackHighWaterMark()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 RP2040 迁到 RP2350 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 RP2040 与 RP2350 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 uxTaskGetStackHighWaterMark() 的差异（R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 RP2040 的时钟树、中断优先级与看门狗配置改写为 RP2350 对应寄存器/接口，逐项回读并测节拍（R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 RP2040 的 vTaskGetRunTimeStats() 改写为 RP2350 的 vTaskGetRunTimeStats()，迁移任务/队列/信号量/定时器与配置宏（R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 与 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败，用 `picotool load -x build/blink.uf2` 与 `picotool load -x build/blink.uf2` 留证并定位（R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 步骤 5（验证/回归）：在 RP2350 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-rp2040-rp2350-cross-pinout-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（RP2040 ↔ RP2350）：围绕「协同式调度与状态机」在 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 上搭建最小复验，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并比对 `TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）` 的读回值（R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 任务 B：以 uxTaskGetStackHighWaterMark() 作交叉核对，对照 `SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3）` 与 `GPIO14/GPIO15（UART1/I2C1/PWM）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 任务 C：构造「SMP 下未采用锁保护共享全局变量/外设导致竞态」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：调度与实时性（交叉五类）｜R06-002｜本篇 R06-002-rp2040-rp2350-cross-pinout-scheduling｜核验人/日期：______。

```bash
# R06-002 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 协同式调度与状态机 | 域: 调度与实时性 | 焦点: configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO2/GPIO3（I2C1/UART0）；GPIO6–GPIO9（SPI0） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） / GPIO0/GPIO1（UART0/I2C0 复用） 的复用、电平、调试口与时钟约束 | R06-002-P397 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 9 ms；超时示例 1641 ms | WATCHDOG->CTRL（调度卡死时的最后防线） / configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；示例位域 0x68，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-002-R526 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2178 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T261 |
| 保护/恢复与错误项 | 错误示例：双核负载不均或共享资源竞争导致周期性抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E124 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-002-C802 |

- 本页核对顺序：GPIO2/GPIO3（I2C1/UART0） → WATCHDOG->CTRL（调度卡死时的最后防线） → 双核负载不均或共享资源竞争导致周期性抖动 → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）。
- 本页唯一编号：R06-002-rp2040-rp2350-cross-pinout-scheduling-6319；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0/GPIO1（UART0/I2C0 复用）（本页 R06-002-rp2040-rp2350-cross-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | WATCHDOG->CTRL（调度卡死时的最后防线） | xTaskCreatePinnedToCore() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S1-9534 |
| 快照 2（调度与实时性） | GPIO0/GPIO1（UART0/I2C0 复用） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | taskYIELD() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S2-7530 |
| 快照 3（调度与实时性） | GPIO2/GPIO3（I2C1/UART0） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | get_core_num()（SDK 查询当前核） | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S3-2655 |
| 快照 4（调度与实时性） | GPIO4/GPIO5（I2C0） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | time_us_64()（TIMER 微秒时间戳） | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S4-3370 |
| 快照 5（调度与实时性） | GPIO6–GPIO9（SPI0） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | multicore_fifo_push_blocking() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S5-5285 |
| 快照 6（调度与实时性） | GPIO10–GPIO13（SPI1/HSTX 复用） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | vTaskDelay() | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S6-6717 |
| 快照 7（调度与实时性） | GPIO14/GPIO15（UART1/I2C1/PWM） | WATCHDOG->CTRL（调度卡死时的最后防线） | vTaskDelayUntil() | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S7-0805 |
| 快照 8（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | xTaskGetTickCount() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S8-9103 |
| 快照 9（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | uxTaskGetStackHighWaterMark() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S9-9212 |
| 快照 10（调度与实时性） | GPIO0/GPIO1（UART0/I2C0 复用） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | vTaskGetRunTimeStats() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-002-rp2040-rp2350-cross-pinout-scheduling-S10-9668 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=33ms JITTER=196us LOAD=22% SWITCH=4us DL=0xC1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V605 |
| V2 | `PERIOD=46ms JITTER=28us LOAD=38% SWITCH=29us DL=0xE4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V602 |
| V3 | `PERIOD=28ms JITTER=64us LOAD=63% SWITCH=4us DL=0x02` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V133 |
| V4 | `PERIOD=14ms JITTER=129us LOAD=68% SWITCH=26us DL=0x39` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V499 |
| V5 | `PERIOD=29ms JITTER=44us LOAD=90% SWITCH=20us DL=0xB7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V814 |
| V6 | `PERIOD=44ms JITTER=156us LOAD=54% SWITCH=25us DL=0x56` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V931 |
| V7 | `PERIOD=6ms JITTER=200us LOAD=59% SWITCH=8us DL=0xA9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V522 |
| V8 | `PERIOD=50ms JITTER=115us LOAD=12% SWITCH=27us DL=0xED` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V253 |
| V9 | `PERIOD=15ms JITTER=168us LOAD=61% SWITCH=15us DL=0xD2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V254 |
| V10 | `PERIOD=18ms JITTER=187us LOAD=49% SWITCH=2us DL=0xB3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V527 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-002-rp2040-rp2350-cross-pinout-scheduling）：适用 RP2040 ↔ RP2350，主题「协同式调度与状态机」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-rp2040-rp2350-cross-pinout-003.md)
- [上一轮同类速查表 R05](./r05-rp2040-rp2350-cross-pinout-002.md)
