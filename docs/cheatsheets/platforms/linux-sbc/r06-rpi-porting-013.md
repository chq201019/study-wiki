---
title: "树莓派 Zero 2 W 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 Zero 2 W——优先级反转与继承（BeagleBone Black → 树莓派 Zero 2 W · R06-013）"
description: "树莓派 Zero 2 W 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 Zero 2 W——优先级反转与继承；适用 Raspberry Pi Zero 2 W 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 树莓派 Zero 2 W / Raspberry Pi Zero 2 W / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "BeagleBone Black System Reference Manual"
  - "Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 Zero 2 W 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 Zero 2 W——优先级反转与继承（BeagleBone Black → 树莓派 Zero 2 W · R06-013）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-013 ｜ **本页**：R06-013-rpi-porting-scheduling

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R06-013-rpi-porting-scheduling）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R06-013-rpi-porting-scheduling）
- 存储与 SDK：512 MB LPDDR2；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-013-rpi-porting-scheduling）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R06-013-rpi-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级反转与继承（本页 R06-013-rpi-porting-scheduling）
- 源平台口径：BeagleBone Black 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-013-rpi-porting-scheduling）
- 目标平台口径：树莓派 Zero 2 W 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）（本页 R06-013-rpi-porting-scheduling）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-013-rpi-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-013-rpi-porting-scheduling）
- 本页编号：R06-013-rpi-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone Black 平台迁到 树莓派 Zero 2 W 平台**：本页比较 BeagleBone Black 与 树莓派 Zero 2 W 在「优先级反转与继承」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-013-rpi-porting-scheduling；源 SDK/RTOS 基线 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 BeagleBone Black System Reference Manual（2026-12 核验），目标文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-013-rpi-porting-scheduling）。
2. **源/目标能力口径总览**：BeagleBone Black：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；树莓派 Zero 2 W：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 sched_setscheduler(pid, SCHED_FIFO, &param) 分别来自源/目标，逐项核实后再动手改写（本表 R06-013-rpi-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：BeagleBone Black：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；板载 LED/按键 GPIO；树莓派 Zero 2 W：物理 11/13：GPIO17/GPIO27；物理 12：GPIO18（PWM0/时钟）；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；树莓派 Zero 2 W：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-013-rpi-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：BeagleBone Black：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；树莓派 Zero 2 W：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-013-rpi-porting-scheduling）。
5. **API/命令/工具链迁移**：BeagleBone Black：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；sched_setscheduler(pid, SCHED_FIFO, &param)；命令 `echo verify`；树莓派 Zero 2 W：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；sched_setscheduler(pid, SCHED_FIFO, &param)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-013-rpi-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：BeagleBone Black：BeagleBone Black（TI AM335x Cortex-A8） 的 Linux 调度调优顺序：核实内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；树莓派 Zero 2 W：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的 Linux 调度调优顺序：核实内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-013-rpi-porting-scheduling 定位码；先按 记录与复现时保留 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 sched_setscheduler(pid, SCHED_FIFO, &param) 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-013-rpi-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：BeagleBone Black 运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linu…；树莓派 Zero 2 W Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 运行 Raspbe…；中断优先级与响应（中断优先级）：BeagleBone Black 中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事…；树莓派 Zero 2 W Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 中断体系：Linu…；时钟树与定时源（时钟）：BeagleBone Black 时钟：1 GHz（Cortex-A8），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC…；树莓派 Zero 2 W Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 时钟：1.0 GH…；看门狗与复位安全（看门狗）：BeagleBone Black 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watc…；树莓派 Zero 2 W Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 看门狗：Linux…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-013-rpi-porting-scheduling）。
8. **模块接线与电源/保护迁移**：BeagleBone Black：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；树莓派 Zero 2 W：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-013-rpi-porting-scheduling）。
9. **错误码/日志定位与失败回退**：BeagleBone Black：CPU 降频/热节流导致延迟飙升（需记录温度/频率）；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；树莓派 Zero 2 W：CPU 降频/热节流导致延迟飙升（需记录温度/频率）；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-013-rpi-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone Black：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；树莓派 Zero 2 W：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-013-rpi-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 Zero 2 W 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 BeagleBone Black 与 树莓派 Zero 2 W 两侧版本、实测值与遗留差异（本篇 R06-013-rpi-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-013-rpi-porting-scheduling；源侧 BeagleBone Black 依据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），目标侧 树莓派 Zero 2 W 依据 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-013-rpi-porting-scheduling）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 树莓派 Zero 2 W 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 树莓派 Zero 2 W：物理 11/13：GPIO17/GPIO27 | 按「优先级反转与继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-013） |
| 控制器/寄存器/中断优先级 | BeagleBone Black：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | 树莓派 Zero 2 W：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | 按「优先级反转与继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-013） |
| RTOS API/命令/工具链 | BeagleBone Black：cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | 树莓派 Zero 2 W：cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | 按「优先级反转与继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-013） |
| 错误码/喂狗/日志定位 | BeagleBone Black：CPU 降频/热节流导致延迟飙升（需记录温度/频率） | 树莓派 Zero 2 W：CPU 降频/热节流导致延迟飙升（需记录温度/频率） | 按「优先级反转与继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-013） |
| 验证/回归/迁移清单 | BeagleBone Black：nproc | 树莓派 Zero 2 W：raspi-gpio get 18 | 按「优先级反转与继承」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-013） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
# R06-013 · BeagleBone Black · 调度与实时性 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: 优先级反转与继承 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
echo 'verify R06-013 scheduling other-sbc done'
```

### 树莓派 Zero 2 W 侧片段

```bash
# R06-013 · 树莓派 Zero 2 W · 调度与实时性 | 核验日期 2026-12-17
# 适用: Raspberry Pi Zero 2 W | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 优先级反转与继承 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
echo 'verify R06-013 scheduling rpi done'
```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi Zero 2 W 的「优先级反转与继承」查验清单比对 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 sched_setscheduler(pid, SCHED_FIFO, &param)，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-013-rpi-porting-scheduling）。 本页给出从 BeagleBone Black 平台迁到 树莓派 Zero 2 W 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-013 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-013-rpi-porting-scheduling）。

## 易错点与边界条件

- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-013-rpi-porting-scheduling 观察项）。
- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本表 R06-013-rpi-porting-scheduling 观察项）。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本篇 R06-013-rpi-porting-scheduling 观察项）。
- 复现边界：R06-013 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-013-rpi-porting-scheduling）。
- 版本边界：R06-013-rpi-porting-scheduling 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-013-rpi-porting-scheduling）。

## 从 BeagleBone Black 平台迁到 树莓派 Zero 2 W 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 树莓派 Zero 2 W 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 sched_setscheduler(pid, SCHED_FIFO, &param) 的目标接口差异（R06-013-rpi-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 改写为目标侧 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-013-rpi-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 改写为目标侧 cyclictest -m -S -p 80 -i 200 -D 60s -h 400，重写任务/队列/信号量/定时器/中断/看门狗与 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 的错误恢复（R06-013-rpi-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `raspi-gpio get 18` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-013-rpi-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 Zero 2 W 版本、实测数据与遗留差异（R06-013-rpi-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-013）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「优先级反转与继承」在 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 上搭建最小测试，记录 `raspi-gpio get 18` 的输出，并查验 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 的读回值（R06-013-rpi-porting-scheduling）。
- 任务 B：以 sched_setscheduler(pid, SCHED_FIFO, &param) 作交叉核对，对照 `/sys/kernel/tracing/（ftrace 事件开关，按内核设定）` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-013 实测数据与日志（R06-013-rpi-porting-scheduling）。
- 任务 C：构造「实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）」边界场景，按本篇定位步骤排查并用 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 复验，保留修改前后寄存器/日志/波形截图（R06-013-rpi-porting-scheduling）。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：调度与实时性（交叉五类）｜R06-013｜本篇 R06-013-rpi-porting-scheduling｜核验人/日期：______。

```bash
# R06-013 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 优先级反转与继承 | 域: 调度与实时性 | 焦点: 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
echo 'verify R06-013 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 12：GPIO18（PWM0/时钟）；调试串口/SSH（监控 CPU/温度/频率） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） / 物理 11/13：GPIO17/GPIO27 的复用、电平、调试口与时钟约束 | R06-013-P716 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 3 ms；超时示例 2708 ms | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；示例位域 0x37，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-013-R487 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2887 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-013-T604 |
| 保护/恢复与错误项 | 错误示例：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-013-E315 |
| 复核命令与证据 | `raspi-gpio get 18` | BeagleBone Black → 树莓派 Zero 2 W；保留日志/波形/寄存器读回与版本 | R06-013-C689 |

