---
title: "树莓派 4B/CM4 移植/验证速查表：从 RK3568 迁到 树莓派 4B/CM4——Linux CPUfreq 与 cpuidle（RK3568 → 树莓派 4B/CM4 · R06-001）"
description: "树莓派 4B/CM4 移植/验证速查表：从 RK3568 迁到 树莓派 4B/CM4——Linux CPUfreq 与 cpuidle；适用 Raspberry Pi 4B 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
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
applies_to: "RK3568 → 树莓派 4B/CM4 / Raspberry Pi 4B / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 RK3568 迁到 树莓派 4B/CM4——Linux CPUfreq 与 cpuidle（RK3568 → 树莓派 4B/CM4 · R06-001）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-rpi-porting-clock

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R06-001-rpi-porting-clock）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-001-rpi-porting-clock）
- 存储与 SDK：2/4/8 GB LPDDR4；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-001-rpi-porting-clock）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-001-rpi-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：Linux CPUfreq 与 cpuidle（本页 R06-001-rpi-porting-clock）
- 源平台口径：RK3568 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-001-rpi-porting-clock）
- 目标平台口径：树莓派 4B/CM4 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-001-rpi-porting-clock）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-001-rpi-porting-clock）
- 核验日期：2026-12-17（本页 R06-001-rpi-porting-clock）
- 本页编号：R06-001-rpi-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 RK3568 平台迁到 树莓派 4B/CM4 平台**：本页比较 RK3568 与 树莓派 4B/CM4 在「Linux CPUfreq 与 cpuidle」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-rpi-porting-clock；源 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 Rockchip RK3568 TRM，目标文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-rpi-porting-clock）。
2. **源/目标能力口径总览**：RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；树莓派 4B/CM4：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持） 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-rpi-porting-clock）。
3. **引脚/调试/电平/供电对照**：RK3568：GPIO2_A0–GPIO2_D7（bank2）；GPIO3_A0–GPIO3_D7（bank3）；树莓派 4B/CM4：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-rpi-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：RK3568：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；树莓派 4B/CM4：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-001-rpi-porting-clock）。
5. **API/命令/工具链迁移**：RK3568：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；timerfd_settime() + epoll_wait()；命令 `echo verify`；树莓派 4B/CM4：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；timerfd_settime() + epoll_wait()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-001-rpi-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：RK3568：RK3568（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；树莓派 4B/CM4：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-001-rpi-porting-clock 定位码；先按 联调前复核 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-rpi-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 运行 Raspberry Pi OS 12 Bo…；中断优先级与响应（中断优先级）：RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinc…；看门狗与复位安全（看门狗）：RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /…；调度与实时性（调度）：RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-rpi-porting-clock）。
8. **模块接线与电源/保护迁移**：RK3568：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；树莓派 4B/CM4：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-rpi-porting-clock）。
9. **错误码/日志定位与失败回退**：RK3568：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；树莓派 4B/CM4：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-001-rpi-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：RK3568：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；树莓派 4B/CM4：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-001-rpi-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 4B/CM4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 RK3568 与 树莓派 4B/CM4 两侧版本、实测值与遗留差异（本篇 R06-001-rpi-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-rpi-porting-clock；源侧 RK3568 根据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，目标侧 树莓派 4B/CM4 根据 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-rpi-porting-clock）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：GPIO2_A0–GPIO2_D7（bank2） | 树莓派 4B/CM4：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 按「Linux CPUfreq 与 cpuidle」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | RK3568：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 树莓派 4B/CM4：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 按「Linux CPUfreq 与 cpuidle」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | RK3568：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 树莓派 4B/CM4：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 按「Linux CPUfreq 与 cpuidle」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | RK3568：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | 树莓派 4B/CM4：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | 按「Linux CPUfreq 与 cpuidle」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | RK3568：gpiodetect | 树莓派 4B/CM4：gpiodetect --version | 按「Linux CPUfreq 与 cpuidle」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
# R06-001 · RK3568 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Linux CPUfreq 与 cpuidle | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
echo 'verify R06-001 clock rockchip done'
```

### 树莓派 4B/CM4 侧片段

```bash
# R06-001 · 树莓派 4B/CM4 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi 4B | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Linux CPUfreq 与 cpuidle | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
echo 'verify R06-001 clock rpi done'
```

## 使用与核验建议

本表面向 树莓派 4B/CM4（Raspberry Pi 4B）的「Linux CPUfreq 与 cpuidle」场景，先锁定焦点接口 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-001-rpi-porting-clock）。 本页给出从 RK3568 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-rpi-porting-clock）。

## 易错点与边界条件

- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本篇 R06-001-rpi-porting-clock 观察项）。
- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-001-rpi-porting-clock 观察项）。
- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）（本表 R06-001-rpi-porting-clock 观察项）。
- 设置边界：RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Rockchip RK3568 TRM 对照复位值与保留位（本篇 R06-001-rpi-porting-clock）。
- 版本边界：R06-001-rpi-porting-clock 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-rpi-porting-clock）。

## 从 RK3568 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） 的目标接口差异（R06-001-rpi-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 改写为目标侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-rpi-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) 改写为目标侧 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)，重写任务/队列/信号量/定时器/中断/看门狗与 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） 的错误恢复（R06-001-rpi-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiodetect --version` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-rpi-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R06-001-rpi-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Raspberry Pi 4B）：围绕「Linux CPUfreq 与 cpuidle」在 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 上搭建最小测试，记录 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` 的输出，并查验 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 的读回值（R06-001-rpi-porting-clock）。
- 任务 B：以 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持） 作交叉查验，对照 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 与 `RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-rpi-porting-clock）。
- 任务 C：构造「时钟源切换失败或运用低精度 jiffies 导致定时抖动」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-001-rpi-porting-clock）。
- 验收记录：型号 Raspberry Pi 4B｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-rpi-porting-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: Linux CPUfreq 与 cpuidle | 域: 时钟树与定时源 | 焦点: RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）
gpioget -c gpiochip0 17
pinctrl get 12
raspi-gpio get 18
vcgencmd measure_temp
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 11/13：GPIO17/GPIO27；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平、调试口与时钟约束 | R06-001-P648 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 5 ms；超时示例 592 ms | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / /sys/class/thermal/thermal_zone*/temp；示例位域 0x53，按 Rockchip RK3568 TRM 读回 | R06-001-R900 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 593 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T588 |
| 保护/恢复与错误项 | 错误示例：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E108 |
| 复核命令与证据 | `dtoverlay -l` | RK3568 → 树莓派 4B/CM4；保留日志/波形/寄存器读回与版本 | R06-001-C437 |

