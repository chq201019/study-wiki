---
title: "树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——RTC/定时器漂移校准（BeagleBone Black → 树莓派 4B/CM4 · R06-006）"
description: "树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——RTC/定时器漂移校准；适用 Raspberry Pi 4B 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 树莓派 4B/CM4 / Raspberry Pi 4B / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "BeagleBone Black System Reference Manual"
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——RTC/定时器漂移校准（BeagleBone Black → 树莓派 4B/CM4 · R06-006）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-rpi-porting-clock

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R06-006-rpi-porting-clock）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-006-rpi-porting-clock）
- 存储与 SDK：2/4/8 GB LPDDR4；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-006-rpi-porting-clock）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-006-rpi-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC/定时器漂移校准（本页 R06-006-rpi-porting-clock）
- 源平台口径：BeagleBone Black 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-006-rpi-porting-clock）
- 目标平台口径：树莓派 4B/CM4 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-006-rpi-porting-clock）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-006-rpi-porting-clock）
- 核验日期：2026-12-17（本页 R06-006-rpi-porting-clock）
- 本页编号：R06-006-rpi-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台**：本页比较 BeagleBone Black 与 树莓派 4B/CM4 在「RTC/定时器漂移校准」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-006-rpi-porting-clock；源 SDK/RTOS 基线 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 BeagleBone Black System Reference Manual（2026-12 核验），目标文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-006-rpi-porting-clock）。
2. **源/目标能力口径总览**：BeagleBone Black：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；树莓派 4B/CM4：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 cat /sys/devices/system/clocksource/clocksource0/current_clocksource 分别来自源/目标，逐项核实后再动手改写（本篇 R06-006-rpi-porting-clock）。
3. **引脚/调试/电平/供电对照**：BeagleBone Black：PWM 排针复用引脚；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；树莓派 4B/CM4：物理 11/13：GPIO17/GPIO27；物理 12：GPIO18（PWM0/时钟）；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-006-rpi-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：BeagleBone Black：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；树莓派 4B/CM4：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-006-rpi-porting-clock）。
5. **API/命令/工具链迁移**：BeagleBone Black：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；timerfd_settime() + epoll_wait()；命令 `echo verify`；树莓派 4B/CM4：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；timerfd_settime() + epoll_wait()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-006-rpi-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：BeagleBone Black：BeagleBone Black（TI AM335x Cortex-A8） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；树莓派 4B/CM4：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-006-rpi-porting-clock 定位码；先按 评审与测试时重点看 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 cat /sys/devices/system/clocksource/clocksource0/current_clocksource 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-006-rpi-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：BeagleBone Black 运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linu…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 运行 Raspberry Pi OS 12 Bo…；中断优先级与响应（中断优先级）：BeagleBone Black 中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinc…；看门狗与复位安全（看门狗）：BeagleBone Black 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watc…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /…；调度与实时性（调度）：BeagleBone Black 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-006-rpi-porting-clock）。
8. **模块接线与电源/保护迁移**：BeagleBone Black：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；树莓派 4B/CM4：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-006-rpi-porting-clock）。
9. **错误码/日志定位与失败回退**：BeagleBone Black：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；树莓派 4B/CM4：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-006-rpi-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone Black：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；树莓派 4B/CM4：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-006-rpi-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 4B/CM4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 BeagleBone Black 与 树莓派 4B/CM4 两侧版本、实测值与遗留差异（本表 R06-006-rpi-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-006-rpi-porting-clock；源侧 BeagleBone Black 依据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），目标侧 树莓派 4B/CM4 依据 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-006-rpi-porting-clock）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：PWM 排针复用引脚 | 树莓派 4B/CM4：物理 11/13：GPIO17/GPIO27 | 按「RTC/定时器漂移校准」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 控制器/寄存器/中断优先级 | BeagleBone Black：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | 树莓派 4B/CM4：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | 按「RTC/定时器漂移校准」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| RTOS API/命令/工具链 | BeagleBone Black：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 树莓派 4B/CM4：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 按「RTC/定时器漂移校准」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 错误码/喂狗/日志定位 | BeagleBone Black：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | 树莓派 4B/CM4：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | 按「RTC/定时器漂移校准」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 验证/回归/迁移清单 | BeagleBone Black：lscpu | 树莓派 4B/CM4：dtoverlay -l | 按「RTC/定时器漂移校准」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
# R06-006 · BeagleBone Black · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: RTC/定时器漂移校准 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
echo 'verify R06-006 clock other-sbc done'
```

### 树莓派 4B/CM4 侧片段

```bash
# R06-006 · 树莓派 4B/CM4 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi 4B | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: RTC/定时器漂移校准 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-006 clock rpi done'
```

## 使用与核验建议

阅读本表后可按 Raspberry Pi 4B 的「RTC/定时器漂移校准」查验清单查验 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 cat /sys/devices/system/clocksource/clocksource0/current_clocksource，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-006-rpi-porting-clock）。 本页给出从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-rpi-porting-clock）。

## 易错点与边界条件

- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-006-rpi-porting-clock 观察项）。
- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）（本篇 R06-006-rpi-porting-clock 观察项）。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本篇 R06-006-rpi-porting-clock 观察项）。
- 复现边界：R06-006 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-006-rpi-porting-clock）。
- 版本边界：R06-006-rpi-porting-clock 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-rpi-porting-clock）。

## 从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 cat /sys/devices/system/clocksource/clocksource0/current_clocksource 的目标接口差异（R06-006-rpi-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 改写为目标侧 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-rpi-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) 改写为目标侧 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)，重写任务/队列/信号量/定时器/中断/看门狗与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 的错误恢复（R06-006-rpi-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dtoverlay -l` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-rpi-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R06-006-rpi-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Raspberry Pi 4B）：围绕「RTC/定时器漂移校准」在 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 上搭建最小测试，记录 `vcgencmd measure_temp` 的输出，并比对 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 的读回值（R06-006-rpi-porting-clock）。
- 任务 B：以 cat /sys/devices/system/clocksource/clocksource0/current_clocksource 作交叉排查，对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-rpi-porting-clock）。
- 任务 C：构造「cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）」边界场景，按本篇定位步骤排查并用 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 复验，保留修改前后寄存器/日志/波形截图（R06-006-rpi-porting-clock）。
- 验收记录：型号 Raspberry Pi 4B｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：时钟树与定时源（交叉五类）｜R06-006｜本篇 R06-006-rpi-porting-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: RTC/定时器漂移校准 | 域: 时钟树与定时源 | 焦点: 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 12：GPIO18（PWM0/时钟）；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / 物理 11/13：GPIO17/GPIO27 的复用、电平、调试口与时钟约束 | R06-006-P288 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 11 ms；超时示例 2798 ms | /sys/devices/system/cpu/cpuidle/（idle 状态） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；示例位域 0x62，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-006-R462 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1871 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T304 |
| 保护/恢复与错误项 | 错误示例：RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E164 |
| 复核命令与证据 | `pinctrl get 12` | BeagleBone Black → 树莓派 4B/CM4；保留日志/波形/寄存器读回与版本 | R06-006-C710 |

