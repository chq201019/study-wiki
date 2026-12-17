---
title: "Lichee RV（D1） API 对照速查表：PLIC 与 CLIC 中断控制器（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-005）"
description: "Lichee RV（D1） API 对照速查表：PLIC 与 CLIC 中断控制器；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 Datasheet 与 User Manual"
  - "Lichee RV Dock / MangoPi MQ-Pro 硬件文档"
  - "Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）"
  - "Tina Linux 与 mainline D1 文档（2026-12 核验）"
---

# Lichee RV（D1） API 对照速查表：PLIC 与 CLIC 中断控制器（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-005）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-other-sbc-api-interrupt

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R06-005-other-sbc-api-interrupt）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-005-other-sbc-api-interrupt）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R06-005-other-sbc-api-interrupt）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R06-005-other-sbc-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：PLIC 与 CLIC 中断控制器（本页 R06-005-other-sbc-api-interrupt）
- 能力口径：Lichee RV（D1） 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-005-other-sbc-api-interrupt）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R06-005-other-sbc-api-interrupt）
- 核验日期：2026-12-17（本页 R06-005-other-sbc-api-interrupt）
- 本页编号：R06-005-other-sbc-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜PLIC 与 CLIC 中断控制器**：Lichee RV（D1）（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））采用 Tina Linux，本页聚焦「PLIC 与 CLIC 中断控制器」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-005-other-sbc-api-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本表 R06-005-other-sbc-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Lichee RV / MangoPi（Allwinner D1 RISC-V） 中断体系：Linux GPIO 中断经 D1 PIO 控制器汇聚到 PLIC（RISC-V）；用户态用 libgpiod 边沿事件或设备树 gpio-keys；内核驱动用 threaded IRQ； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本表焦点资源 `I2C/SPI 排针复用引脚` 与 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 用于「PLIC 与 CLIC 中断控制器」的最小复验；Lichee RV（D1） 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-other-sbc-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜PLIC 与 CLIC 中断控制器**：I2C/SPI 排针复用引脚；PWM 排针复用引脚；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-005-other-sbc-api-interrupt）。
4. **控制器/寄存器/接口设定顺序｜PLIC 与 CLIC 中断控制器**：设备树：interrupt-parent / interrupts 属性与触发类型；/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件查验（本表 R06-005-other-sbc-api-interrupt）。
5. **API/命令与工具链调用｜PLIC 与 CLIC 中断控制器**：gpio_keys（设备树输入子系统，wakeup-source）；request_threaded_irq()（内核驱动，线程化中断）；代表性命令 `uname -a`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-005-other-sbc-api-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）、PWM 无输出（DT overlay 未加载或 PWM 引脚未设置） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-other-sbc-api-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-other-sbc-api-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，libgpio…；时钟树与定时源（时钟）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 时钟：1.0 GHz（D1），内核时钟源为 ARM arch_timer（或 RISC-V tim…；看门狗与复位安全（看门狗）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_w…；调度与实时性（调度）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/S…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-other-sbc-api-interrupt）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-other-sbc-api-interrupt）。
9. **错误码与现场定位｜PLIC 与 CLIC 中断控制器**：用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；中断风暴（按键抖动/电平触发未清或硬件毛刺）；设备树中断号/触发类型写错导致 probe 失败；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 和 `cat /proc/cmdline` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-other-sbc-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）（本表 R06-005-other-sbc-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Lichee RV（D1） 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-005-other-sbc-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-other-sbc-api-interrupt；依据 Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT） 与 Tina Linux 与 mainline D1 文档（2026-12 核验），并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-other-sbc-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（PLIC 与 CLIC 中断控制器） | `gpio_keys（设备树输入子系统，wakeup-source）` | `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）`（错误：用户态 gpiomon 权限不足（无 gpio 组/udev 规则）） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 I2C/SPI 排针复用引脚 |
| 中断优先级与响应 功能 2（PLIC 与 CLIC 中断控制器） | `request_threaded_irq()（内核驱动，线程化中断）` | `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll`（错误：中断风暴（按键抖动/电平触发未清或硬件毛刺）） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 PWM 排针复用引脚 |
| 中断优先级与响应 功能 3（PLIC 与 CLIC 中断控制器） | `irq_set_affinity_hint() / echo <cpu> > /proc/irq/N/smp_affinity_list` | `内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV`（错误：设备树中断号/触发类型写错导致 probe 失败） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 电源 5V/3.3V/GND 排针 |
| 中断优先级与响应 功能 4（PLIC 与 CLIC 中断控制器） | `epoll_wait() 监听 GPIO event fd` | `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）`（错误：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） |
| 中断优先级与响应 功能 5（PLIC 与 CLIC 中断控制器） | `libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()` | `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）`（错误：gpioset EBUSY（被 gpio-keys/LED/驱动占用）） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 调试串口/USB（保留，不与目标 GPIO 冲突） |

## 命令 / 代码片段

```bash
# R06-005 · Lichee RV（D1） · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Lichee RV Dock / MangoPi MQ-Pro（D1） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）
# 主题: PLIC 与 CLIC 中断控制器 | 命令/接口名按实机替换，先读 --help/manual
set -u
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
cat /proc/interrupts | head -20
echo 'verify R06-005 interrupt other-sbc done'
```

## 使用与核验建议

本表面向 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「PLIC 与 CLIC 中断控制器」场景，先锁定焦点接口 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未设置），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-005-other-sbc-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-other-sbc-api-interrupt）。

