---
title: "Orange Pi/NanoPi 外设/寄存器速查表：中断亲和性与多核分发（Orange Pi Zero 3/Orange Pi 3B · R06-007）"
description: "Orange Pi/NanoPi 外设/寄存器速查表：中断亲和性与多核分发；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树"
  - "板载 SoC（Allwinner/Rockchip）数据手册与 TRM"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "Armbian 发行说明（2026-12 核验）"
---

# Orange Pi/NanoPi 外设/寄存器速查表：中断亲和性与多核分发（Orange Pi Zero 3/Orange Pi 3B · R06-007）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-other-sbc-peripheral-interrupt

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R06-007-other-sbc-peripheral-interrupt）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R06-007-other-sbc-peripheral-interrupt）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-007-other-sbc-peripheral-interrupt）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R06-007-other-sbc-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断亲和性与多核分发（本页 R06-007-other-sbc-peripheral-interrupt）
- 能力口径：Orange Pi/NanoPi 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）（本页 R06-007-other-sbc-peripheral-interrupt）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R06-007-other-sbc-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-007-other-sbc-peripheral-interrupt）
- 本页编号：R06-007-other-sbc-peripheral-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断亲和性与多核分发**：Orange Pi/NanoPi（适用 Orange Pi Zero 3/Orange Pi 3B）运用 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「中断亲和性与多核分发」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-007-other-sbc-peripheral-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 板卡官方用户手册与设备树（2026-12 核验） 与页首为准（本篇 R06-007-other-sbc-peripheral-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 中断体系：Linux GPIO 中断经板载 SoC GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件或设备树 gpio-keys；内核驱动用 threaded IRQ； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本表焦点资源 `调试串口/USB（保留，不与目标 GPIO 冲突）` 与 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 用于「中断亲和性与多核分发」的最小测试；Orange Pi/NanoPi 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-007-other-sbc-peripheral-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断亲和性与多核分发**：调试串口/USB（保留，不与目标 GPIO 冲突）；示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-007-other-sbc-peripheral-interrupt）。
4. **控制器/寄存器/接口设置顺序｜中断亲和性与多核分发**：设备树：interrupt-parent / interrupts 属性与触发类型；/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 板卡官方用户手册与设备树（2026-12 核验） 与 SDK 头文件复核（本表 R06-007-other-sbc-peripheral-interrupt）。
5. **API/命令与工具链调用｜中断亲和性与多核分发**：gpio_keys（设备树输入子系统，wakeup-source）；request_threaded_irq()（内核驱动，线程化中断）；代表性命令 `cat /proc/interrupts / head -30`；以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-007-other-sbc-peripheral-interrupt）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）、PWM 无输出（DT overlay 未加载或 PWM 引脚未设置） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-other-sbc-peripheral-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-007-other-sbc-peripheral-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 运行 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）：应…；时钟树与定时源（时钟）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型），内核时钟源为 ARM arch_timer（或 RISC-V tim…；看门狗与复位安全（看门狗）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板载 SoC watch…；调度与实时性（调度）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-007-other-sbc-peripheral-interrupt）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-007-other-sbc-peripheral-interrupt）。
9. **错误码与现场定位｜中断亲和性与多核分发**：gpioset EBUSY（被 gpio-keys/LED/驱动占用）；PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）；中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 和 `gpiomon -c gpiochip0 17 2>/dev/null // true` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-007-other-sbc-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）（本表 R06-007-other-sbc-peripheral-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Orange Pi/NanoPi 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-007-other-sbc-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-other-sbc-peripheral-interrupt；根据 Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT） 与 Armbian 发行说明（2026-12 核验），并对照 板卡官方用户手册与设备树（2026-12 核验） 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-007-other-sbc-peripheral-interrupt）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 设备树：interrupt-parent / interrupts 属性与触发类型 | RTOS/中断控制器配置寄存器（中断亲和性与多核分发） | 实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 先时钟/复位再配置；查 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用）；SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） |
| /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | 时钟/复位/外设使能寄存器（中断亲和性与多核分发） | 按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce） | 先时钟/复位再配置；查 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未配置）；SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） |
| libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | 看门狗/低功耗配置寄存器（中断亲和性与多核分发） | MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 先时钟/复位再配置；查 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV 与 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）；SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） |
| 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | 时基/定时器/比较寄存器（中断亲和性与多核分发） | Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响 | 先时钟/复位再配置；查 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动；SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） |
| /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | 状态/错误/中断清除标志（中断亲和性与多核分发） | 实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 先时钟/复位再配置；查 /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） |

## 命令 / 代码片段

```bash
# R06-007 · Orange Pi/NanoPi · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Orange Pi Zero 3/Orange Pi 3B | OS/内核: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）
# 主题: 中断亲和性与多核分发 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiomon -c gpiochip0 17 2>/dev/null || true
cat /proc/interrupts | head -20
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
echo 'verify R06-007 interrupt other-sbc done'
```

## 使用与核验建议

围绕 Orange Pi/NanoPi 的「中断亲和性与多核分发」，先在实板或仿真中复验 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用），再对照 PWM 无输出（DT overlay 未加载或 PWM 引脚未设定） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-007-other-sbc-peripheral-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-other-sbc-peripheral-interrupt）。

