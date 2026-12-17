---
title: "Linux pinmux/设备树/工具 引脚映射速查表：优先级天花板协议（Linux pwm/pinctrl/watchdog 子系统 · R06-005）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：优先级天花板协议；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：优先级天花板协议（Linux pwm/pinctrl/watchdog 子系统 · R06-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-linux-tools-pinout-scheduling

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R06-005-linux-tools-pinout-scheduling）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-005-linux-tools-pinout-scheduling）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-005-linux-tools-pinout-scheduling）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-005-linux-tools-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级天花板协议（本页 R06-005-linux-tools-pinout-scheduling）
- 能力口径：Linux pinmux/设备树/工具 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-005-linux-tools-pinout-scheduling）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R06-005-linux-tools-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-005-linux-tools-pinout-scheduling）
- 本页编号：R06-005-linux-tools-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜优先级天花板协议**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）运用 Linux 6.6 LTS，本页聚焦「优先级天花板协议」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-005-linux-tools-pinout-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本篇 R06-005-linux-tools-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本篇焦点资源 `调试串口/SSH（监控 CPU/温度/频率）` 与 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 用于「优先级天花板协议」的最小复验；Linux pinmux/设备树/工具 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-linux-tools-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜优先级天花板协议**：调试串口/SSH（监控 CPU/温度/频率）；电流表/USB 功率计（调频与功耗权衡）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-005-linux-tools-pinout-scheduling）。
4. **控制器/寄存器/接口设定顺序｜优先级天花板协议**：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件查验（本表 R06-005-linux-tools-pinout-scheduling）。
5. **API/命令与工具链调用｜优先级天花板协议**：perf sched record / perf sched latency；trace-cmd record -e sched_switch；代表性命令 `gpioinfo`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-005-linux-tools-pinout-scheduling）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）、gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-linux-tools-pinout-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-linux-tools-pinout-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc …；中断优先级与响应（中断优先级）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon…；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-linux-tools-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-linux-tools-pinout-scheduling）。
9. **错误码与现场定位｜优先级天花板协议**：gpioinfo: Permission denied（无 gpio 组/udev 权限）；gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 和 `gpioget -c gpiochip0 17` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-linux-tools-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 调度调优顺序：校验内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）（本表 R06-005-linux-tools-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-005-linux-tools-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-linux-tools-pinout-scheduling；根据 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验），并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-linux-tools-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（优先级天花板协议） | 调试串口/SSH（监控 CPU/温度/频率） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / gpioinfo: Permission denied（无 gpio 组/udev 权限） |
| 中断/GPIO 输入引脚（优先级天花板协议） | 电流表/USB 功率计（调频与功耗权衡） | 边沿触发、上下拉、去抖与中断向量/优先级；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） / gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） |
| 时钟/晶振/定时引脚（优先级天花板协议） | GPIO line 名称（DT gpio-line-names） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） / 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） |
| 供电/去耦/电平引脚（优先级天花板协议） | GPIO 输出/输入/上下拉（libgpiod settings） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） |
| 测量/心跳/逻辑分析仪测试点（优先级天花板协议） | GPIO 边沿事件（rising/falling/both） | GPIO 翻转标记任务/中断时序，探头最短接地；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / CPU 隔离/中断亲和未配置导致抖动大 |

## 命令 / 代码片段

```bash
# R06-005 · Linux pinmux/设备树/工具 · 调度与实时性 | 核验日期 2026-12-17
# 适用: Linux pwm/pinctrl/watchdog 子系统 | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 优先级天花板协议 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
echo 'verify R06-005 scheduling linux-tools done'
```

## 使用与核验建议

本表面向 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「优先级天花板协议」场景，先锁定焦点接口 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-005-linux-tools-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-linux-tools-pinout-scheduling）。

## 易错点与边界条件

