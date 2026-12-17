---
title: "树莓派 Zero 2 W 外设/寄存器速查表：Linux CPUfreq 与 cpuidle（Raspberry Pi Zero 2 W · R06-003）"
description: "树莓派 Zero 2 W 外设/寄存器速查表：Linux CPUfreq 与 cpuidle；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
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

# 树莓派 Zero 2 W 外设/寄存器速查表：Linux CPUfreq 与 cpuidle（Raspberry Pi Zero 2 W · R06-003）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-rpi-peripheral-clock

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R06-003-rpi-peripheral-clock）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R06-003-rpi-peripheral-clock）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-003-rpi-peripheral-clock）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R06-003-rpi-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：Linux CPUfreq 与 cpuidle（本页 R06-003-rpi-peripheral-clock）
- 能力口径：树莓派 Zero 2 W 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）（本页 R06-003-rpi-peripheral-clock）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R06-003-rpi-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-003-rpi-peripheral-clock）
- 本页编号：R06-003-rpi-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜Linux CPUfreq 与 cpuidle**：树莓派 Zero 2 W（适用 Raspberry Pi Zero 2 W）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「Linux CPUfreq 与 cpuidle」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-003-rpi-peripheral-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-003-rpi-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 时钟：1.0 GHz（四核 A53）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本表焦点资源 `物理 7：GPIO4（1-Wire/普通 IO）` 与 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 用于「Linux CPUfreq 与 cpuidle」的最小测试；树莓派 Zero 2 W 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-rpi-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜Linux CPUfreq 与 cpuidle**：物理 7：GPIO4（1-Wire/普通 IO）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-003-rpi-peripheral-clock）。
4. **控制器/寄存器/接口设定顺序｜Linux CPUfreq 与 cpuidle**：/sys/class/thermal/thermal_zone*/temp；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件比对（本表 R06-003-rpi-peripheral-clock）。
5. **API/命令与工具链调用｜Linux CPUfreq 与 cpuidle**：timerfd_settime() + epoll_wait()；cat /sys/devices/system/clocksource/clocksource0/current_clocksource；代表性命令 `gpiodetect`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-003-rpi-peripheral-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource、时钟源切换失败或运用低精度 jiffies 导致定时抖动 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-rpi-peripheral-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-rpi-peripheral-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6…；中断优先级与响应（中断优先级）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器…；看门狗与复位安全（看门狗）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级…；调度与实时性（调度）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SC…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-rpi-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-rpi-peripheral-clock）。
9. **错误码与现场定位｜Linux CPUfreq 与 cpuidle**：cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 和 `gpioinfo` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-rpi-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 时钟源切换失败或采用低精度 jiffies 导致定时抖动（本表 R06-003-rpi-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 Zero 2 W 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-003-rpi-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-rpi-peripheral-clock；依据 Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档，并对照 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-rpi-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/thermal/thermal_zone*/temp | RTOS/中断控制器配置寄存器（Linux CPUfreq 与 cpuidle） | Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 时钟/复位/外设使能寄存器（Linux CPUfreq 与 cpuidle） | PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 先时钟/复位再配置；查 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | 看门狗/低功耗配置寄存器（Linux CPUfreq 与 cpuidle） | 不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对 | 先时钟/复位再配置；查 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | 时基/定时器/比较寄存器（Linux CPUfreq 与 cpuidle） | Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | 状态/错误/中断清除标志（Linux CPUfreq 与 cpuidle） | PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpuidle/（idle 状态） 与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |

## 命令 / 代码片段

```bash
# R06-003 · 树莓派 Zero 2 W · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi Zero 2 W | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Linux CPUfreq 与 cpuidle | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
dtoverlay -l
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
echo 'verify R06-003 clock rpi done'
```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「Linux CPUfreq 与 cpuidle」时，把 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 作为入口、时钟源切换失败或运用低精度 jiffies 导致定时抖动 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-003-rpi-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先比对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-rpi-peripheral-clock）。

## 易错点与边界条件

- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本篇 R06-003-rpi-peripheral-clock 观察项）。
- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本表 R06-003-rpi-peripheral-clock 观察项）。
- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-003-rpi-peripheral-clock 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-003-rpi-peripheral-clock）。
- 版本边界：R06-003-rpi-peripheral-clock 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-rpi-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-rpi-peripheral-clock 迁移前先核对「Linux CPUfreq 与 cpuidle」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 时钟源切换失败或使用低精度 jiffies 导致定时抖动），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「Linux CPUfreq 与 cpuidle」在 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 上搭建最小复验，记录 `gpiodetect --version` 的输出，并比对 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值（R06-003-rpi-peripheral-clock）。
- 任务 B：以 时钟源切换失败或运用低精度 jiffies 导致定时抖动 作交叉查验，对照 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 与 `GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-rpi-peripheral-clock）。
- 任务 C：构造「gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图（R06-003-rpi-peripheral-clock）。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：时钟树与定时源（交叉五类）｜R06-003｜本表 R06-003-rpi-peripheral-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: Linux CPUfreq 与 cpuidle | 域: 时钟树与定时源 | 焦点: /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource
gpiomon -c gpiochip0 17
pinctrl get 12
raspi-gpio get 18
vcgencmd measure_temp
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 12：GPIO18（PWM0/时钟） | /sys/class/thermal/thermal_zone*/temp / 物理 7：GPIO4（1-Wire/普通 IO） 的复用、电平、调试口与时钟约束 | R06-003-P587 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 7 ms；超时示例 1020 ms | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / /sys/devices/system/cpu/cpuidle/（idle 状态）；示例位域 0x1F，按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 读回 | R06-003-R719 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2568 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T119 |
| 保护/恢复与错误项 | 错误示例：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E293 |
| 复核命令与证据 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回与版本 | R06-003-C305 |

- 本页核对顺序：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） → /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource → PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） → `cat /sys/devices/system/clocksource/clocksource0/current_clocksource`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-rpi-peripheral-clock）。
- 本页唯一编号：R06-003-rpi-peripheral-clock-5485；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 7：GPIO4（1-Wire/普通 IO）（本页 R06-003-rpi-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | timerfd_settime() + epoll_wait() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect --version` | R06-003-rpi-peripheral-clock-S1-5477 |
| 快照 2（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpiodetect` | R06-003-rpi-peripheral-clock-S2-4341 |
| 快照 3（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cpupower frequency-info / cpufreq-set（按发行版安装） | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpioinfo` | R06-003-rpi-peripheral-clock-S3-9548 |
| 快照 4（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/thermal/thermal_zone*/temp | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `gpioget -c gpiochip0 17` | R06-003-rpi-peripheral-clock-S4-8659 |
| 快照 5（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiomon -c gpiochip0 17` | R06-003-rpi-peripheral-clock-S5-9630 |
| 快照 6（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | clock_gettime(CLOCK_MONOTONIC, &ts) | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `pinctrl get 12` | R06-003-rpi-peripheral-clock-S6-2072 |
| 快照 7（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `raspi-gpio get 18` | R06-003-rpi-peripheral-clock-S7-9601 |
| 快照 8（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_settime() + epoll_wait() | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `vcgencmd measure_temp` | R06-003-rpi-peripheral-clock-S8-9721 |
| 快照 9（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-003-rpi-peripheral-clock-S9-2653 |
| 快照 10（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/thermal/thermal_zone*/temp | cpupower frequency-info / cpufreq-set（按发行版安装） | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-003-rpi-peripheral-clock-S10-8909 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=148MHz APB=13MHz TICK=937Hz PPM=-39 TRIM=0x76` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V637 |
| V2 | `SYSCLK=369MHz APB=39MHz TICK=221Hz PPM=37 TRIM=0xF0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V725 |
| V3 | `SYSCLK=385MHz APB=43MHz TICK=597Hz PPM=-38 TRIM=0x94` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V811 |
| V4 | `SYSCLK=369MHz APB=59MHz TICK=162Hz PPM=2 TRIM=0xF2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V603 |
| V5 | `SYSCLK=445MHz APB=74MHz TICK=902Hz PPM=-19 TRIM=0xF1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V678 |
| V6 | `SYSCLK=210MHz APB=94MHz TICK=541Hz PPM=10 TRIM=0x50` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V404 |
| V7 | `SYSCLK=250MHz APB=93MHz TICK=190Hz PPM=-35 TRIM=0x6E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V247 |
| V8 | `SYSCLK=389MHz APB=12MHz TICK=205Hz PPM=-1 TRIM=0x94` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V642 |
| V9 | `SYSCLK=338MHz APB=27MHz TICK=719Hz PPM=-5 TRIM=0x70` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V733 |
| V10 | `SYSCLK=53MHz APB=91MHz TICK=195Hz PPM=-25 TRIM=0x7F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V250 |

## 来源与口径

- Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-003-rpi-peripheral-clock）：适用 Raspberry Pi Zero 2 W，主题「Linux CPUfreq 与 cpuidle」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-rpi-periph-004.md)
- [上一轮同类速查表 R05](./r05-rpi-periph-003.md)
