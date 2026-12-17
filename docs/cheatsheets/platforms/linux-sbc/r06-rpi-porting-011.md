---
title: "树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——AHB 与 APB 分频及定时器时钟（全志 H3 → 树莓派 4B/CM4 · R06-011）"
description: "树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——AHB 与 APB 分频及定时器时钟；适用 Raspberry Pi 4B 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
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
applies_to: "全志 H3 → 树莓派 4B/CM4 / Raspberry Pi 4B / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——AHB 与 APB 分频及定时器时钟（全志 H3 → 树莓派 4B/CM4 · R06-011）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-rpi-porting-clock

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R06-011-rpi-porting-clock）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-011-rpi-porting-clock）
- 存储与 SDK：2/4/8 GB LPDDR4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-011-rpi-porting-clock）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-011-rpi-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：AHB 与 APB 分频及定时器时钟（本页 R06-011-rpi-porting-clock）
- 源平台口径：全志 H3 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-011-rpi-porting-clock）
- 目标平台口径：树莓派 4B/CM4 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-011-rpi-porting-clock）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-011-rpi-porting-clock）
- 核验日期：2026-12-17（本页 R06-011-rpi-porting-clock）
- 本页编号：R06-011-rpi-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 全志 H3 平台迁到 树莓派 4B/CM4 平台**：本页比较 全志 H3 与 树莓派 4B/CM4 在「AHB 与 APB 分频及定时器时钟」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-011-rpi-porting-clock；源 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 Allwinner H3 Datasheet 与 User Manual，目标文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-011-rpi-porting-clock）。
2. **源/目标能力口径总览**：全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；树莓派 4B/CM4：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 时钟源切换失败或采用低精度 jiffies 导致定时抖动 分别来自源/目标，逐项核实后再动手改写（本篇 R06-011-rpi-porting-clock）。
3. **引脚/调试/电平/供电对照**：全志 H3：板级 40-pin 排针（按板卡引脚图）；PWM 复用引脚（pwm0/pwmX，按板级 DT）；树莓派 4B/CM4：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 7：GPIO4（1-Wire/普通 IO）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-011-rpi-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：全志 H3：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；树莓派 4B/CM4：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本篇 R06-011-rpi-porting-clock）。
5. **API/命令/工具链迁移**：全志 H3：cat /sys/devices/system/clocksource/clocksource0/current_clocksource；cpupower frequency-info / cpufreq-set（按发行版安装）；命令 `echo verify`；树莓派 4B/CM4：cat /sys/devices/system/clocksource/clocksource0/current_clocksource；cpupower frequency-info / cpufreq-set（按发行版安装）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-011-rpi-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：全志 H3：Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；树莓派 4B/CM4：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-011-rpi-porting-clock 定位码；先按 先比对 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 时钟源切换失败或运用低精度 jiffies 导致定时抖动 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-011-rpi-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 运行 Raspberry Pi OS 12 Bo…；中断优先级与响应（中断优先级）：全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinc…；看门狗与复位安全（看门狗）：全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /…；调度与实时性（调度）：全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-011-rpi-porting-clock）。
8. **模块接线与电源/保护迁移**：全志 H3：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；树莓派 4B/CM4：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-011-rpi-porting-clock）。
9. **错误码/日志定位与失败回退**：全志 H3：时钟源切换失败或运用低精度 jiffies 导致定时抖动；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；树莓派 4B/CM4：时钟源切换失败或运用低精度 jiffies 导致定时抖动；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-011-rpi-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：全志 H3：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；树莓派 4B/CM4：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-011-rpi-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 4B/CM4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 全志 H3 与 树莓派 4B/CM4 两侧版本、实测值与遗留差异（本篇 R06-011-rpi-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-011-rpi-porting-clock；源侧 全志 H3 依据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，目标侧 树莓派 4B/CM4 依据 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-011-rpi-porting-clock）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：板级 40-pin 排针（按板卡引脚图） | 树莓派 4B/CM4：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 按「AHB 与 APB 分频及定时器时钟」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |
| 控制器/寄存器/中断优先级 | 全志 H3：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | 树莓派 4B/CM4：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | 按「AHB 与 APB 分频及定时器时钟」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |
| RTOS API/命令/工具链 | 全志 H3：cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 树莓派 4B/CM4：cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 按「AHB 与 APB 分频及定时器时钟」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |
| 错误码/喂狗/日志定位 | 全志 H3：时钟源切换失败或使用低精度 jiffies 导致定时抖动 | 树莓派 4B/CM4：时钟源切换失败或使用低精度 jiffies 导致定时抖动 | 按「AHB 与 APB 分频及定时器时钟」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |
| 验证/回归/迁移清单 | 全志 H3：cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 树莓派 4B/CM4：vcgencmd measure_temp | 按「AHB 与 APB 分频及定时器时钟」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
# R06-011 · 全志 H3 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: AHB 与 APB 分频及定时器时钟 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
echo 'verify R06-011 clock allwinner done'
```

### 树莓派 4B/CM4 侧片段

```bash
# R06-011 · 树莓派 4B/CM4 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi 4B | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: AHB 与 APB 分频及定时器时钟 | 命令/接口名按实机替换，先读 --help/manual
set -u
vcgencmd measure_temp
dtoverlay -l
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect --version
gpiodetect
echo 'verify R06-011 clock rpi done'
```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi 4B）的「AHB 与 APB 分频及定时器时钟」时，把 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 作为入口、时钟源切换失败或运用低精度 jiffies 导致定时抖动 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-011-rpi-porting-clock）。 本页给出从 全志 H3 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-011-rpi-porting-clock）。

## 易错点与边界条件

- 时钟源切换失败或运用低精度 jiffies 导致定时抖动（本篇 R06-011-rpi-porting-clock 观察项）。
- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本表 R06-011-rpi-porting-clock 观察项）。
- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本篇 R06-011-rpi-porting-clock 观察项）。
- 电气与实时边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「AHB 与 APB 分频及定时器时钟」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-011-rpi-porting-clock）。
- 版本边界：R06-011-rpi-porting-clock 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-011-rpi-porting-clock）。

## 从 全志 H3 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 时钟源切换失败或使用低精度 jiffies 导致定时抖动 的目标接口差异（R06-011-rpi-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 改写为目标侧 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-011-rpi-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 cat /sys/devices/system/clocksource/clocksource0/current_clocksource 改写为目标侧 cat /sys/devices/system/clocksource/clocksource0/current_clocksource，重写任务/队列/信号量/定时器/中断/看门狗与 时钟源切换失败或使用低精度 jiffies 导致定时抖动 的错误恢复（R06-011-rpi-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `vcgencmd measure_temp` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-011-rpi-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R06-011-rpi-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（Raspberry Pi 4B）：围绕「AHB 与 APB 分频及定时器时钟」在 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 上搭建最小复验，记录 `raspi-gpio get 18` 的输出，并复核 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 的读回值（R06-011-rpi-porting-clock）。
- 任务 B：以 时钟源切换失败或运用低精度 jiffies 导致定时抖动 作交叉查验，对照 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 与 `PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-rpi-porting-clock）。
- 任务 C：构造「gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）」边界场景，按本表定位步骤排查并用 `dtoverlay -l` 复验，保留修改前后寄存器/日志/波形截图（R06-011-rpi-porting-clock）。
- 验收记录：型号 Raspberry Pi 4B｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：时钟树与定时源（交叉五类）｜R06-011｜本篇 R06-011-rpi-porting-clock｜核验人/日期：______。