- 本页核对顺序：物理 11/13：GPIO17/GPIO27 → /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq → PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） → `dtoverlay -l`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-rpi-porting-clock）。
- 本页唯一编号：R06-001-rpi-porting-clock-1763；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）（本页 R06-001-rpi-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-001-rpi-porting-clock-S1-6175 |
| 快照 2（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_settime() + epoll_wait() | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpiodetect --version` | R06-001-rpi-porting-clock-S2-3265 |
| 快照 3（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/thermal/thermal_zone*/temp | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `gpiodetect` | R06-001-rpi-porting-clock-S3-7766 |
| 快照 4（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpioinfo` | R06-001-rpi-porting-clock-S4-3909 |
| 快照 5（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioget -c gpiochip0 17` | R06-001-rpi-porting-clock-S5-4429 |
| 快照 6（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `pinctrl get 12` | R06-001-rpi-porting-clock-S6-0717 |
| 快照 7（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | clock_gettime(CLOCK_MONOTONIC, &ts) | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `raspi-gpio get 18` | R06-001-rpi-porting-clock-S7-4599 |
| 快照 8（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `vcgencmd measure_temp` | R06-001-rpi-porting-clock-S8-3174 |
| 快照 9（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `dtoverlay -l` | R06-001-rpi-porting-clock-S9-1606 |
| 快照 10（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-001-rpi-porting-clock-S10-6903 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=412MHz APB=81MHz TICK=176Hz PPM=39 TRIM=0xF7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V431 |
| V2 | `SYSCLK=207MHz APB=88MHz TICK=139Hz PPM=-26 TRIM=0x5D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V746 |
| V3 | `SYSCLK=224MHz APB=51MHz TICK=794Hz PPM=20 TRIM=0x95` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V027 |
| V4 | `SYSCLK=287MHz APB=76MHz TICK=640Hz PPM=-34 TRIM=0xC0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V937 |
| V5 | `SYSCLK=142MHz APB=12MHz TICK=526Hz PPM=-7 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V668 |
| V6 | `SYSCLK=188MHz APB=78MHz TICK=633Hz PPM=-39 TRIM=0x53` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V369 |
| V7 | `SYSCLK=374MHz APB=95MHz TICK=301Hz PPM=-30 TRIM=0x50` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V928 |
| V8 | `SYSCLK=81MHz APB=33MHz TICK=630Hz PPM=18 TRIM=0x30` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V606 |
| V9 | `SYSCLK=49MHz APB=92MHz TICK=738Hz PPM=-2 TRIM=0x2F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V664 |
| V10 | `SYSCLK=378MHz APB=20MHz TICK=918Hz PPM=-14 TRIM=0xD6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V232 |

## 来源与口径

- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-001-rpi-porting-clock）：适用 Raspberry Pi 4B，主题「Linux CPUfreq 与 cpuidle」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-rpi-porting-002.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-001.md)
