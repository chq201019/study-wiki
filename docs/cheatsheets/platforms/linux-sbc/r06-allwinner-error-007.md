---
title: "全志 H3 错误码速查表：速率单调调度与实时任务模型（Allwinner H3（Orange Pi PC/Zero） · R06-007）"
description: "全志 H3 错误码速查表：速率单调调度与实时任务模型；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi PC/Zero 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 H3 错误码速查表：速率单调调度与实时任务模型（Allwinner H3（Orange Pi PC/Zero） · R06-007）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-allwinner-error-scheduling

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R06-007-allwinner-error-scheduling）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R06-007-allwinner-error-scheduling）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-007-allwinner-error-scheduling）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-007-allwinner-error-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：速率单调调度与实时任务模型（本页 R06-007-allwinner-error-scheduling）
- 能力口径：全志 H3 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-007-allwinner-error-scheduling）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页 R06-007-allwinner-error-scheduling）
- 核验日期：2026-12-17（本页 R06-007-allwinner-error-scheduling）
- 本页编号：R06-007-allwinner-error-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜速率单调调度与实时任务模型**：全志 H3（适用 Allwinner H3（Orange Pi PC/Zero））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「速率单调调度与实时任务模型」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-007-allwinner-error-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H3 Datasheet 与 User Manual 与页首为准（本篇 R06-007-allwinner-error-scheduling）。
2. **调度与实时性 实例与能力口径**：Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本表焦点资源 `GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）` 与 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 用于「速率单调调度与实时任务模型」的最小复验；全志 H3 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-007-allwinner-error-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜速率单调调度与实时任务模型**：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）；调试串口/SSH（监控 CPU/温度/频率）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-007-allwinner-error-scheduling）。
4. **控制器/寄存器/接口设定顺序｜速率单调调度与实时任务模型**：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H3 Datasheet 与 User Manual 与 SDK 头文件复核（本篇 R06-007-allwinner-error-scheduling）。
5. **API/命令与工具链调用｜速率单调调度与实时任务模型**：taskset -c 2 ./app（绑定 CPU2）；cyclictest -m -S -p 80 -i 200 -D 60s -h 400；代表性命令 `gpioget -c gpiochip0 6`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-007-allwinner-error-scheduling）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 板载 LED/按键（gpio-leds/gpio-keys）、CPU 降频/热节流导致延迟飙升（需记录温度/频率） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-allwinner-error-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-007-allwinner-error-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi…；中断优先级与响应（中断优先级）：Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属…；时钟树与定时源（时钟）：Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC time…；看门狗与复位安全（看门狗）：Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watch…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-allwinner-error-scheduling）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-007-allwinner-error-scheduling）。
9. **错误码与现场定位｜速率单调调度与实时任务模型**：CPU 隔离/中断亲和未设定导致抖动大；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 和 `gpioset -c gpiochip0 6=1` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-007-allwinner-error-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Allwinner H3（四核 Cortex-A7） 的 Linux 调度调优顺序：核实内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 板载 LED/按键（gpio-leds/gpio-keys） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本表 R06-007-allwinner-error-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H3 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-007-allwinner-error-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-allwinner-error-scheduling；根据 Orange Pi PC/Zero 板级原理图与 Device Tree 与 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验），并对照 Allwinner H3 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-007-allwinner-error-scheduling）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| CPU 隔离/中断亲和未配置导致抖动大 | 中断不进/优先级配置错误（速率单调调度与实时任务模型） | 查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与日志/复位原因；`gpioget -c gpiochip0 6` | 先查时钟/引脚与中断使能；GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） |
| CPU 降频/热节流导致延迟飙升（需记录温度/频率） | 时钟/晶振/波特率或 tick 偏差（速率单调调度与实时任务模型） | 查 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与日志/复位原因；`gpioset -c gpiochip0 6=1` | 回读状态/时钟寄存器并重算分频；调试串口/SSH（监控 CPU/温度/频率） |
| cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | 栈溢出/HardFault/异常崩溃（速率单调调度与实时任务模型） | 查 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 与日志/复位原因；`gpiomon -c gpiochip0 6` | 查栈水位/HardFault 寄存器；电流表/USB 功率计（调频与功耗权衡） |
| gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | 看门狗复位/喂狗超时（速率单调调度与实时任务模型） | 查 /sys/kernel/tracing/（ftrace 事件开关，按内核配置） 与日志/复位原因；`dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | 查喂狗路径与复位标志；散热片/风扇（持续 RT 压测避免降频） |
| gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | 任务饥饿/死锁/优先级反转/构建错误（速率单调调度与实时任务模型） | 查 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat 与日志/复位原因；`cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | 查阻塞/锁顺序与任务优先级；板级 40-pin 排针（按板卡引脚图） |

## 命令 / 代码片段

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

## 使用与核验建议

阅读本表后可按 Allwinner H3（Orange Pi PC/Zero） 的「速率单调调度与实时任务模型」查验清单复核 板载 LED/按键（gpio-leds/gpio-keys） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-007-allwinner-error-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-allwinner-error-scheduling）。

## 易错点与边界条件

