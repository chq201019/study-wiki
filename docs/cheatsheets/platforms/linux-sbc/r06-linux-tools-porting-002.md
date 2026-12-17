---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone Black 迁到 Linux pinmux/设备树/工具——用户态实时框架与协程模型（BeagleBone Black → Linux pinmux/设备树/工具 · R06-002）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone Black 迁到 Linux pinmux/设备树/工具——用户态实时框架与协程模型；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → Linux pinmux/设备树/工具 / Linux pinctrl/设备树工具（pinctrl/dtc） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "BeagleBone Black System Reference Manual"
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone Black 迁到 Linux pinmux/设备树/工具——用户态实时框架与协程模型（BeagleBone Black → Linux pinmux/设备树/工具 · R06-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-linux-tools-porting-rtos

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R06-002-linux-tools-porting-rtos）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-002-linux-tools-porting-rtos）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-002-linux-tools-porting-rtos）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-002-linux-tools-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：用户态实时框架与协程模型（本页 R06-002-linux-tools-porting-rtos）
- 源平台口径：BeagleBone Black 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-002-linux-tools-porting-rtos）
- 目标平台口径：Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-002-linux-tools-porting-rtos）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R06-002-linux-tools-porting-rtos）
- 核验日期：2026-12-17（本页 R06-002-linux-tools-porting-rtos）
- 本页编号：R06-002-linux-tools-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone Black 平台迁到 Linux pinmux/设备树/工具 平台**：本页比较 BeagleBone Black 与 Linux pinmux/设备树/工具 在「用户态实时框架与协程模型」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-linux-tools-porting-rtos；源 SDK/RTOS 基线 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），目标 SDK/RTOS 基线 Linux 6.6 LTS，源文档 BeagleBone Black System Reference Manual（2026-12 核验），目标文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-linux-tools-porting-rtos）。
2. **源/目标能力口径总览**：BeagleBone Black：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；Linux pinmux/设备树/工具：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 与 mlockall(MCL_CURRENT / MCL_FUTURE) 分别来自源/目标，逐项查明后再动手改写（本篇 R06-002-linux-tools-porting-rtos）。
3. **引脚/调试/电平/供电对照**：BeagleBone Black：PWM 排针复用引脚；电源 5V/3.3V/GND 排针；Linux pinmux/设备树/工具：DT gpio-keys/gpio-leds 节点；DT interrupt-parent/interrupts；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-linux-tools-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：BeagleBone Black：cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；Linux pinmux/设备树/工具：cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 和 SDK 头文件为准（本表 R06-002-linux-tools-porting-rtos）。
5. **API/命令/工具链迁移**：BeagleBone Black：timerfd_create() / timerfd_settime()；taskset / sched_setaffinity()；命令 `echo verify`；Linux pinmux/设备树/工具：timerfd_create() / timerfd_settime()；taskset / sched_setaffinity()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-002-linux-tools-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：BeagleBone Black：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；Linux pinmux/设备树/工具：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-002-linux-tools-porting-rtos 定位码；先按 写代码前先锁定 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 与 mlockall(MCL_CURRENT / MCL_FUTURE) 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-002-linux-tools-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：BeagleBone Black 中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GP…；时钟树与定时源（时钟）：BeagleBone Black 时钟：1 GHz（Cortex-A8），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timer…；看门狗与复位安全（看门狗）：BeagleBone Black 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watc…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux wat…；调度与实时性（调度）：BeagleBone Black 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-linux-tools-porting-rtos）。
8. **模块接线与电源/保护迁移**：BeagleBone Black：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；Linux pinmux/设备树/工具：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-linux-tools-porting-rtos）。
9. **错误码/日志定位与失败回退**：BeagleBone Black：RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；Linux pinmux/设备树/工具：RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；gpiodetect: command not found（安装 libgpiod / gpiod 包）；gpioinfo: Permission denied（无 gpio 组/udev 权限）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-002-linux-tools-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone Black：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；Linux pinmux/设备树/工具：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-002-linux-tools-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 Linux pinmux/设备树/工具 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 BeagleBone Black 与 Linux pinmux/设备树/工具 两侧版本、实测值与遗留差异（本表 R06-002-linux-tools-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-linux-tools-porting-rtos；源侧 BeagleBone Black 根据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），目标侧 Linux pinmux/设备树/工具 根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-linux-tools-porting-rtos）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：PWM 排针复用引脚 | Linux pinmux/设备树/工具：DT gpio-keys/gpio-leds 节点 | 按「用户态实时框架与协程模型」逐项改写并回归；先对照 BeagleBone Black 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | BeagleBone Black：cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | Linux pinmux/设备树/工具：cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | 按「用户态实时框架与协程模型」逐项改写并回归；先对照 BeagleBone Black 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | BeagleBone Black：timerfd_create() / timerfd_settime() | Linux pinmux/设备树/工具：timerfd_create() / timerfd_settime() | 按「用户态实时框架与协程模型」逐项改写并回归；先对照 BeagleBone Black 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | BeagleBone Black：RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | Linux pinmux/设备树/工具：RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | 按「用户态实时框架与协程模型」逐项改写并回归；先对照 BeagleBone Black 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | BeagleBone Black：nproc | Linux pinmux/设备树/工具：cat /proc/interrupts | 按「用户态实时框架与协程模型」逐项改写并回归；先对照 BeagleBone Black 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
# R06-002 · BeagleBone Black · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: 用户态实时框架与协程模型 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
echo 'verify R06-002 rtos other-sbc done'
```

### Linux pinmux/设备树/工具 侧片段

```bash
# R06-002 · Linux pinmux/设备树/工具 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Linux pinctrl/设备树工具（pinctrl/dtc） | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 用户态实时框架与协程模型 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R06-002 rtos linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））的「用户态实时框架与协程模型」场景，先锁定焦点接口 GPIO 输出/输入/上下拉（libgpiod settings） 与 mlockall(MCL_CURRENT / MCL_FUTURE)，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-002-linux-tools-porting-rtos）。 本页给出从 BeagleBone Black 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-linux-tools-porting-rtos）。

