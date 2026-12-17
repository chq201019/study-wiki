---
title: "RK3566 移植/验证速查表：从 BeagleBone Black 迁到 RK3566——PREEMPT_RT 抢占配置（BeagleBone Black → RK3566 · R06-011）"
description: "RK3566 移植/验证速查表：从 BeagleBone Black 迁到 RK3566——PREEMPT_RT 抢占配置；适用 RK3566（Orange Pi 3B / Zero 3） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → RK3566 / RK3566（Orange Pi 3B / Zero 3） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "BeagleBone Black System Reference Manual"
  - "Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3566 移植/验证速查表：从 BeagleBone Black 迁到 RK3566——PREEMPT_RT 抢占配置（BeagleBone Black → RK3566 · R06-011）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-rockchip-porting-scheduling

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R06-011-rockchip-porting-scheduling）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R06-011-rockchip-porting-scheduling）
- 存储与 SDK：1–8 GB LPDDR4/4X；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-011-rockchip-porting-scheduling）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-011-rockchip-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：PREEMPT_RT 抢占配置（本页 R06-011-rockchip-porting-scheduling）
- 源平台口径：BeagleBone Black 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-011-rockchip-porting-scheduling）
- 目标平台口径：RK3566 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3566 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3566）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-011-rockchip-porting-scheduling）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R06-011-rockchip-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-011-rockchip-porting-scheduling）
- 本页编号：R06-011-rockchip-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone Black 平台迁到 RK3566 平台**：本页比较 BeagleBone Black 与 RK3566 在「PREEMPT_RT 抢占设置」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-011-rockchip-porting-scheduling；源 SDK/RTOS 基线 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 BeagleBone Black System Reference Manual（2026-12 核验），目标文档 Rockchip RK3566 TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-011-rockchip-porting-scheduling）。
2. **源/目标能力口径总览**：BeagleBone Black：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；RK3566：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3566 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3566）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 /sys/kernel/tracing/（ftrace 事件开关，按内核设置） 与 chrt -r 50 ./app（SCHED_RR） 分别来自源/目标，逐项查明后再动手改写（本表 R06-011-rockchip-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：BeagleBone Black：散热片/风扇（持续 RT 压测防止降频）；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）；RK3566：GPIO0_A0–GPIO0_D7（bank0）；GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；RK3566：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-011-rockchip-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：BeagleBone Black：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；RK3566：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3566 TRM 和 SDK 头文件为准（本表 R06-011-rockchip-porting-scheduling）。
5. **API/命令/工具链迁移**：BeagleBone Black：chrt -f 80 ./app（SCHED_FIFO）；chrt -r 50 ./app（SCHED_RR）；命令 `echo verify`；RK3566：chrt -f 80 ./app（SCHED_FIFO）；chrt -r 50 ./app（SCHED_RR）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-011-rockchip-porting-scheduling）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：BeagleBone Black：BeagleBone Black（TI AM335x Cortex-A8） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；RK3566：RK3566（四核 Cortex-A55） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-011-rockchip-porting-scheduling 定位码；先按 调试时优先查明 /sys/kernel/tracing/（ftrace 事件开关，按内核设置） 与 chrt -r 50 ./app（SCHED_RR） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-011-rockchip-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：BeagleBone Black 运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linu…；RK3566 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；中断优先级与响应（中断优先级）：BeagleBone Black 中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事…；RK3566 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-…；时钟树与定时源（时钟）：BeagleBone Black 时钟：1 GHz（Cortex-A8），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC…；RK3566 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：BeagleBone Black 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watc…；RK3566 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-011-rockchip-porting-scheduling）。
8. **模块接线与电源/保护迁移**：BeagleBone Black：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；RK3566：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-011-rockchip-porting-scheduling）。
9. **错误码/日志定位与失败回退**：BeagleBone Black：实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；CPU 隔离/中断亲和未设置导致抖动大；RK3566：实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；CPU 隔离/中断亲和未设置导致抖动大；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-011-rockchip-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone Black：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；RK3566：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3566 TRM 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-011-rockchip-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3566 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 BeagleBone Black 与 RK3566 两侧版本、实测值与遗留差异（本表 R06-011-rockchip-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-011-rockchip-porting-scheduling；源侧 BeagleBone Black 依据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），目标侧 RK3566 依据 Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-011-rockchip-porting-scheduling）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | RK3566 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：散热片/风扇（持续 RT 压测避免降频） | RK3566：GPIO0_A0–GPIO0_D7（bank0） | 按「PREEMPT_RT 抢占配置」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |
| 控制器/寄存器/中断优先级 | BeagleBone Black：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | RK3566：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | 按「PREEMPT_RT 抢占配置」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |
| RTOS API/命令/工具链 | BeagleBone Black：chrt -f 80 ./app（SCHED_FIFO） | RK3566：chrt -f 80 ./app（SCHED_FIFO） | 按「PREEMPT_RT 抢占配置」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |
| 错误码/喂狗/日志定位 | BeagleBone Black：实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | RK3566：实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | 按「PREEMPT_RT 抢占配置」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |
| 验证/回归/迁移清单 | BeagleBone Black：cat /proc/interrupts | RK3566：gpioget -c gpiochip0 42 | 按「PREEMPT_RT 抢占配置」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-011） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
# R06-011 · BeagleBone Black · 调度与实时性 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: PREEMPT_RT 抢占配置 | 命令/接口名按实机替换，先读 --help/manual
set -u
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
echo 'verify R06-011 scheduling other-sbc done'
```

### RK3566 侧片段

```bash
# R06-011 · RK3566 · 调度与实时性 | 核验日期 2026-12-17
# 适用: RK3566（Orange Pi 3B / Zero 3） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: PREEMPT_RT 抢占配置 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
echo 'verify R06-011 scheduling rockchip done'
```

## 使用与核验建议

阅读本表后可按 RK3566（Orange Pi 3B / Zero 3） 的「PREEMPT_RT 抢占设置」核对清单比对 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 chrt -r 50 ./app（SCHED_RR），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-011-rockchip-porting-scheduling）。 本页给出从 BeagleBone Black 平台迁到 RK3566 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-011-rockchip-porting-scheduling）。

## 易错点与边界条件

- 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）（本篇 R06-011-rockchip-porting-scheduling 观察项）。
- 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）（本表 R06-011-rockchip-porting-scheduling 观察项）。
- CPU 隔离/中断亲和未设定导致抖动大（本表 R06-011-rockchip-porting-scheduling 观察项）。
- 电气与实时边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；RK3566：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「PREEMPT_RT 抢占设置」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-011-rockchip-porting-scheduling）。
- 版本边界：R06-011-rockchip-porting-scheduling 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-011-rockchip-porting-scheduling）。

## 从 BeagleBone Black 平台迁到 RK3566 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 RK3566 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 chrt -r 50 ./app（SCHED_RR） 的目标接口差异（R06-011-rockchip-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 改写为目标侧 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-011-rockchip-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 chrt -f 80 ./app（SCHED_FIFO） 改写为目标侧 chrt -f 80 ./app（SCHED_FIFO），重写任务/队列/信号量/定时器/中断/看门狗与 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） 的错误恢复（R06-011-rockchip-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioget -c gpiochip0 42` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-011-rockchip-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3566 版本、实测数据与遗留差异（R06-011-rockchip-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「PREEMPT_RT 抢占设定」在 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并复核 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 的读回值（R06-011-rockchip-porting-scheduling）。
- 任务 B：以 chrt -r 50 ./app（SCHED_RR） 作交叉查验，对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 与 `GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-rockchip-porting-scheduling）。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图（R06-011-rockchip-porting-scheduling）。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：调度与实时性（交叉五类）｜R06-011｜本篇 R06-011-rockchip-porting-scheduling｜核验人/日期：______。

```bash
# R06-011 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: PREEMPT_RT 抢占配置 | 域: 调度与实时性 | 焦点: GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
gpiodetect
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）；GPIO3_A0–GPIO3_D7（bank3） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / GPIO0_A0–GPIO0_D7（bank0） 的复用、电平、调试口与时钟约束 | R06-011-P814 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 7 ms；超时示例 2238 ms | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / /sys/kernel/debug/sched/features（按内核版本）；示例位域 0x4B，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-011-R810 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 959 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T295 |
| 保护/恢复与错误项 | 错误示例：实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E157 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | BeagleBone Black → RK3566；保留日志/波形/寄存器读回与版本 | R06-011-C983 |

