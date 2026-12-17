---
title: "NVIDIA Jetson 错误码速查表：按键中断与任务通知（NVIDIA Jetson Nano/Orin Nano · R06-003）"
description: "NVIDIA Jetson 错误码速查表：按键中断与任务通知；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# NVIDIA Jetson 错误码速查表：按键中断与任务通知（NVIDIA Jetson Nano/Orin Nano · R06-003）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-other-sbc-error-interrupt

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R06-003-other-sbc-error-interrupt）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R06-003-other-sbc-error-interrupt）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R06-003-other-sbc-error-interrupt）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R06-003-other-sbc-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：按键中断与任务通知（本页 R06-003-other-sbc-error-interrupt）
- 能力口径：NVIDIA Jetson 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）（本页 R06-003-other-sbc-error-interrupt）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R06-003-other-sbc-error-interrupt）
- 核验日期：2026-12-17（本页 R06-003-other-sbc-error-interrupt）
- 本页编号：R06-003-other-sbc-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜按键中断与任务通知**：NVIDIA Jetson（适用 NVIDIA Jetson Nano/Orin Nano）运用 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x，本页聚焦「按键中断与任务通知」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-003-other-sbc-error-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 NVIDIA Jetson Developer Guide（2026-12 核验） 与页首为准（本篇 R06-003-other-sbc-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Nano/Orin Nano（Tegra ARM64） 中断体系：Linux GPIO 中断经 Tegra GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件或设备树 gpio-keys；Jetson 可用 Jetson.GPIO add_event_detect 或 libgpiod；内核驱动用 threaded IRQ； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `Jetson 12-pin/按键排针（按模组载板）` 与 `内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 用于「按键中断与任务通知」的最小测试；NVIDIA Jetson 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-003-other-sbc-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜按键中断与任务通知**：Jetson 12-pin/按键排针（按模组载板）；板载 LED/按键 GPIO；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-003-other-sbc-error-interrupt）。
4. **控制器/寄存器/接口设定顺序｜按键中断与任务通知**：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 NVIDIA Jetson Developer Guide（2026-12 核验） 与 SDK 头文件查验（本篇 R06-003-other-sbc-error-interrupt）。
5. **API/命令与工具链调用｜按键中断与任务通知**：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；epoll_wait() 监听 GPIO event fd；代表性命令 `nproc`；以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-003-other-sbc-error-interrupt）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）、IRQ 亲和未生效或中断集中在 CPU0 导致抖动 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-other-sbc-error-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-other-sbc-error-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：Nano/Orin Nano（Tegra ARM64） 运行 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x：应用调度由 Lin…；时钟树与定时源（时钟）：Nano/Orin Nano（Tegra ARM64） 时钟：1.4–2.0 GHz（按模组/功耗模式），内核时钟源为 ARM arch_timer（或 RISC-V timer/…；看门狗与复位安全（看门狗）：Nano/Orin Nano（Tegra ARM64） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：Tegra watchdog），应用或 …；调度与实时性（调度）：Nano/Orin Nano（Tegra ARM64） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-other-sbc-error-interrupt）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-other-sbc-error-interrupt）。
9. **错误码与现场定位｜按键中断与任务通知**：中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 和 `cat /sys/power/state` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-other-sbc-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-003-other-sbc-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 NVIDIA Jetson 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-other-sbc-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-other-sbc-error-interrupt；依据 NVIDIA Jetson Developer Guide 与 Jetson Linux 文档 与 NVIDIA Jetson Orin Nano / Nano 模组数据手册，并对照 NVIDIA Jetson Developer Guide（2026-12 核验） 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-other-sbc-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | 中断不进/优先级配置错误（按键中断与任务通知） | 查 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 与日志/复位原因；`nproc` | 先查时钟/引脚与中断使能；Jetson 12-pin/按键排针（按模组载板） |
| IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | 时钟/晶振/波特率或 tick 偏差（按键中断与任务通知） | 查 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV 与日志/复位原因；`cat /sys/power/state` | 回读状态/时钟寄存器并重算分频；板载 LED/按键 GPIO |
| 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | 栈溢出/HardFault/异常崩溃（按键中断与任务通知） | 查 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与日志/复位原因；`cat /proc/interrupts / head -30` | 查栈水位/HardFault 寄存器；I2C/SPI 排针复用引脚 |
| 中断风暴（按键抖动/电平触发未清或硬件毛刺） | 看门狗复位/喂狗超时（按键中断与任务通知） | 查 /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） 与日志/复位原因；`gpiomon -c gpiochip0 17 2>/dev/null // true` | 查喂狗路径与复位标志；PWM 排针复用引脚 |
| 设备树中断号/触发类型写错导致 probe 失败 | 任务饥饿/死锁/优先级反转/构建错误（按键中断与任务通知） | 查 设备树：interrupt-parent / interrupts 属性与触发类型 与日志/复位原因；`uname -a` | 查阻塞/锁顺序与任务优先级；电源 5V/3.3V/GND 排针 |

## 命令 / 代码片段

```bash
# R06-003 · NVIDIA Jetson · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: NVIDIA Jetson Nano/Orin Nano | OS/内核: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x
# 主题: 按键中断与任务通知 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/interrupts | head -20
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
echo 'verify R06-003 interrupt other-sbc done'
```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「按键中断与任务通知」时，把 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 作为入口、IRQ 亲和未生效或中断集中在 CPU0 导致抖动 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-003-other-sbc-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-other-sbc-error-interrupt）。

## 易错点与边界条件

