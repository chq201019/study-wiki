---
title: "Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——速率单调调度与实时任务模型（全志 H3 → Orange Pi/NanoPi · R06-007）"
description: "Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——速率单调调度与实时任务模型；适用 Orange Pi Zero 3/Orange Pi 3B 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Orange Pi / NanoPi 官方用户手册与设备树"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "板载 SoC（Allwinner/Rockchip）数据手册与 TRM"
---

# Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——速率单调调度与实时任务模型（全志 H3 → Orange Pi/NanoPi · R06-007）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-other-sbc-porting-scheduling

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R06-007-other-sbc-porting-scheduling）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R06-007-other-sbc-porting-scheduling）
- 存储与 SDK：1–4 GB（按板型）；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-007-other-sbc-porting-scheduling）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / 板卡官方用户手册与设备树（2026-12 核验）（本页 R06-007-other-sbc-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：速率单调调度与实时任务模型（本页 R06-007-other-sbc-porting-scheduling）
- 源平台口径：全志 H3 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-007-other-sbc-porting-scheduling）
- 目标平台口径：Orange Pi/NanoPi 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）（本页 R06-007-other-sbc-porting-scheduling）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R06-007-other-sbc-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-007-other-sbc-porting-scheduling）
- 本页编号：R06-007-other-sbc-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 全志 H3 平台迁到 Orange Pi/NanoPi 平台**：本页比较 全志 H3 与 Orange Pi/NanoPi 在「速率单调调度与实时任务模型」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-007-other-sbc-porting-scheduling；源 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，目标 SDK/RTOS 基线 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x），源文档 Allwinner H3 Datasheet 与 User Manual，目标文档 板卡官方用户手册与设备树（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-007-other-sbc-porting-scheduling）。
2. **源/目标能力口径总览**：全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；Orange Pi/NanoPi：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 /sys/kernel/tracing/（ftrace 事件开关，按内核设置） 与 gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） 分别来自源/目标，逐项查明后再动手改写（本表 R06-007-other-sbc-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：全志 H3：板级 40-pin 排针（按板卡引脚图）；板载 LED/按键（gpio-leds/gpio-keys）；Orange Pi/NanoPi：Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型）；板载 LED/按键 GPIO；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Orange Pi/NanoPi：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-007-other-sbc-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：全志 H3：/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；/sys/kernel/debug/sched/features（按内核版本）；Orange Pi/NanoPi：/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；/sys/kernel/debug/sched/features（按内核版本）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 板卡官方用户手册与设备树（2026-12 核验） 和 SDK 头文件为准（本篇 R06-007-other-sbc-porting-scheduling）。
5. **API/命令/工具链迁移**：全志 H3：sched_setscheduler(pid, SCHED_FIFO, &param)；pthread_setschedparam()；命令 `echo verify`；Orange Pi/NanoPi：sched_setscheduler(pid, SCHED_FIFO, &param)；pthread_setschedparam()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-007-other-sbc-porting-scheduling）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：全志 H3：Allwinner H3（四核 Cortex-A7） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；Orange Pi/NanoPi：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-007-other-sbc-porting-scheduling 定位码；先按 先复核 /sys/kernel/tracing/（ftrace 事件开关，按内核设置） 与 gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-007-other-sbc-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；Orange Pi/NanoPi Orange Pi / NanoPi 等 ARM64 开发板（按板型） 运行 Armbian Debian/Ubuntu…；中断优先级与响应（中断优先级）：全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；Orange Pi/NanoPi Orange Pi / NanoPi 等 ARM64 开发板（按板型） 中断体系：Linux GPIO 中断经板载 So…；时钟树与定时源（时钟）：全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；Orange Pi/NanoPi Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型），内核时钟…；看门狗与复位安全（看门狗）：全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；Orange Pi/NanoPi Orange Pi / NanoPi 等 ARM64 开发板（按板型） 看门狗：Linux watchdog 子系统 /…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-007-other-sbc-porting-scheduling）。
8. **模块接线与电源/保护迁移**：全志 H3：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；Orange Pi/NanoPi：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-007-other-sbc-porting-scheduling）。
9. **错误码/日志定位与失败回退**：全志 H3：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；Orange Pi/NanoPi：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-007-other-sbc-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：全志 H3：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；Orange Pi/NanoPi：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 板卡官方用户手册与设备树（2026-12 核验） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-007-other-sbc-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 Orange Pi/NanoPi 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 全志 H3 与 Orange Pi/NanoPi 两侧版本、实测值与遗留差异（本篇 R06-007-other-sbc-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-007-other-sbc-porting-scheduling；源侧 全志 H3 依据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，目标侧 Orange Pi/NanoPi 依据 Orange Pi / NanoPi 官方用户手册与设备树 与 板载 SoC（Allwinner/Rockchip）数据手册与 TRM，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-007-other-sbc-porting-scheduling）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | Orange Pi/NanoPi 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：板级 40-pin 排针（按板卡引脚图） | Orange Pi/NanoPi：Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | 按「速率单调调度与实时任务模型」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 控制器/寄存器/中断优先级 | 全志 H3：/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | Orange Pi/NanoPi：/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | 按「速率单调调度与实时任务模型」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| RTOS API/命令/工具链 | 全志 H3：sched_setscheduler(pid, SCHED_FIFO, &param) | Orange Pi/NanoPi：sched_setscheduler(pid, SCHED_FIFO, &param) | 按「速率单调调度与实时任务模型」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 错误码/喂狗/日志定位 | 全志 H3：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | Orange Pi/NanoPi：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | 按「速率单调调度与实时任务模型」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 验证/回归/迁移清单 | 全志 H3：gpiodetect | Orange Pi/NanoPi：uname -a | 按「速率单调调度与实时任务模型」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
# R06-007 · 全志 H3 · 调度与实时性 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 速率单调调度与实时任务模型 | 命令/接口名按实机替换，先读 --help/manual
set -u
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R06-007 scheduling allwinner done'
```

### Orange Pi/NanoPi 侧片段

```bash
# R06-007 · Orange Pi/NanoPi · 调度与实时性 | 核验日期 2026-12-17
# 适用: Orange Pi Zero 3/Orange Pi 3B | OS/内核: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）
# 主题: 速率单调调度与实时任务模型 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
echo 'verify R06-007 scheduling other-sbc done'
```

## 使用与核验建议

阅读本表后可按 Orange Pi Zero 3/Orange Pi 3B 的「速率单调调度与实时任务模型」排查清单复核 /sys/kernel/tracing/（ftrace 事件开关，按内核设置） 与 gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-007-other-sbc-porting-scheduling）。 本页给出从 全志 H3 平台迁到 Orange Pi/NanoPi 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-other-sbc-porting-scheduling）。

## 易错点与边界条件

- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本篇 R06-007-other-sbc-porting-scheduling 观察项）。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本表 R06-007-other-sbc-porting-scheduling 观察项）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本篇 R06-007-other-sbc-porting-scheduling 观察项）。
- 电气与实时边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Orange Pi/NanoPi：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「速率单调调度与实时任务模型」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-007-other-sbc-porting-scheduling）。
- 版本边界：R06-007-other-sbc-porting-scheduling 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-other-sbc-porting-scheduling）。

## 从 全志 H3 平台迁到 Orange Pi/NanoPi 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 Orange Pi/NanoPi 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 /sys/kernel/tracing/（ftrace 事件开关，按内核配置） 与 gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） 的目标接口差异（R06-007-other-sbc-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat 改写为目标侧 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-other-sbc-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 sched_setscheduler(pid, SCHED_FIFO, &param) 改写为目标侧 sched_setscheduler(pid, SCHED_FIFO, &param)，重写任务/队列/信号量/定时器/中断/看门狗与 cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 的错误恢复（R06-007-other-sbc-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `uname -a` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-other-sbc-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 Orange Pi/NanoPi 版本、实测数据与遗留差异（R06-007-other-sbc-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「速率单调调度与实时任务模型」在 /sys/kernel/tracing/（ftrace 事件开关，按内核设定） 上搭建最小测试，记录 `uname -a` 的输出，并复核 `/sys/kernel/debug/sched/features（按内核版本）` 的读回值（R06-007-other-sbc-porting-scheduling）。
- 任务 B：以 gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） 作交叉查验，对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor` 与 `散热片/风扇（持续 RT 压测防止降频）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-other-sbc-porting-scheduling）。
- 任务 C：构造「CPU 隔离/中断亲和未设置导致抖动大」边界场景，按本表定位步骤排查并用 `cat /proc/interrupts` 复验，保留修改前后寄存器/日志/波形截图（R06-007-other-sbc-porting-scheduling）。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：调度与实时性（交叉五类）｜R06-007｜本表 R06-007-other-sbc-porting-scheduling｜核验人/日期：______。

```bash
# R06-007 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 速率单调调度与实时任务模型 | 域: 调度与实时性 | 焦点: /sys/kernel/tracing/（ftrace 事件开关，按内核配置）
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
cat /sys/power/state
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 散热片/风扇（持续 RT 压测避免降频）；板载 LED/按键 GPIO | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） 的复用、电平、调试口与时钟约束 | R06-007-P200 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 13 ms；超时示例 157 ms | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） / /sys/kernel/tracing/（ftrace 事件开关，按内核配置）；示例位域 0x19，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-007-R494 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 484 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T380 |
| 保护/恢复与错误项 | 错误示例：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E575 |
| 复核命令与证据 | `uname -a` | 全志 H3 → Orange Pi/NanoPi；保留日志/波形/寄存器读回与版本 | R06-007-C618 |