## 易错点与边界条件

- RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）（本篇 R06-002-linux-tools-porting-rtos 观察项）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）（本篇 R06-002-linux-tools-porting-rtos 观察项）。
- gpioinfo: Permission denied（无 gpio 组/udev 权限）（本表 R06-002-linux-tools-porting-rtos 观察项）。
- 电气与实时边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「用户态实时框架与协程模型」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-002-linux-tools-porting-rtos）。
- 版本边界：R06-002-linux-tools-porting-rtos 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-linux-tools-porting-rtos）。

## 从 BeagleBone Black 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO 输出/输入/上下拉（libgpiod settings） 与 mlockall(MCL_CURRENT / MCL_FUTURE) 的目标接口差异（R06-002-linux-tools-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 改写为目标侧 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-linux-tools-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 timerfd_create() / timerfd_settime() 改写为目标侧 timerfd_create() / timerfd_settime()，重写任务/队列/信号量/定时器/中断/看门狗与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 的错误恢复（R06-002-linux-tools-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/interrupts` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-linux-tools-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R06-002-linux-tools-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「用户态实时框架与协程模型」在 GPIO 输出/输入/上下拉（libgpiod settings） 上搭建最小测试，记录 `chrt --version` 的输出，并复核 `实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）` 的读回值（R06-002-linux-tools-porting-rtos）。
- 任务 B：以 mlockall(MCL_CURRENT / MCL_FUTURE) 作交叉排查，对照 `内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 与 `RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-linux-tools-porting-rtos）。
- 任务 C：构造「mlockall 失败（RLIMIT_MEMLOCK 太小）」边界场景，按本表定位步骤排查并用 `dtc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-002-linux-tools-porting-rtos）。
- 验收记录：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本篇 R06-002-linux-tools-porting-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: 用户态实时框架与协程模型 | 域: RTOS 内核与并发 | 焦点: GPIO 输出/输入/上下拉（libgpiod settings）
perf --version
trace-cmd --version 2>/dev/null // true
gpiodetect --version
gpiodetect
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USB-TTL 调试串口（3.3V TX/RX 交叉共地）；电源（5V/12V 按板卡，独立供电与散热） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / DT gpio-keys/gpio-leds 节点 的复用、电平、调试口与时钟约束 | R06-002-P897 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 20 ms；超时示例 2983 ms | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；示例位域 0x6B，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-002-R150 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2588 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T647 |
| 保护/恢复与错误项 | 错误示例：gpiodetect: command not found（安装 libgpiod / gpiod 包）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E920 |
| 复核命令与证据 | `dtc -I dts -O dtb -o board.dtb board.dts` | BeagleBone Black → Linux pinmux/设备树/工具；保留日志/波形/寄存器读回与版本 | R06-002-C544 |

- 本页核对顺序：USB-TTL 调试串口（3.3V TX/RX 交叉共地） → 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） → gpiodetect: command not found（安装 libgpiod / gpiod 包） → `dtc -I dts -O dtb -o board.dtb board.dts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-linux-tools-porting-rtos）。
- 本页唯一编号：R06-002-linux-tools-porting-rtos-2832；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 DT gpio-keys/gpio-leds 节点（本页 R06-002-linux-tools-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `taskset --version` | R06-002-linux-tools-porting-rtos-S1-2371 |
| 快照 2（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `dtc --version` | R06-002-linux-tools-porting-rtos-S2-4048 |
| 快照 3（RTOS 内核与并发） | /dev/gpiochipN line（offset/name） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `fdtdump --version 2>/dev/null // true` | R06-002-linux-tools-porting-rtos-S3-4337 |
| 快照 4（RTOS 内核与并发） | GPIO line 名称（DT gpio-line-names） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `perf --version` | R06-002-linux-tools-porting-rtos-S4-1031 |
| 快照 5（RTOS 内核与并发） | GPIO 输出/输入/上下拉（libgpiod settings） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `trace-cmd --version 2>/dev/null // true` | R06-002-linux-tools-porting-rtos-S5-6505 |
| 快照 6（RTOS 内核与并发） | GPIO 边沿事件（rising/falling/both） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpiodetect --version` | R06-002-linux-tools-porting-rtos-S6-4488 |
| 快照 7（RTOS 内核与并发） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpiodetect` | R06-002-linux-tools-porting-rtos-S7-0532 |
| 快照 8（RTOS 内核与并发） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpioinfo` | R06-002-linux-tools-porting-rtos-S8-1591 |
| 快照 9（RTOS 内核与并发） | DT gpio-keys/gpio-leds 节点 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpioget -c gpiochip0 17` | R06-002-linux-tools-porting-rtos-S9-1264 |
| 快照 10（RTOS 内核与并发） | DT interrupt-parent/interrupts | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpioset -c gpiochip0 17=1` | R06-002-linux-tools-porting-rtos-S10-4886 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-394 PRIO=19 STACK=507 QUEUE=18 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V522 |
| V2 | `TASK=ctrl-378 PRIO=12 STACK=4072 QUEUE=25 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V736 |
| V3 | `TASK=ctrl-191 PRIO=17 STACK=775 QUEUE=9 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V070 |
| V4 | `TASK=ctrl-776 PRIO=4 STACK=583 QUEUE=28 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V700 |
| V5 | `TASK=ctrl-663 PRIO=8 STACK=780 QUEUE=11 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V958 |
| V6 | `TASK=ctrl-827 PRIO=17 STACK=471 QUEUE=7 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V436 |
| V7 | `TASK=ctrl-336 PRIO=20 STACK=1303 QUEUE=12 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V983 |
| V8 | `TASK=ctrl-679 PRIO=16 STACK=3272 QUEUE=23 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V756 |
| V9 | `TASK=ctrl-615 PRIO=1 STACK=2599 QUEUE=24 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V235 |
| V10 | `TASK=ctrl-620 PRIO=12 STACK=1760 QUEUE=6 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V832 |

## 来源与口径

- BeagleBone Black System Reference Manual
- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）

- 口径说明（R06-002-linux-tools-porting-rtos）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「用户态实时框架与协程模型」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-linux-tools-porting-003.md)
- [上一轮同类速查表 R05](./r05-linux-tools-porting-002.md)
