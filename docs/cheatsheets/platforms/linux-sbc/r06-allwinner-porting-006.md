---
title: "全志 H6 移植/验证速查表：从 树莓派 5 迁到 全志 H6——实时线程栈与内存水位监控（树莓派 5 → 全志 H6 · R06-006）"
description: "全志 H6 移植/验证速查表：从 树莓派 5 迁到 全志 H6——实时线程栈与内存水位监控；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → 全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Allwinner H6 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 全志 H6 移植/验证速查表：从 树莓派 5 迁到 全志 H6——实时线程栈与内存水位监控（树莓派 5 → 全志 H6 · R06-006）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-allwinner-porting-rtos

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R06-006-allwinner-porting-rtos）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R06-006-allwinner-porting-rtos）
- 存储与 SDK：1–4 GB LPDDR3/4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-006-allwinner-porting-rtos）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-006-allwinner-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：实时线程栈与内存水位监控（本页 R06-006-allwinner-porting-rtos）
- 源平台口径：树莓派 5 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-006-allwinner-porting-rtos）
- 目标平台口径：全志 H6 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H6 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H6）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.8 GHz（四核 A53）（本页 R06-006-allwinner-porting-rtos）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R06-006-allwinner-porting-rtos）
- 核验日期：2026-12-17（本页 R06-006-allwinner-porting-rtos）
- 本页编号：R06-006-allwinner-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 5 平台迁到 全志 H6 平台**：本页比较 树莓派 5 与 全志 H6 在「实时线程栈与内存水位监控」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-006-allwinner-porting-rtos；源 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt），目标文档 Allwinner H6 Datasheet 与 User Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-006-allwinner-porting-rtos）。
2. **源/目标能力口径总览**：树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；全志 H6：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H6 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H6）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 电源（5V/12V 按板卡，独立供电与散热） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-006-allwinner-porting-rtos）。
3. **引脚/调试/电平/供电对照**：树莓派 5：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27；全志 H6：调试串口 UART0（ttyS0，115200 8N1）；GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 H6：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-006-allwinner-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：树莓派 5：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；全志 H6：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Allwinner H6 Datasheet 与 User Manual 和 SDK 头文件为准（本篇 R06-006-allwinner-porting-rtos）。
5. **API/命令/工具链迁移**：树莓派 5：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；chrt -f 80 ./realtime_app；命令 `echo verify`；全志 H6：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；chrt -f 80 ./realtime_app；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-006-allwinner-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：树莓派 5：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；全志 H6：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-006-allwinner-porting-rtos 定位码；先按 记录与复现时保留 电源（5V/12V 按板卡，独立供电与散热） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-006-allwinner-porting-rtos）。
7. **五类主题跨平台迁移交叉复核**：除本域 RTOS 内核与并发（RTOS）外，迁移还要复核 中断优先级与响应（中断优先级）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；全志 H6 Allwinner H6（四核 Cortex-A53） 中断体系：Linux GPIO 中断：设备树 interrupt…；时钟树与定时源（时钟）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；全志 H6 Allwinner H6（四核 Cortex-A53） 时钟：1.8 GHz（四核 A53），内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watch…；全志 H6 Allwinner H6（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watc…；调度与实时性（调度）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；全志 H6 Allwinner H6（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-006-allwinner-porting-rtos）。
8. **模块接线与电源/保护迁移**：树莓派 5：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；全志 H6：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-006-allwinner-porting-rtos）。
9. **错误码/日志定位与失败回退**：树莓派 5：gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）；cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；全志 H6：pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）；cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-006-allwinner-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 5：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；全志 H6：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Allwinner H6 Datasheet 与 User Manual 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-006-allwinner-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 全志 H6 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 树莓派 5 与 全志 H6 两侧版本、实测值与遗留差异（本篇 R06-006-allwinner-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-006-allwinner-porting-rtos；源侧 树莓派 5 根据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，目标侧 全志 H6 根据 Allwinner H6 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-006-allwinner-porting-rtos）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | 全志 H6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 全志 H6：调试串口 UART0（ttyS0，115200 8N1） | 按「实时线程栈与内存水位监控」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 控制器/寄存器/中断优先级 | 树莓派 5：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | 全志 H6：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | 按「实时线程栈与内存水位监控」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| RTOS API/命令/工具链 | 树莓派 5：cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | 全志 H6：cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | 按「实时线程栈与内存水位监控」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 错误码/喂狗/日志定位 | 树莓派 5：gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | 全志 H6：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | 按「实时线程栈与内存水位监控」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 验证/回归/迁移清单 | 树莓派 5：nproc | 全志 H6：cat /sys/devices/system/clocksource/clocksource0/available_clocksource | 按「实时线程栈与内存水位监控」逐项改写并回归；先对照 树莓派 5 与 全志 H6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
# R06-006 · 树莓派 5 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 实时线程栈与内存水位监控 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /boot/firmware/config.txt | tail -30
dtoverlay -l
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
echo 'verify R06-006 rtos rpi done'
```

### 全志 H6 侧片段

```bash
# R06-006 · 全志 H6 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Allwinner H6（Orange Pi 3/One Plus） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 实时线程栈与内存水位监控 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
echo 'verify R06-006 rtos allwinner done'
```

## 使用与核验建议

本表面向 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「实时线程栈与内存水位监控」场景，先锁定焦点接口 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-006-allwinner-porting-rtos）。 本页给出从 树莓派 5 平台迁到 全志 H6 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-allwinner-porting-rtos）。

## 易错点与边界条件

- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）（本表 R06-006-allwinner-porting-rtos 观察项）。
- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本表 R06-006-allwinner-porting-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-006-allwinner-porting-rtos 观察项）。
- 复现边界：R06-006 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-006-allwinner-porting-rtos）。
- 版本边界：R06-006-allwinner-porting-rtos 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-allwinner-porting-rtos）。

## 从 树莓派 5 平台迁到 全志 H6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 全志 H6 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 的目标接口差异（R06-006-allwinner-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l 改写为目标侧 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-allwinner-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 改写为目标侧 cyclictest -m -S -p 80 -i 200 -D 60s -h 400，重写任务/队列/信号量/定时器/中断/看门狗与 pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） 的错误恢复（R06-006-allwinner-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-allwinner-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 全志 H6 版本、实测数据与遗留差异（R06-006-allwinner-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「实时线程栈与内存水位监控」在 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 的读回值（R06-006-allwinner-porting-rtos）。
- 任务 B：以 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 作交叉核对，对照 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 与 `PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H6 复用按手册）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-allwinner-porting-rtos）。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本表定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-006-allwinner-porting-rtos）。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-allwinner-porting-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 实时线程栈与内存水位监控 | 域: RTOS 内核与并发 | 焦点: USB-TTL 调试串口（3.3V TX/RX 交叉共地）
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板级 40-pin 排针（按板卡引脚图）；PWM 复用引脚（pwm0/pwmX，按板级 DT） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / 调试串口 UART0（ttyS0，115200 8N1） 的复用、电平、调试口与时钟约束 | R06-006-P028 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 6 ms；超时示例 1584 ms | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；示例位域 0x51，按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 读回 | R06-006-R479 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1985 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T578 |
| 保护/恢复与错误项 | 错误示例：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E673 |
| 复核命令与证据 | `cat /sys/power/state` | 树莓派 5 → 全志 H6；保留日志/波形/寄存器读回与版本 | R06-006-C969 |

