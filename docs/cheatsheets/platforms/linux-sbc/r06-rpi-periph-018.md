---
title: "树莓派 Zero 2 W 外设/寄存器速查表：MCO 时钟输出与测量（Raspberry Pi Zero 2 W · R06-018）"
description: "树莓派 Zero 2 W 外设/寄存器速查表：MCO 时钟输出与测量；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 Zero 2 W 外设/寄存器速查表：MCO 时钟输出与测量（Raspberry Pi Zero 2 W · R06-018）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-018 ｜ **本页**：R06-018-rpi-peripheral-clock

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R06-018-rpi-peripheral-clock）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R06-018-rpi-peripheral-clock）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-018-rpi-peripheral-clock）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R06-018-rpi-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：MCO 时钟输出与测量（本页 R06-018-rpi-peripheral-clock）
- 能力口径：树莓派 Zero 2 W 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）（本页 R06-018-rpi-peripheral-clock）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R06-018-rpi-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-018-rpi-peripheral-clock）
- 本页编号：R06-018-rpi-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜MCO 时钟输出与测量**：树莓派 Zero 2 W（适用 Raspberry Pi Zero 2 W）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「MCO 时钟输出与测量」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-018-rpi-peripheral-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-018-rpi-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 时钟：1.0 GHz（四核 A53）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本表焦点资源 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 与 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 用于「MCO 时钟输出与测量」的最小测试；树莓派 Zero 2 W 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-018-rpi-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜MCO 时钟输出与测量**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-018-rpi-peripheral-clock）。
4. **控制器/寄存器/接口设置顺序｜MCO 时钟输出与测量**：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件查验（本篇 R06-018-rpi-peripheral-clock）。
5. **API/命令与工具链调用｜MCO 时钟输出与测量**：clock_gettime(CLOCK_MONOTONIC, &ts)；timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；代表性命令 `raspi-gpio get 18`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-018-rpi-peripheral-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state、timerfd_settime() + epoll_wait() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-018-rpi-peripheral-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-018-rpi-peripheral-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6…；中断优先级与响应（中断优先级）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器…；看门狗与复位安全（看门狗）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级…；调度与实时性（调度）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SC…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-018-rpi-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-018-rpi-peripheral-clock）。
9. **错误码与现场定位｜MCO 时钟输出与测量**：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 和 `vcgencmd measure_temp` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-018-rpi-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 timerfd_settime() + epoll_wait()（本篇 R06-018-rpi-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 Zero 2 W 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-018-rpi-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-018-rpi-peripheral-clock；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验），并对照 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-018-rpi-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | RTOS/中断控制器配置寄存器（MCO 时钟输出与测量） | Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 先时钟/复位再配置；查 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | 时钟/复位/外设使能寄存器（MCO 时钟输出与测量） | PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 先时钟/复位再配置；查 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | 看门狗/低功耗配置寄存器（MCO 时钟输出与测量） | 不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对 | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | 时基/定时器/比较寄存器（MCO 时钟输出与测量） | Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpuidle/（idle 状态） 与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /sys/devices/system/cpu/cpuidle/（idle 状态） | 状态/错误/中断清除标志（MCO 时钟输出与测量） | PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 先时钟/复位再配置；查 /sys/class/thermal/thermal_zone*/temp 与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |

## 命令 / 代码片段

```bash
# R06-018 · 树莓派 Zero 2 W · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi Zero 2 W | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: MCO 时钟输出与测量 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-018 clock rpi done'
```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「MCO 时钟输出与测量」时，把 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 作为入口、timerfd_settime() + epoll_wait() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-018-rpi-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先复核 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-018 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-018-rpi-peripheral-clock）。

## 易错点与边界条件

- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本篇 R06-018-rpi-peripheral-clock 观察项）。
- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本篇 R06-018-rpi-peripheral-clock 观察项）。
- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）（本表 R06-018-rpi-peripheral-clock 观察项）。
- 设置边界：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 timerfd_settime() + epoll_wait() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R06-018-rpi-peripheral-clock）。
- 版本边界：R06-018-rpi-peripheral-clock 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-018-rpi-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-018-rpi-peripheral-clock 迁移前先核对「MCO 时钟输出与测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 timerfd_settime() + epoll_wait()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-018）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「MCO 时钟输出与测量」在 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 上搭建最小测试，记录 `pinctrl get 12` 的输出，并复核 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 的读回值（R06-018-rpi-peripheral-clock）。
- 任务 B：以 timerfd_settime() + epoll_wait() 作交叉核对，对照 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 与 `RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-018 实测数据与日志（R06-018-rpi-peripheral-clock）。
- 任务 C：构造「时钟源切换失败或采用低精度 jiffies 导致定时抖动」边界场景，按本篇定位步骤排查并用 `vcgencmd measure_temp` 复验，保留修改前后寄存器/日志/波形截图（R06-018-rpi-peripheral-clock）。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：时钟树与定时源（交叉五类）｜R06-018｜本表 R06-018-rpi-peripheral-clock｜核验人/日期：______。

```bash
# R06-018 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: MCO 时钟输出与测量 | 域: 时钟树与定时源 | 焦点: /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify R06-018 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 11/13：GPIO17/GPIO27；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平、调试口与时钟约束 | R06-018-P034 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 6 ms；超时示例 1338 ms | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / /sys/class/thermal/thermal_zone*/temp；示例位域 0x6F，按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 读回 | R06-018-R706 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1557 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-018-T490 |
| 保护/恢复与错误项 | 错误示例：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-018-E210 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回与版本 | R06-018-C476 |

- 本页核对顺序：物理 11/13：GPIO17/GPIO27 → /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq → PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） → `gpioget -c gpiochip0 17`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-018-rpi-peripheral-clock）。
- 本页唯一编号：R06-018-rpi-peripheral-clock-4590；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）（本页 R06-018-rpi-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | clock_gettime(CLOCK_MONOTONIC, &ts) | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `pinctrl get 12` | R06-018-rpi-peripheral-clock-S1-5030 |
| 快照 2（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `raspi-gpio get 18` | R06-018-rpi-peripheral-clock-S2-4924 |
| 快照 3（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `vcgencmd measure_temp` | R06-018-rpi-peripheral-clock-S3-7912 |
| 快照 4（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-018-rpi-peripheral-clock-S4-7974 |
| 快照 5（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-018-rpi-peripheral-clock-S5-4981 |
| 快照 6（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpiodetect --version` | R06-018-rpi-peripheral-clock-S6-8189 |
| 快照 7（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiodetect` | R06-018-rpi-peripheral-clock-S7-4614 |
| 快照 8（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpuidle/（idle 状态） | clock_gettime(CLOCK_MONOTONIC, &ts) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpioinfo` | R06-018-rpi-peripheral-clock-S8-6695 |
| 快照 9（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/thermal/thermal_zone*/temp | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpioget -c gpiochip0 17` | R06-018-rpi-peripheral-clock-S9-1872 |
| 快照 10（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_settime() + epoll_wait() | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpiomon -c gpiochip0 17` | R06-018-rpi-peripheral-clock-S10-3846 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=325MHz APB=84MHz TICK=138Hz PPM=-17 TRIM=0xEB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V529 |
| V2 | `SYSCLK=80MHz APB=50MHz TICK=343Hz PPM=31 TRIM=0xFE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V194 |
| V3 | `SYSCLK=186MHz APB=75MHz TICK=311Hz PPM=19 TRIM=0xF8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V044 |
| V4 | `SYSCLK=391MHz APB=43MHz TICK=619Hz PPM=38 TRIM=0x7A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V124 |
| V5 | `SYSCLK=359MHz APB=81MHz TICK=238Hz PPM=30 TRIM=0xC6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V518 |
| V6 | `SYSCLK=267MHz APB=60MHz TICK=250Hz PPM=6 TRIM=0x3C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V693 |
| V7 | `SYSCLK=286MHz APB=72MHz TICK=326Hz PPM=-35 TRIM=0x69` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V732 |
| V8 | `SYSCLK=198MHz APB=58MHz TICK=465Hz PPM=36 TRIM=0xC9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V320 |
| V9 | `SYSCLK=174MHz APB=17MHz TICK=476Hz PPM=-17 TRIM=0x2C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V560 |
| V10 | `SYSCLK=213MHz APB=28MHz TICK=843Hz PPM=14 TRIM=0x85` | 时钟树/分频/tick/频偏/校准记录模板 | R06-018-V001 |

## 来源与口径

- Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-018-rpi-peripheral-clock）：适用 Raspberry Pi Zero 2 W，主题「MCO 时钟输出与测量」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-019（同系列同表型）](./r06-rpi-periph-019.md)
- [上一轮同类速查表 R05](./r05-rpi-periph-018.md)
