---
title: "树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——pthread 互斥量与优先级继承（BeagleBone Black → 树莓派 4B/CM4 · R06-014）"
description: "树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——pthread 互斥量与优先级继承；适用 Raspberry Pi CM4 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 树莓派 4B/CM4 / Raspberry Pi CM4 / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "BeagleBone Black System Reference Manual"
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——pthread 互斥量与优先级继承（BeagleBone Black → 树莓派 4B/CM4 · R06-014）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-014 ｜ **本页**：R06-014-rpi-porting-rtos

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R06-014-rpi-porting-rtos）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-014-rpi-porting-rtos）
- 存储与 SDK：2/4/8 GB LPDDR4；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-014-rpi-porting-rtos）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-014-rpi-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：pthread 互斥量与优先级继承（本页 R06-014-rpi-porting-rtos）
- 源平台口径：BeagleBone Black 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-014-rpi-porting-rtos）
- 目标平台口径：树莓派 4B/CM4 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-014-rpi-porting-rtos）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-014-rpi-porting-rtos）
- 核验日期：2026-12-17（本页 R06-014-rpi-porting-rtos）
- 本页编号：R06-014-rpi-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台**：本页比较 BeagleBone Black 与 树莓派 4B/CM4 在「pthread 互斥量与优先级继承」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-014-rpi-porting-rtos；源 SDK/RTOS 基线 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 BeagleBone Black System Reference Manual（2026-12 核验），目标文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-014-rpi-porting-rtos）。
2. **源/目标能力口径总览**：BeagleBone Black：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；树莓派 4B/CM4：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 调试串口 UART TX/RX/GND（3.3V 电平） 与 taskset / sched_setaffinity() 分别来自源/目标，逐项查明后再动手改写（本表 R06-014-rpi-porting-rtos）。
3. **引脚/调试/电平/供电对照**：BeagleBone Black：BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）；板载 LED/按键 GPIO；树莓派 4B/CM4：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 7：GPIO4（1-Wire/普通 IO）；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-014-rpi-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：BeagleBone Black：内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；树莓派 4B/CM4：内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-014-rpi-porting-rtos）。
5. **API/命令/工具链迁移**：BeagleBone Black：pthread_create() + pthread_setschedparam()；sched_setscheduler()；命令 `echo verify`；树莓派 4B/CM4：pthread_create() + pthread_setschedparam()；sched_setscheduler()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-014-rpi-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：BeagleBone Black：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；树莓派 4B/CM4：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-014-rpi-porting-rtos 定位码；先按 先复核 调试串口 UART TX/RX/GND（3.3V 电平） 与 taskset / sched_setaffinity() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-014-rpi-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：BeagleBone Black 中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinc…；时钟树与定时源（时钟）：BeagleBone Black 时钟：1 GHz（Cortex-A8），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 时钟：1.5 GHz（四核 A72），内核时钟源…；看门狗与复位安全（看门狗）：BeagleBone Black 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watc…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /…；调度与实时性（调度）：BeagleBone Black 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；树莓派 4B/CM4 Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-014-rpi-porting-rtos）。
8. **模块接线与电源/保护迁移**：BeagleBone Black：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；树莓派 4B/CM4：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-014-rpi-porting-rtos）。
9. **错误码/日志定位与失败回退**：BeagleBone Black：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；树莓派 4B/CM4：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-014-rpi-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone Black：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力比对）；树莓派 4B/CM4：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力比对）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-014-rpi-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 4B/CM4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 BeagleBone Black 与 树莓派 4B/CM4 两侧版本、实测值与遗留差异（本篇 R06-014-rpi-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-014-rpi-porting-rtos；源侧 BeagleBone Black 根据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），目标侧 树莓派 4B/CM4 根据 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-014-rpi-porting-rtos）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 树莓派 4B/CM4：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 按「pthread 互斥量与优先级继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-014） |
| 控制器/寄存器/中断优先级 | BeagleBone Black：内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | 树莓派 4B/CM4：内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | 按「pthread 互斥量与优先级继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-014） |
| RTOS API/命令/工具链 | BeagleBone Black：pthread_create() + pthread_setschedparam() | 树莓派 4B/CM4：pthread_create() + pthread_setschedparam() | 按「pthread 互斥量与优先级继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-014） |
| 错误码/喂狗/日志定位 | BeagleBone Black：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | 树莓派 4B/CM4：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | 按「pthread 互斥量与优先级继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-014） |
| 验证/回归/迁移清单 | BeagleBone Black：cat /proc/device-tree/model | 树莓派 4B/CM4：cat /sys/devices/system/clocksource/clocksource0/available_clocksource | 按「pthread 互斥量与优先级继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-014） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
# R06-014 · BeagleBone Black · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: pthread 互斥量与优先级继承 | 命令/接口名按实机替换，先读 --help/manual
set -u
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
echo 'verify R06-014 rtos other-sbc done'
```

### 树莓派 4B/CM4 侧片段

```bash
# R06-014 · 树莓派 4B/CM4 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Raspberry Pi CM4 | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: pthread 互斥量与优先级继承 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
echo 'verify R06-014 rtos rpi done'
```

## 使用与核验建议

阅读本表后可按 Raspberry Pi CM4 的「pthread 互斥量与优先级继承」核对清单复核 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 taskset / sched_setaffinity()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-014-rpi-porting-rtos）。 本页给出从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-014 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-014-rpi-porting-rtos）。

## 易错点与边界条件

- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本表 R06-014-rpi-porting-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-014-rpi-porting-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-014-rpi-porting-rtos 观察项）。
- 电气与实时边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「pthread 互斥量与优先级继承」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-014-rpi-porting-rtos）。
- 版本边界：R06-014-rpi-porting-rtos 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-014-rpi-porting-rtos）。

## 从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 taskset / sched_setaffinity() 的目标接口差异（R06-014-rpi-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 改写为目标侧 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-014-rpi-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 pthread_create() + pthread_setschedparam() 改写为目标侧 pthread_create() + pthread_setschedparam()，重写任务/队列/信号量/定时器/中断/看门狗与 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） 的错误恢复（R06-014-rpi-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-014-rpi-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R06-014-rpi-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-014）

- 任务 A（Raspberry Pi CM4）：围绕「pthread 互斥量与优先级继承」在 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 的读回值（R06-014-rpi-porting-rtos）。
- 任务 B：以 taskset / sched_setaffinity() 作交叉排查，对照 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 与 `物理 15：GPIO22` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-014 实测数据与日志（R06-014-rpi-porting-rtos）。
- 任务 C：构造「gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）」边界场景，按本表定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-014-rpi-porting-rtos）。
- 验收记录：型号 Raspberry Pi CM4｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：RTOS 内核与并发（交叉五类）｜R06-014｜本表 R06-014-rpi-porting-rtos｜核验人/日期：______。

```bash
# R06-014 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: pthread 互斥量与优先级继承 | 域: RTOS 内核与并发 | 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
raspi-gpio get 18
vcgencmd measure_temp
dtoverlay -l
uname -a
echo 'verify R06-014 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 12：GPIO18（PWM0/时钟）；物理 16：GPIO23 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的复用、电平、调试口与时钟约束 | R06-014-P250 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 7 ms；超时示例 1936 ms | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包）；示例位域 0x47，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-014-R343 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1258 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-014-T536 |
| 保护/恢复与错误项 | 错误示例：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-014-E951 |
| 复核命令与证据 | `cat /boot/firmware/config.txt / tail -30` | BeagleBone Black → 树莓派 4B/CM4；保留日志/波形/寄存器读回与版本 | R06-014-C966 |