- 本页核对顺序：板级 40-pin 排针（按板卡引脚图） → 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED → cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） → `cat /sys/power/state`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-allwinner-porting-rtos）。
- 本页唯一编号：R06-006-allwinner-porting-rtos-3249；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口 UART0（ttyS0，115200 8N1）（本页 R06-006-allwinner-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 3.3V/5V/GND 排针引脚 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-006-allwinner-porting-rtos-S1-7332 |
| 快照 2（RTOS 内核与并发） | 板载 LED/按键（gpio-leds/gpio-keys） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `ls /sys/class/pwm/` | R06-006-allwinner-porting-rtos-S2-0235 |
| 快照 3（RTOS 内核与并发） | 调试串口 UART0（ttyS0，115200 8N1） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-006-allwinner-porting-rtos-S3-9576 |
| 快照 4（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `cat /sys/class/thermal/thermal_zone0/temp` | R06-006-allwinner-porting-rtos-S4-5292 |
| 快照 5（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `dmesg / grep -i sunxi` | R06-006-allwinner-porting-rtos-S5-9047 |
| 快照 6（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `uname -a` | R06-006-allwinner-porting-rtos-S6-3034 |
| 快照 7（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /proc/cmdline` | R06-006-allwinner-porting-rtos-S7-1629 |
| 快照 8（RTOS 内核与并发） | PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H6 复用按手册） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /proc/interrupts` | R06-006-allwinner-porting-rtos-S8-9360 |
| 快照 9（RTOS 内核与并发） | 板级 40-pin 排针（按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-006-allwinner-porting-rtos-S9-8521 |
| 快照 10（RTOS 内核与并发） | I2C/SPI/UART/TWI 复用引脚 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-006-allwinner-porting-rtos-S10-5412 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-773 PRIO=11 STACK=883 QUEUE=4 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V503 |
| V2 | `TASK=ctrl-770 PRIO=12 STACK=662 QUEUE=8 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V848 |
| V3 | `TASK=ctrl-171 PRIO=3 STACK=2162 QUEUE=13 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V845 |
| V4 | `TASK=ctrl-342 PRIO=7 STACK=871 QUEUE=5 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V886 |
| V5 | `TASK=ctrl-406 PRIO=12 STACK=3367 QUEUE=28 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V664 |
| V6 | `TASK=ctrl-531 PRIO=4 STACK=804 QUEUE=2 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V703 |
| V7 | `TASK=ctrl-883 PRIO=17 STACK=1714 QUEUE=30 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V812 |
| V8 | `TASK=ctrl-996 PRIO=11 STACK=2104 QUEUE=16 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V123 |
| V9 | `TASK=ctrl-910 PRIO=9 STACK=896 QUEUE=16 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V860 |
| V10 | `TASK=ctrl-608 PRIO=5 STACK=4114 QUEUE=25 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V169 |

## 来源与口径

- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Allwinner H6 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-006-allwinner-porting-rtos）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「实时线程栈与内存水位监控」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-allwinner-porting-007.md)
- [上一轮同类速查表 R05](./r05-allwinner-porting-006.md)