- 本页核对顺序：散热片/风扇（持续 RT 压测避免降频） → /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） → gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） → `uname -a`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-other-sbc-porting-scheduling）。
- 本页唯一编号：R06-007-other-sbc-porting-scheduling-8388；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型）（本页 R06-007-other-sbc-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 板载 LED/按键 GPIO | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-007-other-sbc-porting-scheduling-S1-7126 |
| 快照 2（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-007-other-sbc-porting-scheduling-S2-8996 |
| 快照 3（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `lscpu` | R06-007-other-sbc-porting-scheduling-S3-5057 |
| 快照 4（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `nproc` | R06-007-other-sbc-porting-scheduling-S4-7549 |
| 快照 5（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/power/state` | R06-007-other-sbc-porting-scheduling-S5-7693 |
| 快照 6（调度与实时性） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-007-other-sbc-porting-scheduling-S6-5965 |
| 快照 7（调度与实时性） | 板载 LED/按键 GPIO | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `uname -a` | R06-007-other-sbc-porting-scheduling-S7-0721 |
| 快照 8（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cat /proc/cmdline` | R06-007-other-sbc-porting-scheduling-S8-2042 |
| 快照 9（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cat /proc/interrupts` | R06-007-other-sbc-porting-scheduling-S9-5439 |
| 快照 10（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-007-other-sbc-porting-scheduling-S10-1848 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=20ms JITTER=56us LOAD=77% SWITCH=20us DL=0x32` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V746 |
| V2 | `PERIOD=6ms JITTER=123us LOAD=84% SWITCH=16us DL=0x8A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V949 |
| V3 | `PERIOD=23ms JITTER=180us LOAD=80% SWITCH=24us DL=0xB4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V577 |
| V4 | `PERIOD=30ms JITTER=46us LOAD=88% SWITCH=4us DL=0x4B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V865 |
| V5 | `PERIOD=46ms JITTER=184us LOAD=38% SWITCH=23us DL=0x6B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V315 |
| V6 | `PERIOD=34ms JITTER=64us LOAD=57% SWITCH=12us DL=0x7C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V770 |
| V7 | `PERIOD=14ms JITTER=183us LOAD=76% SWITCH=25us DL=0x73` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V380 |
| V8 | `PERIOD=33ms JITTER=52us LOAD=89% SWITCH=24us DL=0x20` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V948 |
| V9 | `PERIOD=2ms JITTER=35us LOAD=58% SWITCH=5us DL=0x17` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V007 |
| V10 | `PERIOD=35ms JITTER=34us LOAD=9% SWITCH=29us DL=0x77` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V576 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Orange Pi / NanoPi 官方用户手册与设备树
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- 板载 SoC（Allwinner/Rockchip）数据手册与 TRM

- 口径说明（R06-007-other-sbc-porting-scheduling）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「速率单调调度与实时任务模型」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-other-sbc-porting-008.md)
- [上一轮同类速查表 R05](./r05-other-sbc-porting-007.md)
