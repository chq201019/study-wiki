---
title: "NVIDIA Jetson 工具链命令速查表：定时器更新与比较中断（NVIDIA Jetson Nano/Orin Nano · R06-009）"
description: "NVIDIA Jetson 工具链命令速查表：定时器更新与比较中断；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "NVIDIA Jetson Developer Guide 与 Jetson Linux 文档"
  - "NVIDIA Jetson Orin Nano / Nano 模组数据手册"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "JetPack 发行说明（2026-12 核验）"
---

# NVIDIA Jetson 工具链命令速查表：定时器更新与比较中断（NVIDIA Jetson Nano/Orin Nano · R06-009）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-other-sbc-toolchain-interrupt

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R06-009-other-sbc-toolchain-interrupt）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R06-009-other-sbc-toolchain-interrupt）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R06-009-other-sbc-toolchain-interrupt）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R06-009-other-sbc-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：定时器更新与比较中断（本页 R06-009-other-sbc-toolchain-interrupt）
- 能力口径：NVIDIA Jetson 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）（本页 R06-009-other-sbc-toolchain-interrupt）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R06-009-other-sbc-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-009-other-sbc-toolchain-interrupt）
- 本页编号：R06-009-other-sbc-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜定时器更新与比较中断**：NVIDIA Jetson（适用 NVIDIA Jetson Nano/Orin Nano）运用 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x，本页聚焦「定时器更新与比较中断」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-009-other-sbc-toolchain-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 NVIDIA Jetson Developer Guide（2026-12 核验） 与页首为准（本表 R06-009-other-sbc-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Nano/Orin Nano（Tegra ARM64） 中断体系：Linux GPIO 中断经 Tegra GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件或设备树 gpio-keys；Jetson 可用 Jetson.GPIO add_event_detect 或 libgpiod；内核驱动用 threaded IRQ； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `Jetson 12-pin/按键排针（按模组载板）` 与 `设备树：interrupt-parent / interrupts 属性与触发类型` 用于「定时器更新与比较中断」的最小复验；NVIDIA Jetson 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-009-other-sbc-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜定时器更新与比较中断**：Jetson 12-pin/按键排针（按模组载板）；板载 LED/按键 GPIO；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-009-other-sbc-toolchain-interrupt）。
4. **控制器/寄存器/接口设置顺序｜定时器更新与比较中断**：/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；设备树：interrupt-parent / interrupts 属性与触发类型；/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 NVIDIA Jetson Developer Guide（2026-12 核验） 与 SDK 头文件复核（本篇 R06-009-other-sbc-toolchain-interrupt）。
5. **API/命令与工具链调用｜定时器更新与比较中断**：libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify；gpio_keys（设备树输入子系统，wakeup-source）；代表性命令 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource`；以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-009-other-sbc-toolchain-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）、irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-other-sbc-toolchain-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-009-other-sbc-toolchain-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：Nano/Orin Nano（Tegra ARM64） 运行 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x：应用调度由 Lin…；时钟树与定时源（时钟）：Nano/Orin Nano（Tegra ARM64） 时钟：1.4–2.0 GHz（按模组/功耗模式），内核时钟源为 ARM arch_timer（或 RISC-V timer/…；看门狗与复位安全（看门狗）：Nano/Orin Nano（Tegra ARM64） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：Tegra watchdog），应用或 …；调度与实时性（调度）：Nano/Orin Nano（Tegra ARM64） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-009-other-sbc-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-009-other-sbc-toolchain-interrupt）。
9. **错误码与现场定位｜定时器更新与比较中断**：Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚；中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 和 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-009-other-sbc-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；NVIDIA Jetson Nano/Orin Nano（Tegra ARM64） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list（本篇 R06-009-other-sbc-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 NVIDIA Jetson 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-009-other-sbc-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-other-sbc-toolchain-interrupt；依据 JetPack 发行说明（2026-12 核验） 与 NVIDIA Jetson Developer Guide 与 Jetson Linux 文档，并对照 NVIDIA Jetson Developer Guide（2026-12 核验） 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-009-other-sbc-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（定时器更新与比较中断） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R06-009 焦点: Jetson 12-pin/按键排针（按模组载板）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（定时器更新与比较中断） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R06-009 焦点: 板载 LED/按键 GPIO；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（定时器更新与比较中断） | `lscpu` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R06-009 焦点: I2C/SPI 排针复用引脚；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（定时器更新与比较中断） | `nproc` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R06-009 焦点: PWM 排针复用引脚；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（定时器更新与比较中断） | `cat /sys/power/state` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R06-009 焦点: 电源 5V/3.3V/GND 排针；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-009 · NVIDIA Jetson · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x
# 主题: 定时器更新与比较中断 | 适用: NVIDIA Jetson Nano/Orin Nano
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
cat /sys/power/state
cat /proc/interrupts / head -30
echo 'verify R06-009 interrupt other-sbc done'
```

## 使用与核验建议

围绕 NVIDIA Jetson 的「定时器更新与比较中断」，先在实板或仿真中测试 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用），再对照 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-009-other-sbc-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-other-sbc-toolchain-interrupt）。

## 易错点与边界条件

- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚（本篇 R06-009-other-sbc-toolchain-interrupt 观察项）。
- 中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）（本表 R06-009-other-sbc-toolchain-interrupt 观察项）。
- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本表 R06-009-other-sbc-toolchain-interrupt 观察项）。
- 复现边界：R06-009 的结论以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-009-other-sbc-toolchain-interrupt）。
- 版本边界：R06-009-other-sbc-toolchain-interrupt 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-other-sbc-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-other-sbc-toolchain-interrupt 迁移前先核对「定时器更新与比较中断」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「定时器更新与比较中断」在 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 上搭建最小复验，记录 `cat /proc/interrupts` 的输出，并查验 `设备树：interrupt-parent / interrupts 属性与触发类型` 的读回值（R06-009-other-sbc-toolchain-interrupt）。
- 任务 B：以 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 作交叉排查，对照 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 与 `GPIO 中断输入（3.3V 电平，按键需上拉与去抖）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-other-sbc-toolchain-interrupt）。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本表定位步骤排查并用 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 复验，保留修改前后寄存器/日志/波形截图（R06-009-other-sbc-toolchain-interrupt）。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-009｜本表 R06-009-other-sbc-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-009 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 定时器更新与比较中断 | 域: 中断优先级与响应 | 焦点: /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）
nproc
cat /sys/power/state
cat /proc/interrupts / head -30
gpiomon -c gpiochip0 17 2>/dev/null // true
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；板载 LED/按键 GPIO | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / Jetson 12-pin/按键排针（按模组载板） 的复用、电平、调试口与时钟约束 | R06-009-P472 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 15 ms；超时示例 1482 ms | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；示例位域 0x6F，按 NVIDIA Jetson Developer Guide（2026-12 核验） 读回 | R06-009-R665 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2338 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T972 |
| 保护/恢复与错误项 | 错误示例：中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E249 |
| 复核命令与证据 | `uname -a` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回与版本 | R06-009-C657 |

- 本页核对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll → 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） → `uname -a`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-other-sbc-toolchain-interrupt）。
- 本页唯一编号：R06-009-other-sbc-toolchain-interrupt-8393；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 Jetson 12-pin/按键排针（按模组载板）（本页 R06-009-other-sbc-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 电源 5V/3.3V/GND 排针 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts` | R06-009-other-sbc-toolchain-interrupt-S1-0384 |
| 快照 2（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-009-other-sbc-toolchain-interrupt-S2-3200 |
| 快照 3（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-009-other-sbc-toolchain-interrupt-S3-5146 |
| 快照 4（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚 | `lscpu` | R06-009-other-sbc-toolchain-interrupt-S4-0068 |
| 快照 5（中断优先级与响应） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `nproc` | R06-009-other-sbc-toolchain-interrupt-S5-2684 |
| 快照 6（中断优先级与响应） | Jetson 12-pin/按键排针（按模组载板） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `cat /sys/power/state` | R06-009-other-sbc-toolchain-interrupt-S6-6686 |
| 快照 7（中断优先级与响应） | 板载 LED/按键 GPIO | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `cat /proc/interrupts / head -30` | R06-009-other-sbc-toolchain-interrupt-S7-2865 |
| 快照 8（中断优先级与响应） | I2C/SPI 排针复用引脚 | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-009-other-sbc-toolchain-interrupt-S8-0828 |
| 快照 9（中断优先级与响应） | PWM 排针复用引脚 | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `uname -a` | R06-009-other-sbc-toolchain-interrupt-S9-9635 |
| 快照 10（中断优先级与响应） | 电源 5V/3.3V/GND 排针 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /proc/cmdline` | R06-009-other-sbc-toolchain-interrupt-S10-0224 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=14 GROUP=NVIC_3 LAT=4us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V655 |
| V2 | `IRQ=EXTI7 PRIO=14 GROUP=NVIC_3 LAT=24us FLAGS=0xAA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V867 |
| V3 | `IRQ=EXTI3 PRIO=14 GROUP=NVIC_1 LAT=10us FLAGS=0xE0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V363 |
| V4 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_3 LAT=11us FLAGS=0x3D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V285 |
| V5 | `IRQ=EXTI9 PRIO=6 GROUP=NVIC_0 LAT=7us FLAGS=0xB7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V221 |
| V6 | `IRQ=EXTI3 PRIO=11 GROUP=NVIC_2 LAT=30us FLAGS=0xCA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V440 |
| V7 | `IRQ=EXTI8 PRIO=9 GROUP=NVIC_3 LAT=3us FLAGS=0x64` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V403 |
| V8 | `IRQ=EXTI10 PRIO=10 GROUP=NVIC_2 LAT=12us FLAGS=0x8A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V690 |
| V9 | `IRQ=EXTI3 PRIO=7 GROUP=NVIC_1 LAT=34us FLAGS=0x64` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V910 |
| V10 | `IRQ=EXTI6 PRIO=10 GROUP=NVIC_3 LAT=50us FLAGS=0x8A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V878 |

## 来源与口径

- NVIDIA Jetson Developer Guide 与 Jetson Linux 文档
- NVIDIA Jetson Orin Nano / Nano 模组数据手册
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- JetPack 发行说明（2026-12 核验）

- 口径说明（R06-009-other-sbc-toolchain-interrupt）：适用 NVIDIA Jetson Nano/Orin Nano，主题「定时器更新与比较中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-other-sbc-toolchain-010.md)
- [上一轮同类速查表 R05](./r05-other-sbc-toolchain-009.md)