- 本页核对顺序：物理 12：GPIO18（PWM0/时钟） → 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l → chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） → `cat /boot/firmware/config.txt / tail -30`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-014-rpi-porting-rtos）。
- 本页唯一编号：R06-014-rpi-porting-rtos-6857；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）（本页 R06-014-rpi-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 物理 15：GPIO22 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-014-rpi-porting-rtos-S1-8061 |
| 快照 2（RTOS 内核与并发） | 物理 16：GPIO23 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-014-rpi-porting-rtos-S2-6780 |
| 快照 3（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `lscpu` | R06-014-rpi-porting-rtos-S3-5721 |
| 快照 4（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `nproc` | R06-014-rpi-porting-rtos-S4-1161 |
| 快照 5（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /sys/power/state` | R06-014-rpi-porting-rtos-S5-8952 |
| 快照 6（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `chrt --version` | R06-014-rpi-porting-rtos-S6-4494 |
| 快照 7（RTOS 内核与并发） | 物理 1/17：3.3V | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `taskset --version` | R06-014-rpi-porting-rtos-S7-4612 |
| 快照 8（RTOS 内核与并发） | 物理 2/4：5V | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `vcgencmd measure_clock arm` | R06-014-rpi-porting-rtos-S8-2500 |
| 快照 9（RTOS 内核与并发） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `cat /boot/firmware/config.txt / tail -30` | R06-014-rpi-porting-rtos-S9-2641 |
| 快照 10（RTOS 内核与并发） | 物理 7：GPIO4（1-Wire/普通 IO） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect --version` | R06-014-rpi-porting-rtos-S10-4015 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-664 PRIO=9 STACK=3712 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V223 |
| V2 | `TASK=ctrl-748 PRIO=1 STACK=961 QUEUE=25 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V641 |
| V3 | `TASK=ctrl-100 PRIO=14 STACK=1533 QUEUE=8 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V924 |
| V4 | `TASK=ctrl-633 PRIO=14 STACK=2354 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V492 |
| V5 | `TASK=ctrl-513 PRIO=7 STACK=3373 QUEUE=26 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V959 |
| V6 | `TASK=ctrl-646 PRIO=14 STACK=2496 QUEUE=10 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V301 |
| V7 | `TASK=ctrl-913 PRIO=5 STACK=3580 QUEUE=22 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V750 |
| V8 | `TASK=ctrl-784 PRIO=9 STACK=2132 QUEUE=9 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V456 |
| V9 | `TASK=ctrl-408 PRIO=1 STACK=2745 QUEUE=13 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V147 |
| V10 | `TASK=ctrl-900 PRIO=18 STACK=3539 QUEUE=29 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-014-V460 |

## 来源与口径

- BeagleBone Black System Reference Manual
- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-014-rpi-porting-rtos）：适用 Raspberry Pi CM4，主题「pthread 互斥量与优先级继承」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-015（同系列同表型）](./r06-rpi-porting-015.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-014.md)
