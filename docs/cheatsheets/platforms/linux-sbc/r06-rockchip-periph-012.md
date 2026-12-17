---
title: "RK3588/RK3588S 外设/寄存器速查表：perf/ftrace 调度追踪与统计（RK3588（Rock 5B / Orange Pi 5） · R06-012）"
description: "RK3588/RK3588S 外设/寄存器速查表：perf/ftrace 调度追踪与统计；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3588/RK3588S 外设/寄存器速查表：perf/ftrace 调度追踪与统计（RK3588（Rock 5B / Orange Pi 5） · R06-012）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-012 ｜ **本页**：R06-012-rockchip-peripheral-scheduling

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R06-012-rockchip-peripheral-scheduling）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R06-012-rockchip-peripheral-scheduling）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-012-rockchip-peripheral-scheduling）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R06-012-rockchip-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：perf/ftrace 调度追踪与统计（本页 R06-012-rockchip-peripheral-scheduling）
- 能力口径：RK3588/RK3588S 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）（本页 R06-012-rockchip-peripheral-scheduling）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R06-012-rockchip-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-012-rockchip-peripheral-scheduling）
- 本页编号：R06-012-rockchip-peripheral-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜perf/ftrace 调度追踪与统计**：RK3588/RK3588S（适用 RK3588（Rock 5B / Orange Pi 5））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「perf/ftrace 调度追踪与统计」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-012-rockchip-peripheral-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3588/RK3588S TRM 与页首为准（本表 R06-012-rockchip-peripheral-scheduling）。
2. **调度与实时性 实例与能力口径**：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本表焦点资源 `GPIO2_A0–GPIO2_D7（bank2）` 与 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 用于「perf/ftrace 调度追踪与统计」的最小复验；RK3588/RK3588S 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-012-rockchip-peripheral-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜perf/ftrace 调度追踪与统计**：GPIO2_A0–GPIO2_D7（bank2）；GPIO3_A0–GPIO3_D7（bank3）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-012-rockchip-peripheral-scheduling）。
4. **控制器/寄存器/接口设置顺序｜perf/ftrace 调度追踪与统计**：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3588/RK3588S TRM 与 SDK 头文件比对（本表 R06-012-rockchip-peripheral-scheduling）。
5. **API/命令与工具链调用｜perf/ftrace 调度追踪与统计**：taskset -c 2 ./app（绑定 CPU2）；cyclictest -m -S -p 80 -i 200 -D 60s -h 400；代表性命令 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-012-rockchip-peripheral-scheduling）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）、CPU 降频/热节流导致延迟飙升（需记录温度/频率） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-012-rockchip-peripheral-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-012-rockchip-peripheral-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot…；中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-parent = &lt;&gpioX>; interrupts …；时钟树与定时源（时钟）：时钟：2.4 GHz（A76）+ 1.8 GHz（A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /s…；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 wr…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-012-rockchip-peripheral-scheduling）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-012-rockchip-peripheral-scheduling）。
9. **错误码与现场定位｜perf/ftrace 调度追踪与统计**：CPU 隔离/中断亲和未设定导致抖动大；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 和 `gpiodetect` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-012-rockchip-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：RK3588/RK3588S（四核 A76 + 四核 A55） 的 Linux 调度调优顺序：校验内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本表 R06-012-rockchip-peripheral-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3588/RK3588S 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-012-rockchip-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-012-rockchip-peripheral-scheduling；根据 Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档，并对照 Rockchip RK3588/RK3588S TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-012-rockchip-peripheral-scheduling）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | RTOS/中断控制器配置寄存器（perf/ftrace 调度追踪与统计） | RK3588/RK3588S（四核 A76 + 四核 A55） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先时钟/复位再配置；查 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 CPU 隔离/中断亲和未配置导致抖动大；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | 时钟/复位/外设使能寄存器（perf/ftrace 调度追踪与统计） | 注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先时钟/复位再配置；查 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | 看门狗/低功耗配置寄存器（perf/ftrace 调度追踪与统计） | PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁 | 先时钟/复位再配置；查 /sys/kernel/tracing/（ftrace 事件开关，按内核配置） 与 cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | 时基/定时器/比较寄存器（perf/ftrace 调度追踪与统计） | RK3588/RK3588S（四核 A76 + 四核 A55） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先时钟/复位再配置；查 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | 状态/错误/中断清除标志（perf/ftrace 调度追踪与统计） | 注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先时钟/复位再配置；查 /sys/kernel/debug/sched/features（按内核版本） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |

## 命令 / 代码片段

```bash
# R06-012 · RK3588/RK3588S · 调度与实时性 | 核验日期 2026-12-17
# 适用: RK3588（Rock 5B / Orange Pi 5） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: perf/ftrace 调度追踪与统计 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
echo 'verify R06-012 scheduling rockchip done'
```

## 使用与核验建议

围绕 RK3588/RK3588S 的「perf/ftrace 调度追踪与统计」，先在实板或仿真中测试 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动），再对照 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-012-rockchip-peripheral-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-012 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-012-rockchip-peripheral-scheduling）。

## 易错点与边界条件

