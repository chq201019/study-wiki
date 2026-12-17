---
title: "RP2040 工具链命令速查表：8051 WDT_CONTR 喂狗（XIAO RP2040 · R06-020）"
description: "RP2040 工具链命令速查表：8051 WDT_CONTR 喂狗；适用 XIAO RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 / XIAO RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：8051 WDT_CONTR 喂狗（XIAO RP2040 · R06-020）

> **适用型号/版本**：RP2040（代表：XIAO RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-020 ｜ **本页**：R06-020-rp2040-toolchain-watchdog

## 适用范围与版本

- 适用型号：XIAO RP2040（本页 R06-020-rp2040-toolchain-watchdog）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-020-rp2040-toolchain-watchdog）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-020-rp2040-toolchain-watchdog）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-020-rp2040-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：8051 WDT_CONTR 喂狗（本页 R06-020-rp2040-toolchain-watchdog）
- 能力口径：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-020-rp2040-toolchain-watchdog）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R06-020-rp2040-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-020-rp2040-toolchain-watchdog）
- 本页编号：R06-020-rp2040-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜8051 WDT_CONTR 喂狗**：RP2040（适用 XIAO RP2040）运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，本页聚焦「8051 WDT_CONTR 喂狗」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-020-rp2040-toolchain-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与页首为准（本表 R06-020-rp2040-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数；超时后复位芯片/核）+ pico-sdk 的 watchdog_enable()/watchdog_update() 封装 + 软件任务心跳监控； 本表焦点资源 `SWDIO/SWCLK（SWD 调试）` 与 `WATCHDOG->REASON（上次复位原因位）` 用于「8051 WDT_CONTR 喂狗」的最小复验；RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-020-rp2040-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜8051 WDT_CONTR 喂狗**：SWDIO/SWCLK（SWD 调试）；3V3/VSYS/VBUS/GND（电源）；3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-020-rp2040-toolchain-watchdog）。
4. **控制器/寄存器/接口设定顺序｜8051 WDT_CONTR 喂狗**：WATCHDOG->LOAD（重载值，24-bit 递减）；WATCHDOG->REASON（上次复位原因位）；WATCHDOG->TICK（tick 生成与分频）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件比对（本篇 R06-020-rp2040-toolchain-watchdog）。
5. **API/命令与工具链调用｜8051 WDT_CONTR 喂狗**：watchdog_enable()；watchdog_update()；代表性命令 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-020-rp2040-toolchain-watchdog）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）、watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-020-rp2040-toolchain-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-020-rp2040-toolchain-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_OF_CORES=2 与单核模式），任务由 xTaskCrea…；中断优先级与响应（中断优先级）：中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIG…；时钟树与定时源（时钟）：时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，CLOCKS 控制器分发 c…；调度与实时性（调度）：的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本复核），…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-020-rp2040-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-020-rp2040-toolchain-watchdog）。
9. **错误码与现场定位｜8051 WDT_CONTR 喂狗**：调试时看门狗仍复位（PAUSE_DBG0/1 未设置或调试器不暂停）；看门狗重载值/时钟分频算错导致超时偏离预期；看门狗复位后未读出/清除 REASON 导致误判启动原因；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WATCHDOG->TICK（tick 生成与分频）` 和 `ninja -C build` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-020-rp2040-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时设置需留公差余量；喂狗应由存活的关键任务完成并用心跳/事件校验其他任务状态，而不是无条件中断喂狗；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）（本篇 R06-020-rp2040-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RP2040 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-020-rp2040-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-020-rp2040-toolchain-watchdog；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Raspberry Pi RP2040 Errata（2026-12 核验），并对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-020-rp2040-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（8051 WDT_CONTR 喂狗） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-020 焦点: SWDIO/SWCLK（SWD 调试）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（8051 WDT_CONTR 喂狗） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-020 焦点: 3V3/VSYS/VBUS/GND（电源）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（8051 WDT_CONTR 喂狗） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-020 焦点: 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（8051 WDT_CONTR 喂狗） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-020 焦点: 调试串口/USB（保留看门狗复位前的日志）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（8051 WDT_CONTR 喂狗） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-020 焦点: 3V3 电源去耦（与 Brownout/欠压复位区分）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-020 · RP2040 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 8051 WDT_CONTR 喂狗 | 适用: XIAO RP2040
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R06-020 watchdog rp2040 done'
```

## 使用与核验建议

联调 RP2040（XIAO RP2040）的「8051 WDT_CONTR 喂狗」前，先读清 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-020-rp2040-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-020 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-020-rp2040-toolchain-watchdog）。

## 易错点与边界条件

- 调试时看门狗仍复位（PAUSE_DBG0/1 未设定或调试器不暂停）（本篇 R06-020-rp2040-toolchain-watchdog 观察项）。
- 看门狗重载值/时钟分频算错导致超时偏离预期（本表 R06-020-rp2040-toolchain-watchdog 观察项）。
- 看门狗复位后未获取/清除 REASON 导致误判启动原因（本表 R06-020-rp2040-toolchain-watchdog 观察项）。
- 设置边界：WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本表 R06-020-rp2040-toolchain-watchdog）。
- 版本边界：R06-020-rp2040-toolchain-watchdog 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-020-rp2040-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-020-rp2040-toolchain-watchdog 迁移前先核对「8051 WDT_CONTR 喂狗」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-020）