- 本页核对顺序：物理 12：GPIO18（PWM0/时钟） → /sys/devices/system/cpu/cpuidle/（idle 状态） → RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） → `pinctrl get 12`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-rpi-porting-clock）。
- 本页唯一编号：R06-006-rpi-porting-clock-7232；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 11/13：GPIO17/GPIO27（本页 R06-006-rpi-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `vcgencmd measure_temp` | R06-006-rpi-porting-clock-S1-0820 |
| 快照 2（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `dtoverlay -l` | R06-006-rpi-porting-clock-S2-0750 |
| 快照 3（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-006-rpi-porting-clock-S3-6111 |
| 快照 4（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-006-rpi-porting-clock-S4-3156 |
| 快照 5（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpiodetect --version` | R06-006-rpi-porting-clock-S5-9974 |
| 快照 6（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiodetect` | R06-006-rpi-porting-clock-S6-4302 |
| 快照 7（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpuidle/（idle 状态） | clock_gettime(CLOCK_MONOTONIC, &ts) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpioinfo` | R06-006-rpi-porting-clock-S7-6890 |
| 快照 8（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/thermal/thermal_zone*/temp | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpioget -c gpiochip0 17` | R06-006-rpi-porting-clock-S8-4680 |
| 快照 9（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_settime() + epoll_wait() | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `pinctrl get 12` | R06-006-rpi-porting-clock-S9-4350 |
| 快照 10（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `raspi-gpio get 18` | R06-006-rpi-porting-clock-S10-1095 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=352MHz APB=35MHz TICK=521Hz PPM=-10 TRIM=0x34` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V571 |
| V2 | `SYSCLK=191MHz APB=73MHz TICK=770Hz PPM=-40 TRIM=0xAF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V624 |
| V3 | `SYSCLK=369MHz APB=52MHz TICK=660Hz PPM=16 TRIM=0x43` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V022 |
| V4 | `SYSCLK=318MHz APB=32MHz TICK=716Hz PPM=-38 TRIM=0x56` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V822 |
| V5 | `SYSCLK=208MHz APB=88MHz TICK=262Hz PPM=0 TRIM=0x60` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V460 |
| V6 | `SYSCLK=264MHz APB=84MHz TICK=760Hz PPM=14 TRIM=0x84` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V877 |
| V7 | `SYSCLK=210MHz APB=42MHz TICK=454Hz PPM=-29 TRIM=0x0B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V078 |
| V8 | `SYSCLK=408MHz APB=96MHz TICK=151Hz PPM=9 TRIM=0xCB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V959 |
| V9 | `SYSCLK=102MHz APB=63MHz TICK=149Hz PPM=0 TRIM=0x3F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V416 |
| V10 | `SYSCLK=299MHz APB=61MHz TICK=400Hz PPM=18 TRIM=0x5B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V348 |

## 来源与口径

- BeagleBone Black System Reference Manual
- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-006-rpi-porting-clock）：适用 Raspberry Pi 4B，主题「RTC/定时器漂移校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-rpi-porting-007.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-006.md)