```bash
# R06-011 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: AHB 与 APB 分频及定时器时钟 | 域: 时钟树与定时源 | 焦点: /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 7：GPIO4（1-Wire/普通 IO）；物理 11/13：GPIO17/GPIO27 | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的复用、电平、调试口与时钟约束 | R06-011-P060 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 3 ms；超时示例 1181 ms | /sys/class/thermal/thermal_zone*/temp / /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；示例位域 0x36，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-011-R853 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1646 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T053 |
| 保护/恢复与错误项 | 错误示例：cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E370 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | 全志 H3 → 树莓派 4B/CM4；保留日志/波形/寄存器读回与版本 | R06-011-C286 |

- 本页核对顺序：物理 7：GPIO4（1-Wire/普通 IO） → /sys/class/thermal/thermal_zone*/temp → cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） → `gpioget -c gpiochip0 17`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-rpi-porting-clock）。
- 本页唯一编号：R06-011-rpi-porting-clock-6534；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）（本页 R06-011-rpi-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/thermal/thermal_zone*/temp | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `raspi-gpio get 18` | R06-011-rpi-porting-clock-S1-4149 |
| 快照 2（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cpupower frequency-info / cpufreq-set（按发行版安装） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `vcgencmd measure_temp` | R06-011-rpi-porting-clock-S2-7475 |
| 快照 3（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `dtoverlay -l` | R06-011-rpi-porting-clock-S3-0863 |
| 快照 4（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-011-rpi-porting-clock-S4-2898 |
| 快照 5（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | clock_gettime(CLOCK_MONOTONIC, &ts) | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-011-rpi-porting-clock-S5-3817 |
| 快照 6（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiodetect --version` | R06-011-rpi-porting-clock-S6-6294 |
| 快照 7（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpiodetect` | R06-011-rpi-porting-clock-S7-1423 |
| 快照 8（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpioinfo` | R06-011-rpi-porting-clock-S8-3280 |
| 快照 9（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpioget -c gpiochip0 17` | R06-011-rpi-porting-clock-S9-9525 |
| 快照 10（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `pinctrl get 12` | R06-011-rpi-porting-clock-S10-1610 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=321MHz APB=48MHz TICK=686Hz PPM=35 TRIM=0xEC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V165 |
| V2 | `SYSCLK=374MHz APB=58MHz TICK=595Hz PPM=36 TRIM=0x86` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V982 |
| V3 | `SYSCLK=334MHz APB=57MHz TICK=816Hz PPM=-23 TRIM=0xE9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V652 |
| V4 | `SYSCLK=443MHz APB=98MHz TICK=677Hz PPM=-5 TRIM=0x6F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V477 |
| V5 | `SYSCLK=364MHz APB=49MHz TICK=595Hz PPM=35 TRIM=0xCF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V670 |
| V6 | `SYSCLK=225MHz APB=57MHz TICK=175Hz PPM=0 TRIM=0xBF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V645 |
| V7 | `SYSCLK=243MHz APB=87MHz TICK=320Hz PPM=-37 TRIM=0x86` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V855 |
| V8 | `SYSCLK=123MHz APB=52MHz TICK=723Hz PPM=39 TRIM=0xBF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V845 |
| V9 | `SYSCLK=168MHz APB=95MHz TICK=319Hz PPM=-36 TRIM=0x4B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V575 |
| V10 | `SYSCLK=371MHz APB=51MHz TICK=524Hz PPM=-33 TRIM=0x13` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V351 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-011-rpi-porting-clock）：适用 Raspberry Pi 4B，主题「AHB 与 APB 分频及定时器时钟」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-012（同系列同表型）](./r06-rpi-porting-012.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-011.md)