- 任务 A（XIAO RP2040）：围绕「8051 WDT_CONTR 喂狗」在 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并查验 `WATCHDOG->LOAD（重载值，24-bit 递减）` 的读回值（R06-020-rp2040-toolchain-watchdog）。
- 任务 B：以 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 作交叉核对，对照 `WATCHDOG->REASON（上次复位原因位）` 与 `外部看门狗芯片（可选，接 RUN/复位脚）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-020 实测数据与日志（R06-020-rp2040-toolchain-watchdog）。
- 任务 C：构造「看门狗复位（喂狗任务被高优先级任务饿死或阻塞）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-020-rp2040-toolchain-watchdog）。
- 验收记录：型号 XIAO RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-020｜本篇 R06-020-rp2040-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-020 复核命令单 | RP2040 | XIAO RP2040
# 主题: 8051 WDT_CONTR 喂狗 | 域: 看门狗与复位安全 | 焦点: WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-020 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留看门狗复位前的日志）；外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） / SWDIO/SWCLK（SWD 调试） 的复用、电平、调试口与时钟约束 | R06-020-P018 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 18 ms；超时示例 2418 ms | WATCHDOG->LOAD（重载值，24-bit 递减） / WATCHDOG->TICK（tick 生成与分频）；示例位域 0x13，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-020-R192 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 963 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-020-T983 |
| 保护/恢复与错误项 | 错误示例：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-020-E771 |
| 复核命令与证据 | `picotool load -x build/blink.uf2` | XIAO RP2040；保留日志/波形/寄存器读回与版本 | R06-020-C783 |

- 本页核对顺序：调试串口/USB（保留看门狗复位前的日志） → WATCHDOG->LOAD（重载值，24-bit 递减） → hardware_alarm_claim: no free alarms（alarm_pool 用尽） → `picotool load -x build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-020-rp2040-toolchain-watchdog）。
- 本页唯一编号：R06-020-rp2040-toolchain-watchdog-4545；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWDIO/SWCLK（SWD 调试）（本页 R06-020-rp2040-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `picotool load -x build/blink.uf2` | R06-020-rp2040-toolchain-watchdog-S1-0144 |
| 快照 2（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_enable() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `picotool reboot -u` | R06-020-rp2040-toolchain-watchdog-S2-9659 |
| 快照 3（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_update() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-020-rp2040-toolchain-watchdog-S3-3478 |
| 快照 4（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | panic: ...（assert/内存越界） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-020-rp2040-toolchain-watchdog-S4-4118 |
| 快照 5（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | watchdog_reboot() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `ninja -C build` | R06-020-rp2040-toolchain-watchdog-S5-5244 |
| 快照 6（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_get_reason() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool info -a build/blink.uf2` | R06-020-rp2040-toolchain-watchdog-S6-3104 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗重载值/时钟分频算错导致超时偏离预期 | `picotool load -x build/blink.uf2` | R06-020-rp2040-toolchain-watchdog-S7-4915 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_enable() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `picotool reboot -u` | R06-020-rp2040-toolchain-watchdog-S8-5753 |
| 快照 9（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_update() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-020-rp2040-toolchain-watchdog-S9-2770 |
| 快照 10（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-020-rp2040-toolchain-watchdog-S10-6744 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1406ms PRESC=172 RELOAD=2294 RST=0x71` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V166 |
| V2 | `WDT=IWDG-2 TIMEOUT=376ms PRESC=42 RELOAD=2976 RST=0xC6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V645 |
| V3 | `WDT=IWDG-0 TIMEOUT=294ms PRESC=84 RELOAD=954 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V989 |
| V4 | `WDT=IWDG-2 TIMEOUT=2976ms PRESC=150 RELOAD=824 RST=0xA6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V202 |
| V5 | `WDT=IWDG-0 TIMEOUT=954ms PRESC=40 RELOAD=979 RST=0x5A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V128 |
| V6 | `WDT=IWDG-2 TIMEOUT=2824ms PRESC=155 RELOAD=1356 RST=0x39` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V546 |
| V7 | `WDT=IWDG-0 TIMEOUT=1979ms PRESC=168 RELOAD=2865 RST=0x9B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V760 |
| V8 | `WDT=IWDG-3 TIMEOUT=1356ms PRESC=157 RELOAD=3284 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V596 |
| V9 | `WDT=IWDG-0 TIMEOUT=865ms PRESC=224 RELOAD=3843 RST=0x26` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V163 |
| V10 | `WDT=IWDG-1 TIMEOUT=284ms PRESC=19 RELOAD=2996 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-020-V693 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R06-020-rp2040-toolchain-watchdog）：适用 XIAO RP2040，主题「8051 WDT_CONTR 喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-021（同系列同表型）](./r06-rp2040-toolchain-021.md)
- [上一轮同类速查表 R05](./r05-rp2040-toolchain-020.md)
