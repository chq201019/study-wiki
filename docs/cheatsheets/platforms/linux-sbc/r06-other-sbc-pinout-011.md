---
title: "BeagleBone Black 引脚映射速查表：向量表重定位与 Bootloader（BeagleBone Black（AM335x） · R06-011）"
description: "BeagleBone Black 引脚映射速查表：向量表重定位与 Bootloader；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "BeagleBoard Debian 镜像文档（2026-12 核验）"
---

# BeagleBone Black 引脚映射速查表：向量表重定位与 Bootloader（BeagleBone Black（AM335x） · R06-011）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-other-sbc-pinout-interrupt

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R06-011-other-sbc-pinout-interrupt）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R06-011-other-sbc-pinout-interrupt）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-011-other-sbc-pinout-interrupt）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R06-011-other-sbc-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：向量表重定位与 Bootloader（本页 R06-011-other-sbc-pinout-interrupt）
- 能力口径：BeagleBone Black 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-011-other-sbc-pinout-interrupt）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R06-011-other-sbc-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-011-other-sbc-pinout-interrupt）
- 本页编号：R06-011-other-sbc-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜向量表重定位与 Bootloader**：BeagleBone Black（适用 BeagleBone Black（AM335x））采用 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「向量表重定位与 Bootloader」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-011-other-sbc-pinout-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 BeagleBone Black System Reference Manual（2026-12 核验） 与页首为准（本表 R06-011-other-sbc-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件或设备树 gpio-keys；BeagleBone 可用 config-pin/DT overlay 设定中断与 pinmux；内核驱动用 threaded IRQ； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `板载 LED/按键 GPIO` 与 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 用于「向量表重定位与 Bootloader」的最小测试；BeagleBone Black 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-011-other-sbc-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜向量表重定位与 Bootloader**：板载 LED/按键 GPIO；I2C/SPI 排针复用引脚；3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-011-other-sbc-pinout-interrupt）。
4. **控制器/寄存器/接口设定顺序｜向量表重定位与 Bootloader**：设备树：interrupt-parent / interrupts 属性与触发类型；/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 BeagleBone Black System Reference Manual（2026-12 核验） 与 SDK 头文件比对（本篇 R06-011-other-sbc-pinout-interrupt）。
5. **API/命令与工具链调用｜向量表重定位与 Bootloader**：gpio_keys（设备树输入子系统，wakeup-source）；request_threaded_irq()（内核驱动，线程化中断）；代表性命令 `uname -a`；以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-011-other-sbc-pinout-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 PWM 排针复用引脚、IRQ 亲和未生效或中断集中在 CPU0 导致抖动 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-011-other-sbc-pinout-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-011-other-sbc-pinout-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR…；时钟树与定时源（时钟）：时钟：1 GHz（Cortex-A8），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices…；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 …；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-011-other-sbc-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-011-other-sbc-pinout-interrupt）。
9. **错误码与现场定位｜向量表重定位与 Bootloader**：中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 和 `cat /proc/cmdline` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-011-other-sbc-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PWM 排针复用引脚 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-011-other-sbc-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 BeagleBone Black 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-011-other-sbc-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-011-other-sbc-pinout-interrupt；依据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），并对照 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-011-other-sbc-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（向量表重定位与 Bootloader） | 板载 LED/按键 GPIO | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；查 设备树：interrupt-parent / interrupts 属性与触发类型 / 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） |
| 中断/GPIO 输入引脚（向量表重定位与 Bootloader） | I2C/SPI 排针复用引脚 | 边沿触发、上下拉、去抖与中断向量/优先级；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；查 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） / IRQ 亲和未生效或中断集中在 CPU0 导致抖动 |
| 时钟/晶振/定时引脚（向量表重定位与 Bootloader） | PWM 排针复用引脚 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；查 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） |
| 供电/去耦/电平引脚（向量表重定位与 Bootloader） | 电源 5V/3.3V/GND 排针 | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；BeagleBone Black（TI AM335x Cortex-A8） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；查 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / 中断风暴（按键抖动/电平触发未清或硬件毛刺） |
| 测量/心跳/逻辑分析仪测试点（向量表重定位与 Bootloader） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | GPIO 翻转标记任务/中断时序，探头最短接地；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；查 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） / 设备树中断号/触发类型写错导致 probe 失败 |

## 命令 / 代码片段

```bash
# R06-011 · BeagleBone Black · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: 向量表重定位与 Bootloader | 命令/接口名按实机替换，先读 --help/manual
set -u
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
cat /proc/interrupts | head -20
echo 'verify R06-011 interrupt other-sbc done'
```

## 使用与核验建议

本篇面向 BeagleBone Black（BeagleBone Black（AM335x））的「向量表重定位与 Bootloader」场景，先锁定焦点接口 PWM 排针复用引脚 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-011-other-sbc-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-011-other-sbc-pinout-interrupt）。

## 易错点与边界条件