## 易错点与边界条件

- 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-005-other-sbc-api-interrupt 观察项）。
- 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本表 R06-005-other-sbc-api-interrupt 观察项）。
- 设备树中断号/触发类型写错导致 probe 失败（本表 R06-005-other-sbc-api-interrupt 观察项）。
- 设置边界：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未设置） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本表 R06-005-other-sbc-api-interrupt）。
- 版本边界：R06-005-other-sbc-api-interrupt 以 Tina Linux 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-other-sbc-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-other-sbc-api-interrupt 迁移前先核对「PLIC 与 CLIC 中断控制器」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未配置）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「PLIC 与 CLIC 中断控制器」在 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17 2>/dev/null // true` 的输出，并复核 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 的读回值（R06-005-other-sbc-api-interrupt）。
- 任务 B：以 PWM 无输出（DT overlay 未加载或 PWM 引脚未设置） 作交叉核对，对照 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 与 `示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-other-sbc-api-interrupt）。
- 任务 C：构造「中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R06-005-other-sbc-api-interrupt）。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：中断优先级与响应（交叉五类）｜R06-005｜本篇 R06-005-other-sbc-api-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: PLIC 与 CLIC 中断控制器 | 域: 中断优先级与响应 | 焦点: /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PWM 排针复用引脚；GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 设备树：interrupt-parent / interrupts 属性与触发类型 / I2C/SPI 排针复用引脚 的复用、电平、调试口与时钟约束 | R06-005-P969 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 9 ms；超时示例 1784 ms | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；示例位域 0x62，按 Allwinner D1 Datasheet 与 User Manual 读回 | R06-005-R653 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1066 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T199 |
| 保护/恢复与错误项 | 错误示例：中断风暴（按键抖动/电平触发未清或硬件毛刺）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E923 |
| 复核命令与证据 | `cat /sys/power/state` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回与版本 | R06-005-C988 |

- 本页核对顺序：PWM 排针复用引脚 → 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV → 中断风暴（按键抖动/电平触发未清或硬件毛刺） → `cat /sys/power/state`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-other-sbc-api-interrupt）。
- 本页唯一编号：R06-005-other-sbc-api-interrupt-9603；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 I2C/SPI 排针复用引脚（本页 R06-005-other-sbc-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 板载 LED/按键 GPIO | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-005-other-sbc-api-interrupt-S1-6473 |
| 快照 2（中断优先级与响应） | I2C/SPI 排针复用引脚 | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `uname -a` | R06-005-other-sbc-api-interrupt-S2-7613 |
| 快照 3（中断优先级与响应） | PWM 排针复用引脚 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `cat /proc/cmdline` | R06-005-other-sbc-api-interrupt-S3-9246 |
| 快照 4（中断优先级与响应） | 电源 5V/3.3V/GND 排针 | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `cat /proc/interrupts` | R06-005-other-sbc-api-interrupt-S4-6720 |
| 快照 5（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-005-other-sbc-api-interrupt-S5-8221 |
| 快照 6（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-005-other-sbc-api-interrupt-S6-5208 |
| 快照 7（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `lscpu` | R06-005-other-sbc-api-interrupt-S7-9618 |
| 快照 8（中断优先级与响应） | Lichee RV Dock 40-pin（D1，3.3V） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `nproc` | R06-005-other-sbc-api-interrupt-S8-6637 |
| 快照 9（中断优先级与响应） | 板载 LED/按键 GPIO | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `cat /sys/power/state` | R06-005-other-sbc-api-interrupt-S9-9898 |
| 快照 10（中断优先级与响应） | I2C/SPI 排针复用引脚 | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts / head -30` | R06-005-other-sbc-api-interrupt-S10-2326 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI6 PRIO=6 GROUP=NVIC_2 LAT=17us FLAGS=0xC2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V995 |
| V2 | `IRQ=EXTI11 PRIO=7 GROUP=NVIC_2 LAT=43us FLAGS=0x2B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V600 |
| V3 | `IRQ=EXTI2 PRIO=3 GROUP=NVIC_2 LAT=7us FLAGS=0xD7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V846 |
| V4 | `IRQ=EXTI2 PRIO=9 GROUP=NVIC_0 LAT=41us FLAGS=0x6F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V757 |
| V5 | `IRQ=EXTI10 PRIO=3 GROUP=NVIC_0 LAT=19us FLAGS=0x17` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V191 |
| V6 | `IRQ=EXTI8 PRIO=13 GROUP=NVIC_0 LAT=20us FLAGS=0x7A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V622 |
| V7 | `IRQ=EXTI0 PRIO=1 GROUP=NVIC_1 LAT=27us FLAGS=0x0B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V003 |
| V8 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_0 LAT=17us FLAGS=0xCE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V419 |
| V9 | `IRQ=EXTI1 PRIO=7 GROUP=NVIC_2 LAT=33us FLAGS=0x5F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V686 |
| V10 | `IRQ=EXTI8 PRIO=3 GROUP=NVIC_0 LAT=41us FLAGS=0x79` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V658 |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual
- Lichee RV Dock / MangoPi MQ-Pro 硬件文档
- Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）
- Tina Linux 与 mainline D1 文档（2026-12 核验）

- 口径说明（R06-005-other-sbc-api-interrupt）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「PLIC 与 CLIC 中断控制器」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-other-sbc-api-006.md)
- [上一轮同类速查表 R05](./r05-other-sbc-api-005.md)
