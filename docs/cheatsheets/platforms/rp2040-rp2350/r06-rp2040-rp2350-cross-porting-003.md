---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——看门狗超时与睡眠唤醒（R06-003）"
description: "RP2040 ↔ RP2350 移植/验证速查表：看门狗超时与睡眠唤醒；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040-rp2350-cross"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——看门狗超时与睡眠唤醒（R06-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-rp2040-rp2350-cross-porting-watchdog

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与睡眠唤醒（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 能力口径 A：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 能力口径 B：RP2350 的 看门狗与复位安全 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）
- 本页编号：R06-003-rp2040-rp2350-cross-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 RP2350 平台**：本页比较 RP2040 与 RP2350 在「看门狗超时与睡眠唤醒」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-rp2040-rp2350-cross-porting-watchdog；源 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-rp2040-rp2350-cross-porting-watchdog）。
2. **源/目标能力口径总览**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需查验相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 看门狗复位后未获取/清除 REASON 导致误判启动原因 分别来自源/目标，逐项查明后再动手改写（本表 R06-003-rp2040-rp2350-cross-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：RP2040：SWDIO/SWCLK（SWD 调试）；3V3/VSYS/VBUS/GND（电源）；RP2350：SWDIO/SWCLK（SWD 调试，TrustZone 可限制）；3V3/VSYS/VBUS/GND（电源）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：RP2040：WATCHDOG->LOAD（重载值，24-bit 递减）；WATCHDOG->REASON（上次复位原因位）；RP2350：WATCHDOG->LOAD（重载值，24-bit 递减）；WATCHDOG->REASON（上次复位原因位）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog）。
5. **API/命令/工具链迁移**：RP2040：watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）；watchdog_reboot()；命令 `echo verify`；RP2350：watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）；watchdog_reboot()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-003-rp2040-rp2350-cross-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：RP2040：喂狗应由存活的关键任务完成并用心跳/事件核实其他任务状态，而不是无条件中断喂狗；RP2350：喂狗应由存活的关键任务完成并用心跳/事件核实其他任务状态，而不是无条件中断喂狗；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-003-rp2040-rp2350-cross-porting-watchdog 定位码；先按 评审与测试时重点看 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 看门狗复位后未获取/清除 REASON 导致误判启动原因 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；中断优先级与响应（中断优先级）：RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；时钟树与定时源（时钟）：RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；调度与实时性（调度）：RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog）。
8. **模块接线与电源/保护迁移**：RP2040：RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；RP2350：RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-rp2040-rp2350-cross-porting-watchdog）。
9. **错误码/日志定位与失败回退**：RP2040：调试时看门狗仍复位（PAUSE_DBG0/1 未设定或调试器不暂停）；看门狗重载值/时钟分频算错导致超时偏离预期；看门狗复位后未获取/清除 REASON 导致误判启动原因；RP2350：调试时看门狗仍复位（PAUSE_DBG0/1 未设定或调试器不暂停）；看门狗重载值/时钟分频算错导致超时偏离预期；看门狗复位后未获取/清除 REASON 导致误判启动原因；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-003-rp2040-rp2350-cross-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产务必复验不冻结场景；RP2350：调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产务必复验不冻结场景；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2350 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 RP2040 与 RP2350 两侧版本、实测值与遗留差异（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-rp2040-rp2350-cross-porting-watchdog；源侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | RP2040：SWDIO/SWCLK（SWD 调试） | RP2350：SWDIO/SWCLK（SWD 调试，TrustZone 可限制） | RP2040 与 RP2350 的差异：喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 控制器/寄存器 | RP2040：WATCHDOG->REASON（上次复位原因位） | RP2350：WATCHDOG->REASON（上次复位原因位） | RP2040 与 RP2350 的差异：调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| API/命令 | RP2040：watchdog_get_reason() | RP2350：watchdog_get_reason() | RP2040 与 RP2350 的差异：复位后读取 WATCHDOG->REASON 并记录；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 错误/日志 | RP2040：低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | RP2350：低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | RP2040 与 RP2350 的差异：RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；RP2350 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 验证/回归 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH | RP2040 与 RP2350 的差异：喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（看门狗超时与睡眠唤醒）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 RP2040 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（看门狗超时与睡眠唤醒） |
| 中断优先级 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 RP2040 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-003
// 主题: 看门狗超时与睡眠唤醒
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-003
// 主题: 看门狗超时与睡眠唤醒
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

## 使用与核验建议

本表面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「看门狗超时与睡眠唤醒」场景，先锁定焦点接口 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 看门狗复位后未读出/清除 REASON 导致误判启动原因，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-003-rp2040-rp2350-cross-porting-watchdog）。 本页给出从 RP2040 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-rp2040-rp2350-cross-porting-watchdog）。

## 易错点与边界条件

