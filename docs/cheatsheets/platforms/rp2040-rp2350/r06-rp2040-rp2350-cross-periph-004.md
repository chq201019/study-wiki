---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：低功耗定时器时钟源（RP2040 ↔ RP2350 · R06-004）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：低功耗定时器时钟源；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：低功耗定时器时钟源（RP2040 ↔ RP2350 · R06-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-rp2040-rp2350-cross-peripheral-clock

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：低功耗定时器时钟源（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 能力口径 A：RP2040 的 时钟树与定时源 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 能力口径 B：RP2350 的 时钟树与定时源 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）
- 本页编号：R06-004-rp2040-rp2350-cross-peripheral-clock

## 12 个核心要点

1. **跨平台对照范围｜RP2040/RP2350 跨代：RP2040 ↔ RP2350**：本页比较 RP2040 与 RP2350 在「低功耗定时器时钟源」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-rp2040-rp2350-cross-peripheral-clock；两侧 SDK/文档基线分别为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock）。
2. **RTOS/中断/时钟能力口径对照**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需复核相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 与 PLL 设定超出手册范围/未锁定即切换导致跑飞 分别来自两侧，不能混用外设实例名（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock）。
3. **引脚/调试/电平与时钟约束对照**：RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；GPIO4/GPIO5（I2C0 SDA/SCL）；RP2350：GPIO2/GPIO3（I2C1/UART0）；GPIO4/GPIO5（I2C0）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-rp2040-rp2350-cross-peripheral-clock）。
4. **控制器/寄存器/中断优先级对照**：RP2040：CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频）；CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读）；RP2350：CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频）；CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-004-rp2040-rp2350-cross-peripheral-clock）。
5. **API/命令与工具链对照**：RP2040：sleep_goto_dormant_until_pin()；set_sys_clock_khz() / set_sys_clock_pll()；命令 `picotool reboot -u`；RP2350：powman_set_power_mode()；set_sys_clock_khz() / set_sys_clock_pll()；命令 `picotool reboot -u`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「低功耗定时器时钟源」维度并且列出 RP2040 与 RP2350 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 RP2040 侧与 RP2350 侧两份最小示例，查验卡/快照/示例向量均带 R06-004-rp2040-rp2350-cross-peripheral-clock 定位码；评审与测试时重点看 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 与 PLL 设定超出手册范围/未锁定即切换导致跑飞 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-rp2040-rp2350-cross-peripheral-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；中断优先级与响应（中断优先级）：RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；看门狗与复位安全（看门狗）：RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-004-rp2040-rp2350-cross-peripheral-clock）。
8. **模块接线、探针与保护对照**：RP2040：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；RP2350：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-rp2040-rp2350-cross-peripheral-clock）。
9. **错误码/现象与定位方法对照**：RP2040：PLL 设置超出手册范围/未锁定即切换导致跑飞；clock_gpio_init 设置到非支持 GPIO 导致无输出；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；RP2350：PLL 设置超出手册范围/未锁定即切换导致跑飞；clock_gpio_init 设置到非支持 GPIO 导致无输出；RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 RP2040 的 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 与 RP2350 的 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock）。
10. **边界条件、版本与低功耗/安全对照**：RP2040：RP2040 默认运行在片内 ROSC/PLL 设置（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并采用 clk_gpout 输出到 GPIO 供示波器实测；修改系统时钟后务必同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；RP2350：RP2350 默认运行在片内 ROSC/PLL 设置（150 MHz（默认来自 12 MHz XOSC + PLL）），可提升/降低 clk_sys 并采用 clk_gpout 输出到 GPIO 供示波器实测；修改系统时钟后务必同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock）。
11. **从 RP2040 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2350 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-rp2040-rp2350-cross-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-rp2040-rp2350-cross-peripheral-clock；RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | RP2040：CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | RP2350：CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | RP2040 与 RP2350 的差异：RP2040 默认运行在片内 ROSC/PLL 配置（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；RP2350 默认运行在片内 ROSC/PLL 配置（150 MHz（默认来自 12 MHz XOSC + PLL）），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低功耗定时器时钟源）。 |
| 时钟/复位/定时器寄存器 | RP2040：CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | RP2350：CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | RP2040 与 RP2350 的差异：修改系统时钟后必须同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；修改系统时钟后必须同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低功耗定时器时钟源）。 |
| 看门狗/低功耗寄存器 | RP2040：XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | RP2350：XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | RP2040 与 RP2350 的差异：XOSC 起振失败会阻塞时钟初始化，需检查晶振与负载电容；XOSC 起振失败会阻塞时钟初始化，需检查晶振与负载电容；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低功耗定时器时钟源）。 |
| 状态/错误标志 | RP2040：panic: ...（assert/内存越界） | RP2350：hardware_alarm_claim: no free alarms（alarm_pool 用尽） | RP2040 与 RP2350 的差异：Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低功耗定时器时钟源）。 |
| 配置顺序与回读 | RP2040：RESETS->RESET / RESET_DONE（外设复位控制） | RP2350：RESETS->RESET / RESET_DONE（外设复位控制） | RP2040 与 RP2350 的差异：RP2040 默认运行在片内 ROSC/PLL 配置（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；RP2350 默认运行在片内 ROSC/PLL 配置（150 MHz（默认来自 12 MHz XOSC + PLL）），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低功耗定时器时钟源）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 RP2040 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（低功耗定时器时钟源） |
| 中断优先级 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 RP2040 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-004
// 主题: 低功耗定时器时钟源
#include "pico/stdlib.h"
#include "hardware/clocks.h"
void r06_clock_init(void) {
    bool ok = set_sys_clock_khz(133000, true);
    (void)ok;
    uint32_t sys_hz = clock_get_hz(clk_sys);
    (void)sys_hz;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-004
// 主题: 低功耗定时器时钟源
#include "pico/stdlib.h"
#include "hardware/clocks.h"
void r06_clock_init(void) {
    bool ok = set_sys_clock_khz(150000, true);
    (void)ok;
    uint32_t sys_hz = clock_get_hz(clk_sys);
    (void)sys_hz;
}
```

## 使用与核验建议

联调 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「低功耗定时器时钟源」前，先读清 GPIO0/GPIO1（UART0/I2C0 复用） 与 PLL 设定超出手册范围/未锁定即切换导致跑飞 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-004-rp2040-rp2350-cross-peripheral-clock）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-rp2040-rp2350-cross-peripheral-clock）。

## 易错点与边界条件

- PLL 设置超出手册范围/未锁定即切换导致跑飞（本表 R06-004-rp2040-rp2350-cross-peripheral-clock 观察项）。
- clock_gpio_init 设置到非支持 GPIO 导致无输出（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock 观察项）。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO0/GPIO1（UART0/I2C0 复用） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 版本边界：R06-004-rp2040-rp2350-cross-peripheral-clock 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-rp2040-rp2350-cross-peripheral-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-rp2040-rp2350-cross-peripheral-clock 迁移前先核对「低功耗定时器时钟源」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO0/GPIO1（UART0/I2C0 复用） 与 PLL 配置超出手册范围/未锁定即切换导致跑飞），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 RP2040 迁到 RP2350 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 RP2040 与 RP2350 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO0/GPIO1（UART0/I2C0 复用） 与 PLL 配置超出手册范围/未锁定即切换导致跑飞 的差异（R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 RP2040 的时钟树、中断优先级与看门狗配置改写为 RP2350 对应寄存器/接口，逐项回读并测节拍（R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 步骤 3（RTOS/API/配置宏）：把 RP2040 的 sleep_goto_dormant_until_pin() 改写为 RP2350 的 powman_set_power_mode()，迁移任务/队列/信号量/定时器与配置宏（R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 PLL 配置超出手册范围/未锁定即切换导致跑飞 与 PLL 配置超出手册范围/未锁定即切换导致跑飞，用 `picotool reboot -u` 与 `picotool reboot -u` 留证并定位（R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 步骤 5（验证/回归）：在 RP2350 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-rp2040-rp2350-cross-peripheral-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「低功耗定时器时钟源」在 GPIO0/GPIO1（UART0/I2C0 复用） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并比对 `CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能）` 的读回值（R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 任务 B：以 PLL 设定超出手册范围/未锁定即切换导致跑飞 作交叉查验，对照 `CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频）` 与 `GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 任务 C：构造「clk_peri 频率变化导致 UART 波特率/SPI 时钟错误」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-004｜本表 R06-004-rp2040-rp2350-cross-peripheral-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 低功耗定时器时钟源 | 域: 时钟树与定时源 | 焦点: GPIO0/GPIO1（UART0/I2C0 复用）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO4/GPIO5（I2C0）；GPIO10–GPIO13（SPI1/HSTX 复用） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） / GPIO2/GPIO3（I2C1/UART0） 的复用、电平、调试口与时钟约束 | R06-004-P150 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 13 ms；超时示例 2848 ms | POWMAN_* 控制/状态寄存器（按 TRM） / CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能）；示例位域 0x29，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-004-R372 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 580 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T857 |
| 保护/恢复与错误项 | 错误示例：XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E238 |
| 复核命令与证据 | `ninja -C build` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-004-C522 |

- 本页核对顺序：GPIO4/GPIO5（I2C0） → POWMAN_* 控制/状态寄存器（按 TRM） → XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） → `ninja -C build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）。
- 本页唯一编号：R06-004-rp2040-rp2350-cross-peripheral-clock-5716；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO2/GPIO3（I2C1/UART0）（本页 R06-004-rp2040-rp2350-cross-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO0/GPIO1（UART0/I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | sleep_goto_dormant_until_pin() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `picotool load -x build/blink.uf2` | R06-004-rp2040-rp2350-cross-peripheral-clock-S1-1536 |
| 快照 2（时钟树与定时源） | GPIO2/GPIO3（I2C1/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | powman_set_power_mode() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool reboot -u` | R06-004-rp2040-rp2350-cross-peripheral-clock-S2-1990 |
| 快照 3（时钟树与定时源） | GPIO4/GPIO5（I2C0） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | set_sys_clock_khz() / set_sys_clock_pll() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-004-rp2040-rp2350-cross-peripheral-clock-S3-3674 |
| 快照 4（时钟树与定时源） | GPIO6–GPIO9（SPI0） | RESETS->RESET / RESET_DONE（外设复位控制） | clock_get_hz() | 时钟切换时未等待目标时钟稳定导致外设异常 | `ninja -C build` | R06-004-rp2040-rp2350-cross-peripheral-clock-S4-3043 |
| 快照 5（时钟树与定时源） | GPIO10–GPIO13（SPI1/HSTX 复用） | POWMAN_* 控制/状态寄存器（按 TRM） | clock_gpio_init() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `picotool info -a build/blink.uf2` | R06-004-rp2040-rp2350-cross-peripheral-clock-S5-2303 |
| 快照 6（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | sleep_run_from_xosc() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `picotool load -x build/blink.uf2` | R06-004-rp2040-rp2350-cross-peripheral-clock-S6-1767 |
| 快照 7（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | sleep_goto_dormant_until_pin() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `picotool reboot -u` | R06-004-rp2040-rp2350-cross-peripheral-clock-S7-5752 |
| 快照 8（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | powman_set_power_mode() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-004-rp2040-rp2350-cross-peripheral-clock-S8-0144 |
| 快照 9（时钟树与定时源） | GPIO0/GPIO1（UART0/I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | set_sys_clock_khz() / set_sys_clock_pll() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-004-rp2040-rp2350-cross-peripheral-clock-S9-4366 |
| 快照 10（时钟树与定时源） | GPIO2/GPIO3（I2C1/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | clock_get_hz() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `picotool info -a build/blink.uf2` | R06-004-rp2040-rp2350-cross-peripheral-clock-S10-2276 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=226MHz APB=14MHz TICK=368Hz PPM=36 TRIM=0x09` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V388 |
| V2 | `SYSCLK=70MHz APB=100MHz TICK=576Hz PPM=3 TRIM=0xC5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V777 |
| V3 | `SYSCLK=416MHz APB=38MHz TICK=983Hz PPM=38 TRIM=0xD1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V910 |
| V4 | `SYSCLK=124MHz APB=85MHz TICK=118Hz PPM=-8 TRIM=0x4A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V921 |
| V5 | `SYSCLK=331MHz APB=30MHz TICK=852Hz PPM=20 TRIM=0x9F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V391 |
| V6 | `SYSCLK=366MHz APB=44MHz TICK=240Hz PPM=0 TRIM=0x42` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V630 |
| V7 | `SYSCLK=400MHz APB=62MHz TICK=240Hz PPM=-14 TRIM=0xF1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V107 |
| V8 | `SYSCLK=188MHz APB=62MHz TICK=466Hz PPM=-9 TRIM=0x01` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V966 |
| V9 | `SYSCLK=88MHz APB=18MHz TICK=731Hz PPM=17 TRIM=0x2B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V358 |
| V10 | `SYSCLK=314MHz APB=13MHz TICK=517Hz PPM=23 TRIM=0xB4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V060 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-004-rp2040-rp2350-cross-peripheral-clock）：适用 RP2040 ↔ RP2350，主题「低功耗定时器时钟源」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-rp2040-rp2350-cross-periph-005.md)
- [上一轮同类速查表 R05](./r05-rp2040-rp2350-cross-periph-004.md)