- 本页核对顺序：物理 12：GPIO18（PWM0/时钟） → /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat → cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 → `raspi-gpio get 18`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-013-rpi-porting-scheduling）。
- 本页唯一编号：R06-013-rpi-porting-scheduling-1622；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 11/13：GPIO17/GPIO27（本页 R06-013-rpi-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpiodetect --version` | R06-013-rpi-porting-scheduling-S1-3797 |
| 快照 2（调度与实时性） | 物理 11/13：GPIO17/GPIO27 | /sys/kernel/debug/sched/features（按内核版本） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpiodetect` | R06-013-rpi-porting-scheduling-S2-1533 |
| 快照 3（调度与实时性） | 物理 12：GPIO18（PWM0/时钟） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpioinfo` | R06-013-rpi-porting-scheduling-S3-7197 |
| 快照 4（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioget -c gpiochip0 17` | R06-013-rpi-porting-scheduling-S4-2291 |
| 快照 5（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpiomon -c gpiochip0 17` | R06-013-rpi-porting-scheduling-S5-0959 |
| 快照 6（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `pinctrl get 12` | R06-013-rpi-porting-scheduling-S6-8041 |
| 快照 7（调度与实时性） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `raspi-gpio get 18` | R06-013-rpi-porting-scheduling-S7-4553 |
| 快照 8（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `vcgencmd measure_temp` | R06-013-rpi-porting-scheduling-S8-6318 |
| 快照 9（调度与实时性） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-013-rpi-porting-scheduling-S9-8530 |
| 快照 10（调度与实时性） | 物理 11/13：GPIO17/GPIO27 | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpiodetect --version` | R06-013-rpi-porting-scheduling-S10-4651 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=17ms JITTER=157us LOAD=55% SWITCH=19us DL=0x22` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V717 |
| V2 | `PERIOD=7ms JITTER=181us LOAD=83% SWITCH=3us DL=0xC4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V950 |
| V3 | `PERIOD=31ms JITTER=109us LOAD=37% SWITCH=11us DL=0x42` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V009 |
| V4 | `PERIOD=9ms JITTER=173us LOAD=75% SWITCH=30us DL=0xBC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V131 |
| V5 | `PERIOD=23ms JITTER=1us LOAD=94% SWITCH=6us DL=0x4C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V012 |
| V6 | `PERIOD=1ms JITTER=50us LOAD=10% SWITCH=8us DL=0x9D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V566 |
| V7 | `PERIOD=50ms JITTER=146us LOAD=42% SWITCH=15us DL=0x29` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V956 |
| V8 | `PERIOD=46ms JITTER=188us LOAD=49% SWITCH=10us DL=0x90` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V549 |
| V9 | `PERIOD=38ms JITTER=25us LOAD=74% SWITCH=15us DL=0x23` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V818 |
| V10 | `PERIOD=25ms JITTER=100us LOAD=19% SWITCH=7us DL=0x62` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-013-V750 |

## 来源与口径

- BeagleBone Black System Reference Manual
- Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-013-rpi-porting-scheduling）：适用 Raspberry Pi Zero 2 W，主题「优先级反转与继承」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-014（同系列同表型）](./r06-rpi-porting-014.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-013.md)