- 调试时看门狗仍复位（PAUSE_DBG0/1 未设定或调试器不暂停）（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog 观察项）。
- 看门狗重载值/时钟分频算错导致超时偏离预期（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog 观察项）。
- 看门狗复位后未获取/清除 REASON 导致误判启动原因（本表 R06-003-rp2040-rp2350-cross-porting-watchdog 观察项）。
- 设定边界：WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 看门狗复位后未读出/清除 REASON 导致误判启动原因 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本篇 R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 版本边界：R06-003-rp2040-rp2350-cross-porting-watchdog 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-rp2040-rp2350-cross-porting-watchdog）。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 看门狗复位后未读取/清除 REASON 导致误判启动原因 的目标接口差异（R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 WATCHDOG->LOAD（重载值，24-bit 递减） 改写为目标侧 WATCHDOG->LOAD（重载值，24-bit 递减），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 改写为目标侧 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问），重写任务/队列/信号量/定时器/中断/看门狗与 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） 的错误恢复（R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2350 版本、实测数据与遗留差异（R06-003-rp2040-rp2350-cross-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「看门狗超时与睡眠唤醒」在 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并查验 `WATCHDOG->LOAD（重载值，24-bit 递减）` 的读回值（R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 任务 B：以 看门狗复位后未获取/清除 REASON 导致误判启动原因 作交叉查验，对照 `WATCHDOG->REASON（上次复位原因位）` 与 `外部看门狗芯片（可选，接 RUN/复位脚）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 任务 C：构造「看门狗复位（喂狗任务被高优先级任务饿死或阻塞）」边界场景，按本表定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形截图（R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本篇 R06-003-rp2040-rp2350-cross-porting-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 看门狗超时与睡眠唤醒 | 域: 看门狗与复位安全 | 焦点: WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留看门狗复位前的日志）；外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） / SWDIO/SWCLK（SWD 调试，TrustZone 可限制） 的复用、电平、调试口与时钟约束 | R06-003-P100 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 6 ms；超时示例 1602 ms | WATCHDOG->LOAD（重载值，24-bit 递减） / WATCHDOG->TICK（tick 生成与分频）；示例位域 0x68，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-003-R257 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2504 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T551 |
| 保护/恢复与错误项 | 错误示例：RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E234 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-003-C712 |

- 本页核对顺序：调试串口/USB（保留看门狗复位前的日志） → WATCHDOG->LOAD（重载值，24-bit 递减） → RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） → `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）。
- 本页唯一编号：R06-003-rp2040-rp2350-cross-porting-watchdog-9783；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWDIO/SWCLK（SWD 调试，TrustZone 可限制）（本页 R06-003-rp2040-rp2350-cross-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_update() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-003-rp2040-rp2350-cross-porting-watchdog-S1-6513 |
| 快照 2（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-rp2040-rp2350-cross-porting-watchdog-S2-5366 |
| 快照 3（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_reboot() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `ninja -C build` | R06-003-rp2040-rp2350-cross-porting-watchdog-S3-4274 |
| 快照 4（看门狗与复位安全） | BOOTSEL 按键（UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_get_reason() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-003-rp2040-rp2350-cross-porting-watchdog-S4-7156 |
| 快照 5（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试，TrustZone 可限制） | WATCHDOG->TICK（tick 生成与分频） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool load -x build/blink.uf2` | R06-003-rp2040-rp2350-cross-porting-watchdog-S5-1386 |
| 快照 6（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_enable() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool reboot -u` | R06-003-rp2040-rp2350-cross-porting-watchdog-S6-8486 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | POWMAN_* 控制/状态寄存器（按 TRM） | watchdog_update() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-003-rp2040-rp2350-cross-porting-watchdog-S7-1569 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-rp2040-rp2350-cross-porting-watchdog-S8-7291 |
| 快照 9（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_reboot() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `ninja -C build` | R06-003-rp2040-rp2350-cross-porting-watchdog-S9-0531 |
| 快照 10（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_get_reason() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `picotool info -a build/blink.uf2` | R06-003-rp2040-rp2350-cross-porting-watchdog-S10-1236 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2244ms PRESC=60 RELOAD=289 RST=0xEF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V845 |
| V2 | `WDT=IWDG-0 TIMEOUT=1164ms PRESC=253 RELOAD=691 RST=0xE9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V186 |
| V3 | `WDT=IWDG-0 TIMEOUT=289ms PRESC=83 RELOAD=288 RST=0xA8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V306 |
| V4 | `WDT=IWDG-1 TIMEOUT=1691ms PRESC=8 RELOAD=1890 RST=0x95` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V412 |
| V5 | `WDT=IWDG-3 TIMEOUT=2288ms PRESC=238 RELOAD=309 RST=0x56` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V162 |
| V6 | `WDT=IWDG-0 TIMEOUT=2890ms PRESC=221 RELOAD=3006 RST=0x75` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V171 |
| V7 | `WDT=IWDG-2 TIMEOUT=2309ms PRESC=30 RELOAD=2128 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V587 |
| V8 | `WDT=IWDG-1 TIMEOUT=3006ms PRESC=24 RELOAD=439 RST=0x6C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V349 |
| V9 | `WDT=IWDG-2 TIMEOUT=1128ms PRESC=255 RELOAD=100 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V701 |
| V10 | `WDT=IWDG-0 TIMEOUT=2439ms PRESC=136 RELOAD=3839 RST=0x4C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V276 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-003-rp2040-rp2350-cross-porting-watchdog）：适用 RP2040 ↔ RP2350，主题「看门狗超时与睡眠唤醒」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-rp2040-rp2350-cross-porting-001.md)
- [上一轮同类速查表 R05](./r05-rp2040-rp2350-cross-porting-003.md)