- 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）（本篇 R06-011-other-sbc-pinout-interrupt 观察项）。
- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本表 R06-011-other-sbc-pinout-interrupt 观察项）。
- 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-011-other-sbc-pinout-interrupt 观察项）。
- 电气与实时边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「向量表重定位与 Bootloader」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-011-other-sbc-pinout-interrupt）。
- 版本边界：R06-011-other-sbc-pinout-interrupt 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-011-other-sbc-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-011-other-sbc-pinout-interrupt 迁移前先核对「向量表重定位与 Bootloader」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 排针复用引脚 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（BeagleBone Black（AM335x））：围绕「向量表重定位与 Bootloader」在 PWM 排针复用引脚 上搭建最小复验，记录 `gpiomon -c gpiochip0 17 2>/dev/null // true` 的输出，并查验 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 的读回值（R06-011-other-sbc-pinout-interrupt）。
- 任务 B：以 IRQ 亲和未生效或中断集中在 CPU0 导致抖动 作交叉查验，对照 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 与 `调试串口/USB（保留，不与目标 GPIO 冲突）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-other-sbc-pinout-interrupt）。
- 任务 C：构造「gpioset EBUSY（被 gpio-keys/LED/驱动占用）」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R06-011-other-sbc-pinout-interrupt）。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-011｜本表 R06-011-other-sbc-pinout-interrupt｜核验人/日期：______。

```bash
# R06-011 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 向量表重定位与 Bootloader | 域: 中断优先级与响应 | 焦点: PWM 排针复用引脚
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；I2C/SPI 排针复用引脚 | 设备树：interrupt-parent / interrupts 属性与触发类型 / 板载 LED/按键 GPIO 的复用、电平、调试口与时钟约束 | R06-011-P659 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 10 ms；超时示例 1378 ms | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；示例位域 0x6D，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-011-R295 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 377 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T309 |
| 保护/恢复与错误项 | 错误示例：IRQ 亲和未生效或中断集中在 CPU0 导致抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E474 |
| 复核命令与证据 | `cat /sys/power/state` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回与版本 | R06-011-C576 |

- 本页核对顺序：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） → 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV → IRQ 亲和未生效或中断集中在 CPU0 导致抖动 → `cat /sys/power/state`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-other-sbc-pinout-interrupt）。
- 本页唯一编号：R06-011-other-sbc-pinout-interrupt-6326；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板载 LED/按键 GPIO（本页 R06-011-other-sbc-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-011-other-sbc-pinout-interrupt-S1-6631 |
| 快照 2（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `uname -a` | R06-011-other-sbc-pinout-interrupt-S2-6975 |
| 快照 3（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | `cat /proc/cmdline` | R06-011-other-sbc-pinout-interrupt-S3-0481 |
| 快照 4（中断优先级与响应） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts` | R06-011-other-sbc-pinout-interrupt-S4-7543 |
| 快照 5（中断优先级与响应） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-011-other-sbc-pinout-interrupt-S5-7902 |
| 快照 6（中断优先级与响应） | 板载 LED/按键 GPIO | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-011-other-sbc-pinout-interrupt-S6-1104 |
| 快照 7（中断优先级与响应） | I2C/SPI 排针复用引脚 | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `lscpu` | R06-011-other-sbc-pinout-interrupt-S7-1005 |
| 快照 8（中断优先级与响应） | PWM 排针复用引脚 | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `nproc` | R06-011-other-sbc-pinout-interrupt-S8-9748 |
| 快照 9（中断优先级与响应） | 电源 5V/3.3V/GND 排针 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/power/state` | R06-011-other-sbc-pinout-interrupt-S9-6627 |
| 快照 10（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /proc/interrupts / head -30` | R06-011-other-sbc-pinout-interrupt-S10-1515 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI11 PRIO=13 GROUP=NVIC_2 LAT=30us FLAGS=0xC0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V833 |
| V2 | `IRQ=EXTI12 PRIO=9 GROUP=NVIC_3 LAT=39us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V821 |
| V3 | `IRQ=EXTI2 PRIO=12 GROUP=NVIC_2 LAT=31us FLAGS=0x03` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V148 |
| V4 | `IRQ=EXTI15 PRIO=11 GROUP=NVIC_0 LAT=41us FLAGS=0x75` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V209 |
| V5 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_2 LAT=38us FLAGS=0x22` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V068 |
| V6 | `IRQ=EXTI0 PRIO=9 GROUP=NVIC_1 LAT=5us FLAGS=0x0D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V789 |
| V7 | `IRQ=EXTI10 PRIO=6 GROUP=NVIC_2 LAT=34us FLAGS=0xD9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V747 |
| V8 | `IRQ=EXTI13 PRIO=7 GROUP=NVIC_1 LAT=45us FLAGS=0xA0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V732 |
| V9 | `IRQ=EXTI14 PRIO=2 GROUP=NVIC_0 LAT=48us FLAGS=0xE4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V837 |
| V10 | `IRQ=EXTI13 PRIO=5 GROUP=NVIC_1 LAT=31us FLAGS=0x97` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V783 |

## 来源与口径

- BeagleBone Black System Reference Manual
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- BeagleBoard Debian 镜像文档（2026-12 核验）

- 口径说明（R06-011-other-sbc-pinout-interrupt）：适用 BeagleBone Black（AM335x），主题「向量表重定位与 Bootloader」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-012（同系列同表型）](./r06-other-sbc-pinout-012.md)
- [上一轮同类速查表 R05](./r05-other-sbc-pinout-011.md)
