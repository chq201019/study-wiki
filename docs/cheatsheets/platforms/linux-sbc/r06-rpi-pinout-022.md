---
title: "树莓派 4B/CM4 引脚映射速查表：多核 DVFS 与时钟域（Raspberry Pi 4B · R06-022）"
description: "树莓派 4B/CM4 引脚映射速查表：多核 DVFS 与时钟域；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 4B/CM4 引脚映射速查表：多核 DVFS 与时钟域（Raspberry Pi 4B · R06-022）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-022 ｜ **本页**：R06-022-rpi-pinout-clock

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R06-022-rpi-pinout-clock）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-022-rpi-pinout-clock）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-022-rpi-pinout-clock）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-022-rpi-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：多核 DVFS 与时钟域（本页 R06-022-rpi-pinout-clock）
- 能力口径：树莓派 4B/CM4 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-022-rpi-pinout-clock）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R06-022-rpi-pinout-clock）
- 核验日期：2026-12-17（本页 R06-022-rpi-pinout-clock）
- 本页编号：R06-022-rpi-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜多核 DVFS 与时钟域**：树莓派 4B/CM4（适用 Raspberry Pi 4B）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「多核 DVFS 与时钟域」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-022-rpi-pinout-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-022-rpi-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 时钟：1.5 GHz（四核 A72）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本篇焦点资源 `物理 11/13：GPIO17/GPIO27` 与 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 用于「多核 DVFS 与时钟域」的最小复验；树莓派 4B/CM4 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-022-rpi-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜多核 DVFS 与时钟域**：物理 11/13：GPIO17/GPIO27；物理 12：GPIO18（PWM0/时钟）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-022-rpi-pinout-clock）。
4. **控制器/寄存器/接口设定顺序｜多核 DVFS 与时钟域**：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；/sys/devices/system/cpu/cpuidle/（idle 状态）；/sys/class/thermal/thermal_zone*/temp；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件复核（本表 R06-022-rpi-pinout-clock）。
5. **API/命令与工具链调用｜多核 DVFS 与时钟域**：timerfd_settime() + epoll_wait()；cat /sys/devices/system/clocksource/clocksource0/current_clocksource；代表性命令 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-022-rpi-pinout-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource、rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-022-rpi-pinout-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-022-rpi-pinout-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.…；中断优先级与响应（中断优先级）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC，用户态用 li…；看门狗与复位安全（看门狗）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt …；调度与实时性（调度）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-022-rpi-pinout-clock）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-022-rpi-pinout-clock）。
9. **错误码与现场定位｜多核 DVFS 与时钟域**：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/thermal/thermal_zone*/temp` 和 `gpiodetect --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-022-rpi-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）（本表 R06-022-rpi-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 4B/CM4 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-022-rpi-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-022-rpi-pinout-clock；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验） 与 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt），并对照 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-022-rpi-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（多核 DVFS 与时钟域） | 物理 11/13：GPIO17/GPIO27 | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） |
| 中断/GPIO 输入引脚（多核 DVFS 与时钟域） | 物理 12：GPIO18（PWM0/时钟） | 边沿触发、上下拉、去抖与中断向量/优先级；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；查 /sys/devices/system/cpu/cpuidle/（idle 状态） / RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） |
| 时钟/晶振/定时引脚（多核 DVFS 与时钟域） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；查 /sys/class/thermal/thermal_zone*/temp / gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） |
| 供电/去耦/电平引脚（多核 DVFS 与时钟域） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） |
| 测量/心跳/逻辑分析仪测试点（多核 DVFS 与时钟域） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | GPIO 翻转标记任务/中断时序，探头最短接地；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；查 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 |

## 命令 / 代码片段

```bash
# R06-022 · 树莓派 4B/CM4 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi 4B | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 多核 DVFS 与时钟域 | 命令/接口名按实机替换，先读 --help/manual
set -u
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
dtoverlay -l
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
echo 'verify R06-022 clock rpi done'
```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi 4B）的「多核 DVFS 与时钟域」前，先读清 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-022-rpi-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-022 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-022-rpi-pinout-clock）。

## 易错点与边界条件

- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本篇 R06-022-rpi-pinout-clock 观察项）。
- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）（本表 R06-022-rpi-pinout-clock 观察项）。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本篇 R06-022-rpi-pinout-clock 观察项）。
- 复现边界：R06-022 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-022-rpi-pinout-clock）。
- 版本边界：R06-022-rpi-pinout-clock 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-022-rpi-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-022-rpi-pinout-clock 迁移前先核对「多核 DVFS 与时钟域」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-022）