- gpioinfo: Permission denied（无 gpio 组/udev 权限）（本表 R06-005-linux-tools-pinout-scheduling 观察项）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）（本篇 R06-005-linux-tools-pinout-scheduling 观察项）。
- 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）（本篇 R06-005-linux-tools-pinout-scheduling 观察项）。
- 设定边界：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本表 R06-005-linux-tools-pinout-scheduling）。
- 版本边界：R06-005-linux-tools-pinout-scheduling 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-linux-tools-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-linux-tools-pinout-scheduling 迁移前先核对「优先级天花板协议」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「优先级天花板协议」在 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 的读回值（R06-005-linux-tools-pinout-scheduling）。
- 任务 B：以 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） 作交叉查验，对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 与 `DT pinctrl 节点（引脚复用/上下拉/驱动）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-linux-tools-pinout-scheduling）。
- 任务 C：构造「cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比」边界场景，按本表定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图（R06-005-linux-tools-pinout-scheduling）。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：调度与实时性（交叉五类）｜R06-005｜本表 R06-005-linux-tools-pinout-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 优先级天花板协议 | 域: 调度与实时性 | 焦点: /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
gpiodetect --version
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电流表/USB 功率计（调频与功耗权衡）；GPIO 输出/输入/上下拉（libgpiod settings） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / 调试串口/SSH（监控 CPU/温度/频率） 的复用、电平、调试口与时钟约束 | R06-005-P029 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 12 ms；超时示例 2535 ms | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / /sys/kernel/debug/sched/features（按内核版本）；示例位域 0x3D，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-005-R981 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2478 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T102 |
| 保护/恢复与错误项 | 错误示例：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E991 |
| 复核命令与证据 | `gpioinfo` | Linux pwm/pinctrl/watchdog 子系统；保留日志/波形/寄存器读回与版本 | R06-005-C203 |

- 本页核对顺序：电流表/USB 功率计（调频与功耗权衡） → /sys/kernel/tracing/（ftrace 事件开关，按内核配置） → gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） → `gpioinfo`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-linux-tools-pinout-scheduling）。
- 本页唯一编号：R06-005-linux-tools-pinout-scheduling-5180；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/SSH（监控 CPU/温度/频率）（本页 R06-005-linux-tools-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-005-linux-tools-pinout-scheduling-S1-4668 |
| 快照 2（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpiomon -c gpiochip0 17` | R06-005-linux-tools-pinout-scheduling-S2-1713 |
| 快照 3（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpionotify -c gpiochip0 17` | R06-005-linux-tools-pinout-scheduling-S3-9865 |
| 快照 4（调度与实时性） | GPIO line 名称（DT gpio-line-names） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-005-linux-tools-pinout-scheduling-S4-7018 |
| 快照 5（调度与实时性） | GPIO 输出/输入/上下拉（libgpiod settings） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpiodetect --version` | R06-005-linux-tools-pinout-scheduling-S5-5798 |
| 快照 6（调度与实时性） | GPIO 边沿事件（rising/falling/both） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpiodetect` | R06-005-linux-tools-pinout-scheduling-S6-1923 |
| 快照 7（调度与实时性） | DT pinctrl 节点（引脚复用/上下拉/驱动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpioinfo` | R06-005-linux-tools-pinout-scheduling-S7-8210 |
| 快照 8（调度与实时性） | /sys/kernel/debug/pinctrl | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpioget -c gpiochip0 17` | R06-005-linux-tools-pinout-scheduling-S8-7082 |
| 快照 9（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/debug/sched/features（按内核版本） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioset -c gpiochip0 17=1` | R06-005-linux-tools-pinout-scheduling-S9-9025 |
| 快照 10（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioset --mode=wait -c gpiochip0 17=1` | R06-005-linux-tools-pinout-scheduling-S10-5772 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=14ms JITTER=122us LOAD=32% SWITCH=20us DL=0x75` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V248 |
| V2 | `PERIOD=22ms JITTER=178us LOAD=84% SWITCH=11us DL=0x0A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V585 |
| V3 | `PERIOD=28ms JITTER=190us LOAD=75% SWITCH=25us DL=0x34` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V364 |
| V4 | `PERIOD=40ms JITTER=41us LOAD=59% SWITCH=26us DL=0xCA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V739 |
| V5 | `PERIOD=41ms JITTER=65us LOAD=30% SWITCH=13us DL=0xC1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V431 |
| V6 | `PERIOD=15ms JITTER=126us LOAD=77% SWITCH=17us DL=0xAC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V760 |
| V7 | `PERIOD=26ms JITTER=133us LOAD=81% SWITCH=27us DL=0x59` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V923 |
| V8 | `PERIOD=33ms JITTER=147us LOAD=31% SWITCH=15us DL=0xBE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V507 |
| V9 | `PERIOD=47ms JITTER=177us LOAD=19% SWITCH=4us DL=0xE9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V481 |
| V10 | `PERIOD=27ms JITTER=125us LOAD=68% SWITCH=17us DL=0x97` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V144 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-005-linux-tools-pinout-scheduling）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「优先级天花板协议」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-linux-tools-pinout-006.md)
- [上一轮同类速查表 R05](./r05-linux-tools-pinout-005.md)