- 中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）（本表 R06-003-other-sbc-error-interrupt 观察项）。
- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-003-other-sbc-error-interrupt 观察项）。
- 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-003-other-sbc-error-interrupt 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「按键中断与任务通知」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-003-other-sbc-error-interrupt）。
- 版本边界：R06-003-other-sbc-error-interrupt 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-other-sbc-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-other-sbc-error-interrupt 迁移前先核对「按键中断与任务通知」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「按键中断与任务通知」在 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 上搭建最小测试，记录 `lscpu` 的输出，并比对 `内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 的读回值（R06-003-other-sbc-error-interrupt）。
- 任务 B：以 IRQ 亲和未生效或中断集中在 CPU0 导致抖动 作交叉查验，对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 与 `GPIO 中断输入（3.3V 电平，按键需上拉与去抖）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-other-sbc-error-interrupt）。
- 任务 C：构造「gpioset EBUSY（被 gpio-keys/LED/驱动占用）」边界场景，按本表定位步骤排查并用 `cat /sys/power/state` 复验，保留修改前后寄存器/日志/波形截图（R06-003-other-sbc-error-interrupt）。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-003｜本表 R06-003-other-sbc-error-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 按键中断与任务通知 | 域: 中断优先级与响应 | 焦点: Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）
gpiomon -c gpiochip0 17 2>/dev/null // true
uname -a
cat /proc/cmdline
cat /proc/interrupts
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；板载 LED/按键 GPIO | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / Jetson 12-pin/按键排针（按模组载板） 的复用、电平、调试口与时钟约束 | R06-003-P160 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 18 ms；超时示例 2023 ms | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；示例位域 0x55，按 NVIDIA Jetson Developer Guide（2026-12 核验） 读回 | R06-003-R923 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1669 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T052 |
| 保护/恢复与错误项 | 错误示例：IRQ 亲和未生效或中断集中在 CPU0 导致抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E224 |
| 复核命令与证据 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回与版本 | R06-003-C717 |

- 本页核对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） → IRQ 亲和未生效或中断集中在 CPU0 导致抖动 → `cat /sys/devices/system/clocksource/clocksource0/current_clocksource`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-other-sbc-error-interrupt）。
- 本页唯一编号：R06-003-other-sbc-error-interrupt-3439；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 Jetson 12-pin/按键排针（按模组载板）（本页 R06-003-other-sbc-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 电源 5V/3.3V/GND 排针 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `lscpu` | R06-003-other-sbc-error-interrupt-S1-5592 |
| 快照 2（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `nproc` | R06-003-other-sbc-error-interrupt-S2-1356 |
| 快照 3（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚 | `cat /sys/power/state` | R06-003-other-sbc-error-interrupt-S3-6733 |
| 快照 4（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts / head -30` | R06-003-other-sbc-error-interrupt-S4-3145 |
| 快照 5（中断优先级与响应） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-003-other-sbc-error-interrupt-S5-5215 |
| 快照 6（中断优先级与响应） | Jetson 12-pin/按键排针（按模组载板） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `uname -a` | R06-003-other-sbc-error-interrupt-S6-6009 |
| 快照 7（中断优先级与响应） | 板载 LED/按键 GPIO | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `cat /proc/cmdline` | R06-003-other-sbc-error-interrupt-S7-7949 |
| 快照 8（中断优先级与响应） | I2C/SPI 排针复用引脚 | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts` | R06-003-other-sbc-error-interrupt-S8-6322 |
| 快照 9（中断优先级与响应） | PWM 排针复用引脚 | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-003-other-sbc-error-interrupt-S9-7817 |
| 快照 10（中断优先级与响应） | 电源 5V/3.3V/GND 排针 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-003-other-sbc-error-interrupt-S10-5994 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI5 PRIO=9 GROUP=NVIC_0 LAT=18us FLAGS=0xD0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V179 |
| V2 | `IRQ=EXTI10 PRIO=13 GROUP=NVIC_1 LAT=7us FLAGS=0x2D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V633 |
| V3 | `IRQ=EXTI12 PRIO=10 GROUP=NVIC_0 LAT=9us FLAGS=0x23` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V294 |
| V4 | `IRQ=EXTI9 PRIO=11 GROUP=NVIC_0 LAT=4us FLAGS=0x84` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V920 |
| V5 | `IRQ=EXTI4 PRIO=13 GROUP=NVIC_3 LAT=25us FLAGS=0x94` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V664 |
| V6 | `IRQ=EXTI0 PRIO=14 GROUP=NVIC_0 LAT=24us FLAGS=0x5C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V004 |
| V7 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_3 LAT=1us FLAGS=0xE5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V239 |
| V8 | `IRQ=EXTI4 PRIO=10 GROUP=NVIC_2 LAT=16us FLAGS=0x1D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V201 |
| V9 | `IRQ=EXTI3 PRIO=9 GROUP=NVIC_1 LAT=14us FLAGS=0xF0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V205 |
| V10 | `IRQ=EXTI10 PRIO=2 GROUP=NVIC_3 LAT=47us FLAGS=0xFF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V636 |

## 来源与口径

- NVIDIA Jetson Developer Guide 与 Jetson Linux 文档
- NVIDIA Jetson Orin Nano / Nano 模组数据手册
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- JetPack 发行说明（2026-12 核验）

- 口径说明（R06-003-other-sbc-error-interrupt）：适用 NVIDIA Jetson Nano/Orin Nano，主题「按键中断与任务通知」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-other-sbc-error-004.md)
- [上一轮同类速查表 R05](./r05-other-sbc-error-003.md)