- CPU 隔离/中断亲和未设置导致抖动大（本表 R06-007-allwinner-error-scheduling 观察项）。
- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-007-allwinner-error-scheduling 观察项）。
- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本表 R06-007-allwinner-error-scheduling 观察项）。
- 设定边界：板载 LED/按键（gpio-leds/gpio-keys） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Allwinner H3 Datasheet 与 User Manual 对照复位值与保留位（本篇 R06-007-allwinner-error-scheduling）。
- 版本边界：R06-007-allwinner-error-scheduling 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-allwinner-error-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-allwinner-error-scheduling 迁移前先核对「速率单调调度与实时任务模型」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键（gpio-leds/gpio-keys） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「速率单调调度与实时任务模型」在 板载 LED/按键（gpio-leds/gpio-keys） 上搭建最小测试，记录 `gpioget -c gpiochip0 6` 的输出，并复核 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 的读回值（R06-007-allwinner-error-scheduling）。
- 任务 B：以 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 作交叉核对，对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 与 `板载 LED/按键（gpio-leds/gpio-keys）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-allwinner-error-scheduling）。
- 任务 C：构造「实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）」边界场景，按本表定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-007-allwinner-error-scheduling）。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：调度与实时性（交叉五类）｜R06-007｜本表 R06-007-allwinner-error-scheduling｜核验人/日期：______。

```bash
# R06-007 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 速率单调调度与实时任务模型 | 域: 调度与实时性 | 焦点: 板载 LED/按键（gpio-leds/gpio-keys）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
gpiodetect
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板载 LED/按键（gpio-leds/gpio-keys）；调试串口/SSH（监控 CPU/温度/频率） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 的复用、电平、调试口与时钟约束 | R06-007-P008 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 17 ms；超时示例 2194 ms | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / /sys/kernel/debug/sched/features（按内核版本）；示例位域 0x60，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-007-R088 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2767 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T424 |
| 保护/恢复与错误项 | 错误示例：CPU 降频/热节流导致延迟飙升（需记录温度/频率）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E636 |
| 复核命令与证据 | `gpioget -c gpiochip0 6` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回与版本 | R06-007-C988 |

- 本页核对顺序：板载 LED/按键（gpio-leds/gpio-keys） → /sys/kernel/tracing/（ftrace 事件开关，按内核配置） → CPU 降频/热节流导致延迟飙升（需记录温度/频率） → `gpioget -c gpiochip0 6`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-allwinner-error-scheduling）。
- 本页唯一编号：R06-007-allwinner-error-scheduling-9012；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）（本页 R06-007-allwinner-error-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | pthread_setschedparam() | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-007-allwinner-error-scheduling-S1-6783 |
| 快照 2（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-007-allwinner-error-scheduling-S2-8369 |
| 快照 3（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `ls /sys/class/pwm/` | R06-007-allwinner-error-scheduling-S3-6971 |
| 快照 4（调度与实时性） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-007-allwinner-error-scheduling-S4-0459 |
| 快照 5（调度与实时性） | 板载 LED/按键（gpio-leds/gpio-keys） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpiodetect` | R06-007-allwinner-error-scheduling-S5-6658 |
| 快照 6（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioinfo` | R06-007-allwinner-error-scheduling-S6-1585 |
| 快照 7（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioget -c gpiochip0 6` | R06-007-allwinner-error-scheduling-S7-3590 |
| 快照 8（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpioset -c gpiochip0 6=1` | R06-007-allwinner-error-scheduling-S8-2534 |
| 快照 9（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpiomon -c gpiochip0 6` | R06-007-allwinner-error-scheduling-S9-4442 |
| 快照 10（调度与实时性） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-007-allwinner-error-scheduling-S10-9836 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=27ms JITTER=192us LOAD=87% SWITCH=6us DL=0x86` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V764 |
| V2 | `PERIOD=42ms JITTER=73us LOAD=10% SWITCH=8us DL=0xDC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V742 |
| V3 | `PERIOD=23ms JITTER=106us LOAD=72% SWITCH=14us DL=0x68` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V918 |
| V4 | `PERIOD=6ms JITTER=68us LOAD=48% SWITCH=12us DL=0x3D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V173 |
| V5 | `PERIOD=18ms JITTER=94us LOAD=46% SWITCH=24us DL=0xCE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V744 |
| V6 | `PERIOD=44ms JITTER=72us LOAD=28% SWITCH=3us DL=0x5B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V869 |
| V7 | `PERIOD=22ms JITTER=184us LOAD=67% SWITCH=16us DL=0xC5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V389 |
| V8 | `PERIOD=34ms JITTER=173us LOAD=50% SWITCH=21us DL=0x83` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V137 |
| V9 | `PERIOD=23ms JITTER=186us LOAD=85% SWITCH=14us DL=0x2A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V518 |
| V10 | `PERIOD=36ms JITTER=171us LOAD=18% SWITCH=19us DL=0x0C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V704 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi PC/Zero 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-007-allwinner-error-scheduling）：适用 Allwinner H3（Orange Pi PC/Zero），主题「速率单调调度与实时任务模型」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-allwinner-error-008.md)
- [上一轮同类速查表 R05](./r05-allwinner-error-007.md)