- 本页核对顺序：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） → /sys/kernel/tracing/（ftrace 事件开关，按内核配置） → 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） → `gpioget -c gpiochip0 42`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-rockchip-porting-scheduling）。
- 本页唯一编号：R06-011-rockchip-porting-scheduling-3386；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0_A0–GPIO0_D7（bank0）（本页 R06-011-rockchip-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-011-rockchip-porting-scheduling-S1-5831 |
| 快照 2（调度与实时性） | GPIO0_A0–GPIO0_D7（bank0） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-011-rockchip-porting-scheduling-S2-6998 |
| 快照 3（调度与实时性） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `ls /sys/class/pwm/` | R06-011-rockchip-porting-scheduling-S3-3658 |
| 快照 4（调度与实时性） | GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-011-rockchip-porting-scheduling-S4-6023 |
| 快照 5（调度与实时性） | GPIO3_A0–GPIO3_D7（bank3） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpiodetect` | R06-011-rockchip-porting-scheduling-S5-3961 |
| 快照 6（调度与实时性） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpioinfo` | R06-011-rockchip-porting-scheduling-S6-9450 |
| 快照 7（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioget -c gpiochip0 42` | R06-011-rockchip-porting-scheduling-S7-5765 |
| 快照 8（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioset -c gpiochip0 42=1` | R06-011-rockchip-porting-scheduling-S8-2702 |
| 快照 9（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpiomon -c gpiochip0 42` | R06-011-rockchip-porting-scheduling-S9-6618 |
| 快照 10（调度与实时性） | GPIO0_A0–GPIO0_D7（bank0） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-011-rockchip-porting-scheduling-S10-7494 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=37ms JITTER=191us LOAD=15% SWITCH=30us DL=0x00` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V166 |
| V2 | `PERIOD=41ms JITTER=61us LOAD=34% SWITCH=20us DL=0xB6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V203 |
| V3 | `PERIOD=11ms JITTER=150us LOAD=84% SWITCH=25us DL=0x70` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V440 |
| V4 | `PERIOD=50ms JITTER=80us LOAD=89% SWITCH=28us DL=0xCC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V388 |
| V5 | `PERIOD=30ms JITTER=115us LOAD=32% SWITCH=20us DL=0x66` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V452 |
| V6 | `PERIOD=15ms JITTER=158us LOAD=54% SWITCH=24us DL=0x71` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V302 |
| V7 | `PERIOD=8ms JITTER=10us LOAD=88% SWITCH=11us DL=0x32` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V937 |
| V8 | `PERIOD=10ms JITTER=94us LOAD=15% SWITCH=11us DL=0xF5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V054 |
| V9 | `PERIOD=44ms JITTER=61us LOAD=45% SWITCH=30us DL=0x13` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V488 |
| V10 | `PERIOD=11ms JITTER=41us LOAD=64% SWITCH=3us DL=0xAD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V454 |

## 来源与口径

- BeagleBone Black System Reference Manual
- Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-011-rockchip-porting-scheduling）：适用 RK3566（Orange Pi 3B / Zero 3），主题「PREEMPT_RT 抢占配置」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-rockchip-porting-001.md)
- [上一轮同类速查表 R05](./r05-rockchip-porting-011.md)