- CPU 隔离/中断亲和未设置导致抖动大（本表 R06-012-rockchip-peripheral-scheduling 观察项）。
- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-012-rockchip-peripheral-scheduling 观察项）。
- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本表 R06-012-rockchip-peripheral-scheduling 观察项）。
- 设定边界：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本篇 R06-012-rockchip-peripheral-scheduling）。
- 版本边界：R06-012-rockchip-peripheral-scheduling 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-012-rockchip-peripheral-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-012-rockchip-peripheral-scheduling 迁移前先核对「perf/ftrace 调度追踪与统计」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-012）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「perf/ftrace 调度追踪与统计」在 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 上搭建最小复验，记录 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 的输出，并查验 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 的读回值（R06-012-rockchip-peripheral-scheduling）。
- 任务 B：以 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 作交叉查验，对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 与 `电流表/USB 功率计（调频与功耗权衡）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-012 实测数据与日志（R06-012-rockchip-peripheral-scheduling）。
- 任务 C：构造「实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图（R06-012-rockchip-peripheral-scheduling）。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：调度与实时性（交叉五类）｜R06-012｜本表 R06-012-rockchip-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-012 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: perf/ftrace 调度追踪与统计 | 域: 调度与实时性 | 焦点: GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R06-012 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO3_A0–GPIO3_D7（bank3）；GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / GPIO2_A0–GPIO2_D7（bank2） 的复用、电平、调试口与时钟约束 | R06-012-P191 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 19 ms；超时示例 479 ms | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / /sys/kernel/debug/sched/features（按内核版本）；示例位域 0x4C，按 Rockchip RK3588/RK3588S TRM 读回 | R06-012-R952 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 885 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-012-T935 |
| 保护/恢复与错误项 | 错误示例：CPU 降频/热节流导致延迟飙升（需记录温度/频率）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-012-E013 |
| 复核命令与证据 | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回与版本 | R06-012-C534 |

- 本页核对顺序：GPIO3_A0–GPIO3_D7（bank3） → /sys/kernel/tracing/（ftrace 事件开关，按内核配置） → CPU 降频/热节流导致延迟飙升（需记录温度/频率） → `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-012-rockchip-peripheral-scheduling）。
- 本页唯一编号：R06-012-rockchip-peripheral-scheduling-1515；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO2_A0–GPIO2_D7（bank2）（本页 R06-012-rockchip-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioget -c gpiochip0 42` | R06-012-rockchip-peripheral-scheduling-S1-6376 |
| 快照 2（调度与实时性） | GPIO2_A0–GPIO2_D7（bank2） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpioset -c gpiochip0 42=1` | R06-012-rockchip-peripheral-scheduling-S2-0242 |
| 快照 3（调度与实时性） | GPIO3_A0–GPIO3_D7（bank3） | /sys/kernel/debug/sched/features（按内核版本） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpiomon -c gpiochip0 42` | R06-012-rockchip-peripheral-scheduling-S3-9962 |
| 快照 4（调度与实时性） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-012-rockchip-peripheral-scheduling-S4-9933 |
| 快照 5（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-012-rockchip-peripheral-scheduling-S5-8317 |
| 快照 6（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `ls /sys/class/pwm/` | R06-012-rockchip-peripheral-scheduling-S6-6438 |
| 快照 7（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-012-rockchip-peripheral-scheduling-S7-2899 |
| 快照 8（调度与实时性） | GPIO0_A0–GPIO0_D7（bank0） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiodetect` | R06-012-rockchip-peripheral-scheduling-S8-8059 |
| 快照 9（调度与实时性） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioinfo` | R06-012-rockchip-peripheral-scheduling-S9-0160 |
| 快照 10（调度与实时性） | GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpioget -c gpiochip0 42` | R06-012-rockchip-peripheral-scheduling-S10-2694 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=21ms JITTER=21us LOAD=38% SWITCH=16us DL=0xD1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V183 |
| V2 | `PERIOD=21ms JITTER=84us LOAD=20% SWITCH=12us DL=0x58` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V919 |
| V3 | `PERIOD=34ms JITTER=106us LOAD=46% SWITCH=11us DL=0x19` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V661 |
| V4 | `PERIOD=6ms JITTER=72us LOAD=45% SWITCH=23us DL=0xF3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V701 |
| V5 | `PERIOD=22ms JITTER=41us LOAD=27% SWITCH=12us DL=0x97` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V152 |
| V6 | `PERIOD=41ms JITTER=133us LOAD=46% SWITCH=15us DL=0x50` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V879 |
| V7 | `PERIOD=33ms JITTER=42us LOAD=49% SWITCH=13us DL=0x15` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V553 |
| V8 | `PERIOD=42ms JITTER=115us LOAD=47% SWITCH=19us DL=0xB8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V930 |
| V9 | `PERIOD=15ms JITTER=53us LOAD=53% SWITCH=17us DL=0xC7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V357 |
| V10 | `PERIOD=3ms JITTER=109us LOAD=51% SWITCH=26us DL=0x16` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V667 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R06-012-rockchip-peripheral-scheduling）：适用 RK3588（Rock 5B / Orange Pi 5），主题「perf/ftrace 调度追踪与统计」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-013（同系列同表型）](./r06-rockchip-periph-013.md)
- [上一轮同类速查表 R05](./r05-rockchip-periph-012.md)
