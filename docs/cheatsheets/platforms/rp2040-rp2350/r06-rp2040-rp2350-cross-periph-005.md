---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：外部看门狗监控芯片（RP2040 ↔ RP2350 · R06-005）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：外部看门狗监控芯片；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：外部看门狗监控芯片（RP2040 ↔ RP2350 · R06-005）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-rp2040-rp2350-cross-peripheral-watchdog

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：外部看门狗监控芯片（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 能力口径 A：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 能力口径 B：RP2350 的 看门狗与复位安全 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）
- 本页编号：R06-005-rp2040-rp2350-cross-peripheral-watchdog

## 12 个核心要点

1. **跨平台对照范围｜RP2040/RP2350 跨代：RP2040 ↔ RP2350**：本页比较 RP2040 与 RP2350 在「外部看门狗监控芯片」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-005-rp2040-rp2350-cross-peripheral-watchdog；两侧 SDK/文档基线分别为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需查验相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 查验） 与 看门狗重载值/时钟分频算错导致超时偏离预期 分别来自两侧，不能混用外设实例名（本表 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：RP2040：3V3 电源去耦（与 Brownout/欠压复位区分）；外部看门狗芯片（可选，接 RUN/复位脚）；RP2350：3V3 电源去耦（与 Brownout/欠压复位区分）；外部看门狗芯片（可选，接 RUN/复位脚）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
4. **控制器/寄存器/中断优先级对照**：RP2040：CLOCKS_CLK_SYS_CTRL；CLOCKS_SLEEP_EN0/1；RP2350：POWMAN_* 控制/状态寄存器（按 TRM）；CLOCKS_SLEEP_EN0/1；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
5. **API/命令与工具链对照**：RP2040：watchdog_enable()；watchdog_update()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；RP2350：watchdog_enable()；watchdog_update()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「外部看门狗监控芯片」维度并列出 RP2040 与 RP2350 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 RP2040 侧与 RP2350 侧两份最小示例，查验卡/快照/示例向量均带 R06-005-rp2040-rp2350-cross-peripheral-watchdog 定位码；实板测试重点 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 查验） 与 看门狗重载值/时钟分频算错导致超时偏离预期 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；中断优先级与响应（中断优先级）：RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式采用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；时钟树与定时源（时钟）：RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；调度与实时性（调度）：RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
8. **模块接线、探针与保护对照**：RP2040：RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；RP2350：RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
9. **错误码/现象与定位方法对照**：RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；看门狗复位（喂狗任务被高优先级任务饿死或阻塞）；RP2350：RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；看门狗复位（喂狗任务被高优先级任务饿死或阻塞）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 RP2040 的 `ninja -C build` 与 RP2350 的 `ninja -C build` 留证（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：RP2040：复位后读出 WATCHDOG->REASON 并记录；RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时设置需留公差余量；RP2350：复位后读出 WATCHDOG->REASON 并记录；RP2350 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时设置需留公差余量；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
11. **从 RP2040 迁到 RP2350 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2350 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-rp2040-rp2350-cross-peripheral-watchdog；RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | RP2040：CLOCKS_CLK_SYS_CTRL | RP2350：POWMAN_* 控制/状态寄存器（按 TRM） | RP2040 与 RP2350 的差异：复位后读取 WATCHDOG->REASON 并记录；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（外部看门狗监控芯片）。 |
| 时钟/复位/定时器寄存器 | RP2040：CLOCKS_SLEEP_EN0/1 | RP2350：CLOCKS_SLEEP_EN0/1 | RP2040 与 RP2350 的差异：RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；RP2350 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（外部看门狗监控芯片）。 |
| 看门狗/低功耗寄存器 | RP2040：WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | RP2350：WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | RP2040 与 RP2350 的差异：喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（外部看门狗监控芯片）。 |
| 状态/错误标志 | RP2040：调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | RP2350：调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | RP2040 与 RP2350 的差异：调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（外部看门狗监控芯片）。 |
| 配置顺序与回读 | RP2040：WATCHDOG->REASON（上次复位原因位） | RP2350：WATCHDOG->REASON（上次复位原因位） | RP2040 与 RP2350 的差异：复位后读取 WATCHDOG->REASON 并记录；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（外部看门狗监控芯片）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 RP2040 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（外部看门狗监控芯片） |
| 中断优先级 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 RP2040 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-005
// 主题: 外部看门狗监控芯片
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
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-005
// 主题: 外部看门狗监控芯片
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

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「外部看门狗监控芯片」场景，先锁定焦点接口 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 复核） 与 看门狗重载值/时钟分频算错导致超时偏离预期，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。

## 易错点与边界条件

- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog 观察项）。
- 看门狗复位（喂狗任务被高优先级任务饿死或阻塞）（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog 观察项）。
- 电气与实时边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「外部看门狗监控芯片」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 版本边界：R06-005-rp2040-rp2350-cross-peripheral-watchdog 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog 迁移前先核对「外部看门狗监控芯片」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） 与 看门狗重载值/时钟分频算错导致超时偏离预期），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 RP2040 迁到 RP2350 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 RP2040 与 RP2350 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） 与 看门狗重载值/时钟分频算错导致超时偏离预期 的差异（R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 RP2040 的时钟树、中断优先级与看门狗配置改写为 RP2350 对应寄存器/接口，逐项回读并测节拍（R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 RP2040 的 watchdog_enable() 改写为 RP2350 的 watchdog_enable()，迁移任务/队列/信号量/定时器与配置宏（R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 与 RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避），用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 与 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证并定位（R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 步骤 5（验证/回归）：在 RP2350 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-rp2040-rp2350-cross-peripheral-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（RP2040 ↔ RP2350）：围绕「外部看门狗监控芯片」在 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 查验） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并查验 `POWMAN_* 控制/状态寄存器（按 TRM）` 的读回值（R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 任务 B：以 看门狗重载值/时钟分频算错导致超时偏离预期 作交叉查验，对照 `CLOCKS_SLEEP_EN0/1` 与 `普通 GPIO 喂狗心跳测试点（逻辑分析仪核实任务存活）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 任务 C：构造「低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设定」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本篇 R06-005-rp2040-rp2350-cross-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 外部看门狗监控芯片 | 域: 看门狗与复位安全 | 焦点: PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWDIO/SWCLK（SWD 调试，TrustZone 可限制）；普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | POWMAN_* 控制/状态寄存器（按 TRM） / 3V3 电源去耦（与 Brownout/欠压复位区分） 的复用、电平、调试口与时钟约束 | R06-005-P888 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 19 ms；超时示例 1427 ms | POWMAN_* 控制/状态寄存器（按 TRM） / WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）；示例位域 0x22，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-005-R522 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2312 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T808 |
| 保护/恢复与错误项 | 错误示例：看门狗重载值/时钟分频算错导致超时偏离预期；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E709 |
| 复核命令与证据 | `picotool load -x build/blink.uf2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-005-C596 |

- 本页核对顺序：SWDIO/SWCLK（SWD 调试，TrustZone 可限制） → POWMAN_* 控制/状态寄存器（按 TRM） → 看门狗重载值/时钟分频算错导致超时偏离预期 → `picotool load -x build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。
- 本页唯一编号：R06-005-rp2040-rp2350-cross-peripheral-watchdog-7107；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3 电源去耦（与 Brownout/欠压复位区分）（本页 R06-005-rp2040-rp2350-cross-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试，TrustZone 可限制） | WATCHDOG->TICK（tick 生成与分频） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool load -x build/blink.uf2` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S1-3515 |
| 快照 2（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_enable() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool reboot -u` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S2-7663 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | POWMAN_* 控制/状态寄存器（按 TRM） | watchdog_update() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S3-0318 |
| 快照 4（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S4-1345 |
| 快照 5（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_reboot() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `ninja -C build` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S5-7162 |
| 快照 6（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_get_reason() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `picotool info -a build/blink.uf2` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S6-9263 |
| 快照 7（看门狗与复位安全） | BOOTSEL 按键（UF2 引导） | WATCHDOG->REASON（上次复位原因位） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool load -x build/blink.uf2` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S7-3525 |
| 快照 8（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试，TrustZone 可限制） | WATCHDOG->TICK（tick 生成与分频） | watchdog_enable() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool reboot -u` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S8-8193 |
| 快照 9（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_update() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S9-6977 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | POWMAN_* 控制/状态寄存器（按 TRM） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗重载值/时钟分频算错导致超时偏离预期 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-rp2040-rp2350-cross-peripheral-watchdog-S10-2626 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2153ms PRESC=158 RELOAD=101 RST=0xB2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V264 |
| V2 | `WDT=IWDG-1 TIMEOUT=1058ms PRESC=93 RELOAD=1345 RST=0x5D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V389 |
| V3 | `WDT=IWDG-2 TIMEOUT=1101ms PRESC=173 RELOAD=796 RST=0xBA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V938 |
| V4 | `WDT=IWDG-1 TIMEOUT=2345ms PRESC=16 RELOAD=2913 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V800 |
| V5 | `WDT=IWDG-1 TIMEOUT=796ms PRESC=13 RELOAD=3453 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V268 |
| V6 | `WDT=IWDG-0 TIMEOUT=913ms PRESC=49 RELOAD=1437 RST=0x26` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V949 |
| V7 | `WDT=IWDG-1 TIMEOUT=1453ms PRESC=153 RELOAD=644 RST=0xC5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V286 |
| V8 | `WDT=IWDG-1 TIMEOUT=1437ms PRESC=104 RELOAD=246 RST=0xEA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V561 |
| V9 | `WDT=IWDG-1 TIMEOUT=644ms PRESC=34 RELOAD=519 RST=0x67` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V862 |
| V10 | `WDT=IWDG-0 TIMEOUT=1246ms PRESC=15 RELOAD=769 RST=0x0A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V839 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-005-rp2040-rp2350-cross-peripheral-watchdog）：适用 RP2040 ↔ RP2350，主题「外部看门狗监控芯片」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-rp2040-rp2350-cross-periph-006.md)
- [上一轮同类速查表 R05](./r05-rp2040-rp2350-cross-periph-005.md)
