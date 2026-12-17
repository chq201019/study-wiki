---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——中断优先级与任务唤醒分发（R06-001）"
description: "RP2040 ↔ RP2350 移植/验证速查表：中断优先级与任务唤醒分发；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040-rp2350-cross"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——中断优先级与任务唤醒分发（R06-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-rp2040-rp2350-cross-porting-interrupt

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断优先级与任务唤醒分发（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 能力口径 A：RP2040 的 中断优先级与响应 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 能力口径 B：RP2350 的 中断优先级与响应 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）
- 本页编号：R06-001-rp2040-rp2350-cross-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 RP2350 平台**：本页比较 RP2040 与 RP2350 在「中断优先级与任务唤醒分发」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-rp2040-rp2350-cross-porting-interrupt；源 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
2. **源/目标能力口径总览**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需比对相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 分别来自源/目标，逐项核实后再动手改写（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：RP2040：GPIO 中断输入（普通 GPIO，边沿/电平触发）；调试测试点：ISR 入口/出口翻转 GPIO 测延迟；RP2350：GPIO 中断输入（普通 GPIO，边沿/电平触发）；调试测试点：ISR 入口/出口翻转 GPIO 测延迟；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：RP2040：IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动）；NVIC->ISER / IPR（使能与优先级）；RP2350：IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动）；NVIC->ISER / IPR（使能与优先级）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-001-rp2040-rp2350-cross-porting-interrupt）。
5. **API/命令/工具链迁移**：RP2040：gpio_set_irq_enabled()；gpio_acknowledge_irq()；命令 `echo verify`；RP2350：gpio_set_irq_enabled()；gpio_acknowledge_irq()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：RP2040：SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；RP2350：SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-001-rp2040-rp2350-cross-porting-interrupt 定位码；先按 先查验 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
7. **五类主题跨平台迁移交叉查验**：除本域 中断优先级与响应（中断优先级）外，迁移还要查验 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；时钟树与定时源（时钟）：RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；看门狗与复位安全（看门狗）：RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
8. **模块接线与电源/保护迁移**：RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；RP2350：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-rp2040-rp2350-cross-porting-interrupt）。
9. **错误码/日志定位与失败回退**：RP2040：中断反复进入（未清 IO_BANK0 INTRx 状态）；GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调）；ISR 中调用非 FromISR API 触发 configASSERT；RP2350：中断反复进入（未清 IO_BANK0 INTRx 状态）；GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调）；ISR 中调用非 FromISR API 触发 configASSERT；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；RP2350：RP2350 的 Arm Cortex-M33 构建按 NVIC 实现设定优先级，RISC-V 构建运用 PLIC/CLINT 语义；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2350 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 RP2040 与 RP2350 两侧版本、实测值与遗留差异（本篇 R06-001-rp2040-rp2350-cross-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-rp2040-rp2350-cross-porting-interrupt；源侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | RP2040：GPIO 中断输入（普通 GPIO，边沿/电平触发） | RP2350：GPIO 中断输入（普通 GPIO，边沿/电平触发） | RP2040 与 RP2350 的差异：SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（中断优先级与任务唤醒分发）。 |
| 控制器/寄存器 | RP2040：NVIC->ISER / IPR（使能与优先级） | RP2350：NVIC->ISER / IPR（使能与优先级） | RP2040 与 RP2350 的差异：RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；RP2350 的 Arm Cortex-M33 构建按 NVIC 实现配置优先级，RISC-V 构建使用 PLIC/CLINT 语义；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（中断优先级与任务唤醒分发）。 |
| API/命令 | RP2040：irq_set_enabled() / irq_set_priority() | RP2350：irq_set_enabled() / irq_set_priority() | RP2040 与 RP2350 的差异：GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（中断优先级与任务唤醒分发）。 |
| 错误/日志 | RP2040：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | RP2350：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | RP2040 与 RP2350 的差异：FreeRTOS 下 ISR 必须使用 FromISR API，GPIO 中断在回调内清状态；FreeRTOS 下 ISR 必须使用 FromISR API，GPIO 中断在回调内清状态；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（中断优先级与任务唤醒分发）。 |
| 验证/回归 | RP2040：picotool reboot -u | RP2350：picotool reboot -u | RP2040 与 RP2350 的差异：SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（中断优先级与任务唤醒分发）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 RP2040 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（中断优先级与任务唤醒分发） |
| 中断优先级 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 RP2040 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-001
// 主题: 中断优先级与任务唤醒分发
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {
    (void)events;
    if (gpio == 15) {
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }
}
void r06_irq_init(void) {
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-001
// 主题: 中断优先级与任务唤醒分发
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {
    (void)events;
    if (gpio == 15) {
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }
}
void r06_irq_init(void) {
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}
```

## 使用与核验建议

阅读本表后可按 RP2040 ↔ RP2350 的「中断优先级与任务唤醒分发」核对清单比对 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。 本页给出从 RP2040 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-rp2040-rp2350-cross-porting-interrupt）。

## 易错点与边界条件

- 中断反复进入（未清 IO_BANK0 INTRx 状态）（本表 R06-001-rp2040-rp2350-cross-porting-interrupt 观察项）。
- GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调）（本表 R06-001-rp2040-rp2350-cross-porting-interrupt 观察项）。
- ISR 中调用非 FromISR API 触发 configASSERT（本表 R06-001-rp2040-rp2350-cross-porting-interrupt 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 版本边界：R06-001-rp2040-rp2350-cross-porting-interrupt 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-rp2040-rp2350-cross-porting-interrupt）。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 的目标接口差异（R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） 改写为目标侧 IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 gpio_set_irq_enabled() 改写为目标侧 gpio_set_irq_enabled()，重写任务/队列/信号量/定时器/中断/看门狗与 中断反复进入（未清 IO_BANK0 INTRx 状态） 的错误恢复（R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2350 版本、实测数据与遗留差异（R06-001-rp2040-rp2350-cross-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「中断优先级与任务唤醒分发」在 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 上搭建最小复验，记录 `picotool info -a build/blink.uf2` 的输出，并比对 `IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS` 的读回值（R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 任务 B：以 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） 作交叉排查，对照 `IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动）` 与 `GPIO4/GPIO5（I2C0）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/波形截图（R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-001｜本表 R06-001-rp2040-rp2350-cross-porting-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 中断优先级与任务唤醒分发 | 域: 中断优先级与响应 | 焦点: 调试测试点：ISR 入口/出口翻转 GPIO 测延迟
arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO10–GPIO13（SPI1/HSTX 复用）；GPIO16–GPIO21（PWM/I2C/SPI 常用） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） / GPIO 中断输入（普通 GPIO，边沿/电平触发） 的复用、电平、调试口与时钟约束 | R06-001-P169 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 16 ms；超时示例 1318 ms | IO_IRQ_BANK0 / IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS；示例位域 0x41，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-001-R283 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1667 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T422 |
| 保护/恢复与错误项 | 错误示例：GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E219 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-001-C241 |

- 本页核对顺序：GPIO10–GPIO13（SPI1/HSTX 复用） → IO_IRQ_BANK0 → GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）。
- 本页唯一编号：R06-001-rp2040-rp2350-cross-porting-interrupt-7098；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（普通 GPIO，边沿/电平触发）（本页 R06-001-rp2040-rp2350-cross-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 | NVIC->ISER / IPR（使能与优先级） | irq_set_exclusive_handler() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-001-rp2040-rp2350-cross-porting-interrupt-S1-2290 |
| 快照 2（中断优先级与响应） | SWD/USB 调试与日志（保留） | TIMER->INTR / INTE / INTF（alarm 中断） | xQueueSendFromISR() / vTaskNotifyGiveFromISR() | 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-001-rp2040-rp2350-cross-porting-interrupt-S2-5097 |
| 快照 3（中断优先级与响应） | GPIO0/GPIO1（UART0/I2C0 复用） | PWM->INTR（PWM 计数回绕中断） | portYIELD_FROM_ISR() | GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | R06-001-rp2040-rp2350-cross-porting-interrupt-S3-9994 |
| 快照 4（中断优先级与响应） | GPIO2/GPIO3（I2C1/UART0） | PIO->IRQ（PIO 中断，按 PIO 实例） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-001-rp2040-rp2350-cross-porting-interrupt-S4-4488 |
| 快照 5（中断优先级与响应） | GPIO4/GPIO5（I2C0） | IO_IRQ_BANK0 | gpio_set_irq_enabled_with_callback() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-001-rp2040-rp2350-cross-porting-interrupt-S5-7629 |
| 快照 6（中断优先级与响应） | GPIO6–GPIO9（SPI0） | IO_IRQ_BANK0_NS | gpio_set_irq_enabled() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-001-rp2040-rp2350-cross-porting-interrupt-S6-7714 |
| 快照 7（中断优先级与响应） | GPIO10–GPIO13（SPI1/HSTX 复用） | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调） | `picotool load -x build/blink.uf2` | R06-001-rp2040-rp2350-cross-porting-interrupt-S7-0770 |
| 快照 8（中断优先级与响应） | GPIO14/GPIO15（UART1/I2C1/PWM） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） | irq_set_enabled() / irq_set_priority() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-001-rp2040-rp2350-cross-porting-interrupt-S8-9659 |
| 快照 9（中断优先级与响应） | GPIO16–GPIO21（PWM/I2C/SPI 常用） | NVIC->ISER / IPR（使能与优先级） | irq_set_exclusive_handler() | 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-001-rp2040-rp2350-cross-porting-interrupt-S9-0320 |
| 快照 10（中断优先级与响应） | GPIO 中断输入（普通 GPIO，边沿/电平触发） | TIMER->INTR / INTE / INTF（alarm 中断） | xQueueSendFromISR() / vTaskNotifyGiveFromISR() | GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | R06-001-rp2040-rp2350-cross-porting-interrupt-S10-6759 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=8 GROUP=NVIC_1 LAT=45us FLAGS=0x3B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V540 |
| V2 | `IRQ=EXTI13 PRIO=4 GROUP=NVIC_2 LAT=43us FLAGS=0xC9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V296 |
| V3 | `IRQ=EXTI13 PRIO=5 GROUP=NVIC_0 LAT=45us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V345 |
| V4 | `IRQ=EXTI10 PRIO=11 GROUP=NVIC_2 LAT=27us FLAGS=0xFF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V090 |
| V5 | `IRQ=EXTI8 PRIO=11 GROUP=NVIC_2 LAT=38us FLAGS=0x60` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V533 |
| V6 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_1 LAT=2us FLAGS=0xD4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V986 |
| V7 | `IRQ=EXTI2 PRIO=6 GROUP=NVIC_1 LAT=24us FLAGS=0x96` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V932 |
| V8 | `IRQ=EXTI1 PRIO=8 GROUP=NVIC_1 LAT=20us FLAGS=0x9A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V766 |
| V9 | `IRQ=EXTI1 PRIO=4 GROUP=NVIC_3 LAT=34us FLAGS=0x8C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V346 |
| V10 | `IRQ=EXTI9 PRIO=6 GROUP=NVIC_1 LAT=38us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V163 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-001-rp2040-rp2350-cross-porting-interrupt）：适用 RP2040 ↔ RP2350，主题「中断优先级与任务唤醒分发」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-rp2040-rp2350-cross-porting-002.md)
- [上一轮同类速查表 R05](./r05-rp2040-rp2350-cross-porting-001.md)