- 任务 A（Raspberry Pi 4B）：围绕「多核 DVFS 与时钟域」在 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 上搭建最小测试，记录 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 的输出，并比对 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 的读回值（R06-022-rpi-pinout-clock）。
- 任务 B：以 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） 作交叉查验，对照 `/sys/class/thermal/thermal_zone*/temp` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-022 实测数据与日志（R06-022-rpi-pinout-clock）。
- 任务 C：构造「cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图（R06-022-rpi-pinout-clock）。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：时钟树与定时源（交叉五类）｜R06-022｜本篇 R06-022-rpi-pinout-clock｜核验人/日期：______。

```bash
# R06-022 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 多核 DVFS 与时钟域 | 域: 时钟树与定时源 | 焦点: /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource
gpioinfo
gpioget -c gpiochip0 17
pinctrl get 12
raspi-gpio get 18
echo 'verify R06-022 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 12：GPIO18（PWM0/时钟）；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / 物理 11/13：GPIO17/GPIO27 的复用、电平、调试口与时钟约束 | R06-022-P098 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 2 ms；超时示例 652 ms | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；示例位域 0x2D，按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 读回 | R06-022-R947 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 431 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-022-T263 |
| 保护/恢复与错误项 | 错误示例：RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-022-E483 |
| 复核命令与证据 | `vcgencmd measure_temp` | Raspberry Pi 4B；保留日志/波形/寄存器读回与版本 | R06-022-C881 |

- 本页核对顺序：物理 12：GPIO18（PWM0/时钟） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） → `vcgencmd measure_temp`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-022-rpi-pinout-clock）。
- 本页唯一编号：R06-022-rpi-pinout-clock-3299；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 11/13：GPIO17/GPIO27（本页 R06-022-rpi-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_settime() + epoll_wait() | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-022-rpi-pinout-clock-S1-7012 |
| 快照 2（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-022-rpi-pinout-clock-S2-6665 |
| 快照 3（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiodetect --version` | R06-022-rpi-pinout-clock-S3-9597 |
| 快照 4（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpiodetect` | R06-022-rpi-pinout-clock-S4-4250 |
| 快照 5（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/cpu/cpuidle/（idle 状态） | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpioinfo` | R06-022-rpi-pinout-clock-S5-1809 |
| 快照 6（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/thermal/thermal_zone*/temp | clock_gettime(CLOCK_MONOTONIC, &ts) | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpioget -c gpiochip0 17` | R06-022-rpi-pinout-clock-S6-2046 |
| 快照 7（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `pinctrl get 12` | R06-022-rpi-pinout-clock-S7-7552 |
| 快照 8（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_settime() + epoll_wait() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `raspi-gpio get 18` | R06-022-rpi-pinout-clock-S8-2169 |
| 快照 9（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `vcgencmd measure_temp` | R06-022-rpi-pinout-clock-S9-6975 |
| 快照 10（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cpupower frequency-info / cpufreq-set（按发行版安装） | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `dtoverlay -l` | R06-022-rpi-pinout-clock-S10-3523 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=246MHz APB=94MHz TICK=145Hz PPM=-4 TRIM=0x27` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V951 |
| V2 | `SYSCLK=300MHz APB=57MHz TICK=456Hz PPM=36 TRIM=0x33` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V248 |
| V3 | `SYSCLK=193MHz APB=98MHz TICK=716Hz PPM=17 TRIM=0xEA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V735 |
| V4 | `SYSCLK=404MHz APB=88MHz TICK=997Hz PPM=-19 TRIM=0xFA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V102 |
| V5 | `SYSCLK=364MHz APB=99MHz TICK=321Hz PPM=-5 TRIM=0xE4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V339 |
| V6 | `SYSCLK=345MHz APB=53MHz TICK=595Hz PPM=12 TRIM=0x06` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V886 |
| V7 | `SYSCLK=69MHz APB=57MHz TICK=852Hz PPM=8 TRIM=0xEF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V721 |
| V8 | `SYSCLK=243MHz APB=44MHz TICK=128Hz PPM=7 TRIM=0x4E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V453 |
| V9 | `SYSCLK=100MHz APB=40MHz TICK=187Hz PPM=-27 TRIM=0x68` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V195 |
| V10 | `SYSCLK=176MHz APB=99MHz TICK=753Hz PPM=-17 TRIM=0xC8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-022-V688 |

## 来源与口径

- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-022-rpi-pinout-clock）：适用 Raspberry Pi 4B，主题「多核 DVFS 与时钟域」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-023（同系列同表型）](./r06-rpi-pinout-023.md)
- [上一轮同类速查表 R05](./r05-rpi-pinout-022.md)
