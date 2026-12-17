---
title: "RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——timerfd 与 POSIX 定时器（全志 H3 → RK3588/RK3588S · R06-002）"
description: "RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——timerfd 与 POSIX 定时器；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——timerfd 与 POSIX 定时器（全志 H3 → RK3588/RK3588S · R06-002）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-rockchip-porting-rtos

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R06-002-rockchip-porting-rtos）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R06-002-rockchip-porting-rtos）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-002-rockchip-porting-rtos）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R06-002-rockchip-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：timerfd 与 POSIX 定时器（本页 R06-002-rockchip-porting-rtos）
- 源平台口径：全志 H3 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-002-rockchip-porting-rtos）
- 目标平台口径：RK3588/RK3588S 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）（本页 R06-002-rockchip-porting-rtos）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R06-002-rockchip-porting-rtos）
- 核验日期：2026-12-17（本页 R06-002-rockchip-porting-rtos）
- 本页编号：R06-002-rockchip-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 全志 H3 平台迁到 RK3588/RK3588S 平台**：本页比较 全志 H3 与 RK3588/RK3588S 在「timerfd 与 POSIX 定时器」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-rockchip-porting-rtos；源 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 Allwinner H3 Datasheet 与 User Manual，目标文档 Rockchip RK3588/RK3588S TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-rockchip-porting-rtos）。
2. **源/目标能力口径总览**：全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；RK3588/RK3588S：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-002-rockchip-porting-rtos）。
3. **引脚/调试/电平/供电对照**：全志 H3：板级 40-pin 排针（按板卡引脚图）；I2C/SPI/UART/TWI 复用引脚；RK3588/RK3588S：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；GPIO2_A0–GPIO2_D7（bank2）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3588/RK3588S：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-rockchip-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：全志 H3：调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；RK3588/RK3588S：调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3588/RK3588S TRM 和 SDK 头文件为准（本篇 R06-002-rockchip-porting-rtos）。
5. **API/命令/工具链迁移**：全志 H3：mlockall(MCL_CURRENT / MCL_FUTURE)；clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；命令 `echo verify`；RK3588/RK3588S：mlockall(MCL_CURRENT / MCL_FUTURE)；clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-002-rockchip-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：全志 H3：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；RK3588/RK3588S：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-002-rockchip-porting-rtos 定位码；先按 调试时优先查明 内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-002-rockchip-porting-rtos）。
7. **五类主题跨平台迁移交叉复核**：除本域 RTOS 内核与并发（RTOS）外，迁移还要复核 中断优先级与响应（中断优先级）：全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；RK3588/RK3588S 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-…；时钟树与定时源（时钟）：全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；RK3588/RK3588S 时钟：2.4 GHz（A76）+ 1.8 GHz（A55），内核时钟源为 ARM arch_timer（或 RISC-V…；看门狗与复位安全（看门狗）：全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；RK3588/RK3588S 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；调度与实时性（调度）：全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；RK3588/RK3588S 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-rockchip-porting-rtos）。
8. **模块接线与电源/保护迁移**：全志 H3：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；RK3588/RK3588S：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-rockchip-porting-rtos）。
9. **错误码/日志定位与失败回退**：全志 H3：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；RK3588/RK3588S：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-002-rockchip-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：全志 H3：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；RK3588/RK3588S：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3588/RK3588S TRM 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-002-rockchip-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3588/RK3588S 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 全志 H3 与 RK3588/RK3588S 两侧版本、实测值与遗留差异（本篇 R06-002-rockchip-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-rockchip-porting-rtos；源侧 全志 H3 根据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，目标侧 RK3588/RK3588S 根据 Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-rockchip-porting-rtos）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：板级 40-pin 排针（按板卡引脚图） | RK3588/RK3588S：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 按「timerfd 与 POSIX 定时器」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | 全志 H3：调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | RK3588/RK3588S：调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | 按「timerfd 与 POSIX 定时器」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | 全志 H3：mlockall(MCL_CURRENT / MCL_FUTURE) | RK3588/RK3588S：mlockall(MCL_CURRENT / MCL_FUTURE) | 按「timerfd 与 POSIX 定时器」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | 全志 H3：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | RK3588/RK3588S：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | 按「timerfd 与 POSIX 定时器」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | 全志 H3：echo 0 > /sys/class/pwm/pwmchip0/export | RK3588/RK3588S：echo 0 > /sys/class/pwm/pwmchip0/export | 按「timerfd 与 POSIX 定时器」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
# R06-002 · 全志 H3 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: timerfd 与 POSIX 定时器 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
echo 'verify R06-002 rtos allwinner done'
```

### RK3588/RK3588S 侧片段

```bash
# R06-002 · RK3588/RK3588S · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: RK3588（Rock 5B / Orange Pi 5） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: timerfd 与 POSIX 定时器 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
echo 'verify R06-002 rtos rockchip done'
```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「timerfd 与 POSIX 定时器」时，把 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 作为入口、RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-rockchip-porting-rtos）。 本页给出从 全志 H3 平台迁到 RK3588/RK3588S 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-rockchip-porting-rtos）。

## 易错点与边界条件

- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本篇 R06-002-rockchip-porting-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本篇 R06-002-rockchip-porting-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-002-rockchip-porting-rtos 观察项）。
- 电气与实时边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3588/RK3588S：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「timerfd 与 POSIX 定时器」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-002-rockchip-porting-rtos）。
- 版本边界：R06-002-rockchip-porting-rtos 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-rockchip-porting-rtos）。

## 从 全志 H3 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 RK3588/RK3588S 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 的目标接口差异（R06-002-rockchip-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 改写为目标侧 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-rockchip-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 mlockall(MCL_CURRENT / MCL_FUTURE) 改写为目标侧 mlockall(MCL_CURRENT / MCL_FUTURE)，重写任务/队列/信号量/定时器/中断/看门狗与 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） 的错误恢复（R06-002-rockchip-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `echo 0 > /sys/class/pwm/pwmchip0/export` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-rockchip-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R06-002-rockchip-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「timerfd 与 POSIX 定时器」在 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 上搭建最小复验，记录 `nproc` 的输出，并比对 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 的读回值（R06-002-rockchip-porting-rtos）。
- 任务 B：以 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 作交叉排查，对照 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-rockchip-porting-rtos）。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本篇定位步骤排查并用 `chrt --version` 复验，保留修改前后寄存器/日志/波形截图（R06-002-rockchip-porting-rtos）。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本表 R06-002-rockchip-porting-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: timerfd 与 POSIX 定时器 | 域: RTOS 内核与并发 | 焦点: GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）
cat /proc/device-tree/model
cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40
dmesg / grep -iE 'dw_wdt/rockchip/pwm'
gpiodetect
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板级 40-pin 排针（按各板引脚图）；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 的复用、电平、调试口与时钟约束 | R06-002-P600 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 17 ms；超时示例 1942 ms | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；示例位域 0x2C，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-002-R133 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2126 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T018 |
| 保护/恢复与错误项 | 错误示例：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E733 |
| 复核命令与证据 | `uname -a` | 全志 H3 → RK3588/RK3588S；保留日志/波形/寄存器读回与版本 | R06-002-C176 |

- 本页核对顺序：板级 40-pin 排针（按各板引脚图） → 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） → chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） → `uname -a`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-rockchip-porting-rtos）。
- 本页唯一编号：R06-002-rockchip-porting-rtos-6713；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）（本页 R06-002-rockchip-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | I2C 引脚（i2cX_SDA/SCL 复用） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dmesg / grep -iE 'dw_wdt/rockchip/pwm'` | R06-002-rockchip-porting-rtos-S1-5555 |
| 快照 2（RTOS 内核与并发） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiodetect` | R06-002-rockchip-porting-rtos-S2-8844 |
| 快照 3（RTOS 内核与并发） | UART 引脚（uartX_TX/RX 复用） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioinfo` | R06-002-rockchip-porting-rtos-S3-1529 |
| 快照 4（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpioget -c gpiochip0 42` | R06-002-rockchip-porting-rtos-S4-7996 |
| 快照 5（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpioset -c gpiochip0 42=1` | R06-002-rockchip-porting-rtos-S5-8171 |
| 快照 6（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiomon -c gpiochip0 42` | R06-002-rockchip-porting-rtos-S6-2082 |
| 快照 7（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-002-rockchip-porting-rtos-S7-4908 |
| 快照 8（RTOS 内核与并发） | GPIO0_A0–GPIO0_D7（bank0） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-002-rockchip-porting-rtos-S8-1901 |
| 快照 9（RTOS 内核与并发） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `ls /sys/class/pwm/` | R06-002-rockchip-porting-rtos-S9-4234 |
| 快照 10（RTOS 内核与并发） | GPIO2_A0–GPIO2_D7（bank2） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-002-rockchip-porting-rtos-S10-5156 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-251 PRIO=2 STACK=3811 QUEUE=5 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V897 |
| V2 | `TASK=ctrl-241 PRIO=12 STACK=3923 QUEUE=29 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V890 |
| V3 | `TASK=ctrl-531 PRIO=4 STACK=1465 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V275 |
| V4 | `TASK=ctrl-223 PRIO=18 STACK=1955 QUEUE=12 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V335 |
| V5 | `TASK=ctrl-937 PRIO=16 STACK=4020 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V846 |
| V6 | `TASK=ctrl-655 PRIO=1 STACK=3542 QUEUE=15 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V542 |
| V7 | `TASK=ctrl-140 PRIO=11 STACK=1699 QUEUE=17 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V930 |
| V8 | `TASK=ctrl-790 PRIO=4 STACK=1923 QUEUE=5 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V280 |
| V9 | `TASK=ctrl-983 PRIO=16 STACK=1575 QUEUE=13 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V707 |
| V10 | `TASK=ctrl-355 PRIO=4 STACK=2117 QUEUE=16 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V698 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-002-rockchip-porting-rtos）：适用 RK3588（Rock 5B / Orange Pi 5），主题「timerfd 与 POSIX 定时器」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-rockchip-porting-003.md)
- [上一轮同类速查表 R05](./r05-rockchip-porting-002.md)