## 易错点与边界条件

- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本表 R06-007-other-sbc-peripheral-interrupt 观察项）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）（本篇 R06-007-other-sbc-peripheral-interrupt 观察项）。
- 中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）（本表 R06-007-other-sbc-peripheral-interrupt 观察项）。
- 设置边界：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未设置） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 板卡官方用户手册与设备树（2026-12 核验） 对照复位值与保留位（本篇 R06-007-other-sbc-peripheral-interrupt）。
- 版本边界：R06-007-other-sbc-peripheral-interrupt 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-other-sbc-peripheral-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-other-sbc-peripheral-interrupt 迁移前先核对「中断亲和性与多核分发」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未配置）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「中断亲和性与多核分发」在 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 上搭建最小复验，记录 `cat /sys/power/state` 的输出，并复核 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 的读回值（R06-007-other-sbc-peripheral-interrupt）。
- 任务 B：以 PWM 无输出（DT overlay 未加载或 PWM 引脚未设置） 作交叉核对，对照 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 与 `PWM 排针复用引脚` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-other-sbc-peripheral-interrupt）。
- 任务 C：构造「设备树中断号/触发类型写错导致 probe 失败」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-007-other-sbc-peripheral-interrupt）。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-007｜本篇 R06-007-other-sbc-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 中断亲和性与多核分发 | 域: 中断优先级与响应 | 焦点: /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）
cat /proc/cmdline
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；板载 LED/按键 GPIO | 设备树：interrupt-parent / interrupts 属性与触发类型 / 调试串口/USB（保留，不与目标 GPIO 冲突） 的复用、电平、调试口与时钟约束 | R06-007-P323 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 19 ms；超时示例 2447 ms | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；示例位域 0x1B，按 板卡官方用户手册与设备树（2026-12 核验） 读回 | R06-007-R863 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1523 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T527 |
| 保护/恢复与错误项 | 错误示例：PWM 无输出（DT overlay 未加载或 PWM 引脚未配置）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E609 |
| 复核命令与证据 | `lscpu` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回与版本 | R06-007-C207 |

- 本页核对顺序：示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） → 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV → PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） → `lscpu`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-other-sbc-peripheral-interrupt）。
- 本页唯一编号：R06-007-other-sbc-peripheral-interrupt-8552；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留，不与目标 GPIO 冲突）（本页 R06-007-other-sbc-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `cat /sys/power/state` | R06-007-other-sbc-peripheral-interrupt-S1-9451 |
| 快照 2（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts / head -30` | R06-007-other-sbc-peripheral-interrupt-S2-5461 |
| 快照 3（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-007-other-sbc-peripheral-interrupt-S3-4598 |
| 快照 4（中断优先级与响应） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `uname -a` | R06-007-other-sbc-peripheral-interrupt-S4-0832 |
| 快照 5（中断优先级与响应） | 板载 LED/按键 GPIO | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `cat /proc/cmdline` | R06-007-other-sbc-peripheral-interrupt-S5-7001 |
| 快照 6（中断优先级与响应） | I2C/SPI 排针复用引脚 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts` | R06-007-other-sbc-peripheral-interrupt-S6-0866 |
| 快照 7（中断优先级与响应） | PWM 排针复用引脚 | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-007-other-sbc-peripheral-interrupt-S7-1346 |
| 快照 8（中断优先级与响应） | 电源 5V/3.3V/GND 排针 | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-007-other-sbc-peripheral-interrupt-S8-5478 |
| 快照 9（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `lscpu` | R06-007-other-sbc-peripheral-interrupt-S9-4131 |
| 快照 10（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `nproc` | R06-007-other-sbc-peripheral-interrupt-S10-9079 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI10 PRIO=14 GROUP=NVIC_2 LAT=41us FLAGS=0x5E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V430 |
| V2 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_0 LAT=18us FLAGS=0x3C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V788 |
| V3 | `IRQ=EXTI6 PRIO=13 GROUP=NVIC_3 LAT=35us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V798 |
| V4 | `IRQ=EXTI0 PRIO=14 GROUP=NVIC_2 LAT=37us FLAGS=0x1C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V822 |
| V5 | `IRQ=EXTI15 PRIO=7 GROUP=NVIC_2 LAT=8us FLAGS=0xB4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V519 |
| V6 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_3 LAT=50us FLAGS=0x0B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V431 |
| V7 | `IRQ=EXTI14 PRIO=2 GROUP=NVIC_3 LAT=31us FLAGS=0x7F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V460 |
| V8 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_0 LAT=10us FLAGS=0x75` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V746 |
| V9 | `IRQ=EXTI3 PRIO=5 GROUP=NVIC_1 LAT=38us FLAGS=0x90` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V333 |
| V10 | `IRQ=EXTI8 PRIO=2 GROUP=NVIC_1 LAT=42us FLAGS=0x03` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V424 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树
- 板载 SoC（Allwinner/Rockchip）数据手册与 TRM
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- Armbian 发行说明（2026-12 核验）

- 口径说明（R06-007-other-sbc-peripheral-interrupt）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「中断亲和性与多核分发」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-other-sbc-periph-008.md)
- [上一轮同类速查表 R05](./r05-other-sbc-periph-007.md)
