---
title: "树莓派 Zero 2 W 引脚映射速查表：isolcpus 与 nohz_full（Raspberry Pi Zero 2 W · R06-024）"
description: "树莓派 Zero 2 W 引脚映射速查表：isolcpus 与 nohz_full；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 Zero 2 W 引脚映射速查表：isolcpus 与 nohz_full（Raspberry Pi Zero 2 W · R06-024）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-024 ｜ **本页**：R06-024-rpi-pinout-scheduling

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R06-024-rpi-pinout-scheduling）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R06-024-rpi-pinout-scheduling）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-024-rpi-pinout-scheduling）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R06-024-rpi-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：isolcpus 与 nohz_full（本页 R06-024-rpi-pinout-scheduling）
- 能力口径：树莓派 Zero 2 W 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）（本页 R06-024-rpi-pinout-scheduling）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R06-024-rpi-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-024-rpi-pinout-scheduling）
- 本页编号：R06-024-rpi-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜isolcpus 与 nohz_full**：树莓派 Zero 2 W（适用 Raspberry Pi Zero 2 W）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「isolcpus 与 nohz_full」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-024-rpi-pinout-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与页首为准（本表 R06-024-rpi-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本表焦点资源 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 与 `/sys/kernel/tracing/（ftrace 事件开关，按内核设置）` 用于「isolcpus 与 nohz_full」的最小测试；树莓派 Zero 2 W 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-024-rpi-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜isolcpus 与 nohz_full**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-024-rpi-pinout-scheduling）。
4. **控制器/寄存器/接口设定顺序｜isolcpus 与 nohz_full**：/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；/sys/kernel/tracing/（ftrace 事件开关，按内核设定）；/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件复核（本篇 R06-024-rpi-pinout-scheduling）。
5. **API/命令与工具链调用｜isolcpus 与 nohz_full**：taskset -c 2 ./app（绑定 CPU2）；cyclictest -m -S -p 80 -i 200 -D 60s -h 400；代表性命令 `gpiodetect`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-024-rpi-pinout-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 电流表/USB 功率计（调频与功耗权衡）、cyclictest -m -S -p 80 -i 200 -D 60s -h 400 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-024-rpi-pinout-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-024-rpi-pinout-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6…；中断优先级与响应（中断优先级）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器…；时钟树与定时源（时钟）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 时钟：1.0 GHz（四核 A53），内核时钟源为 ARM arch_time…；看门狗与复位安全（看门狗）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-024-rpi-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-024-rpi-pinout-scheduling）。
9. **错误码与现场定位｜isolcpus 与 nohz_full**：CPU 隔离/中断亲和未设定导致抖动大；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 和 `gpioinfo` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-024-rpi-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的 Linux 调度调优顺序：核实内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 电流表/USB 功率计（调频与功耗权衡） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400（本篇 R06-024-rpi-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 Zero 2 W 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-024-rpi-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-024-rpi-pinout-scheduling；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验），并对照 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-024-rpi-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（isolcpus 与 nohz_full） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；查 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） / CPU 隔离/中断亲和未配置导致抖动大 |
| 中断/GPIO 输入引脚（isolcpus 与 nohz_full） | 物理 11/13：GPIO17/GPIO27 | 边沿触发、上下拉、去抖与中断向量/优先级；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；查 /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / CPU 降频/热节流导致延迟飙升（需记录温度/频率） |
| 时钟/晶振/定时引脚（isolcpus 与 nohz_full） | 物理 12：GPIO18（PWM0/时钟） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；查 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 |
| 供电/去耦/电平引脚（isolcpus 与 nohz_full） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；查 /sys/kernel/debug/sched/features（按内核版本） / gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） |
| 测量/心跳/逻辑分析仪测试点（isolcpus 与 nohz_full） | 调试串口/SSH（监控 CPU/温度/频率） | GPIO 翻转标记任务/中断时序，探头最短接地；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） |

## 命令 / 代码片段

```bash
# R06-024 · 树莓派 Zero 2 W · 调度与实时性 | 核验日期 2026-12-17
# 适用: Raspberry Pi Zero 2 W | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: isolcpus 与 nohz_full | 命令/接口名按实机替换，先读 --help/manual
set -u
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-024 scheduling rpi done'
```

## 使用与核验建议

阅读本表后可按 Raspberry Pi Zero 2 W 的「isolcpus 与 nohz_full」核对清单复核 电流表/USB 功率计（调频与功耗权衡） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-024-rpi-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-024 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-024-rpi-pinout-scheduling）。

## 易错点与边界条件

- CPU 隔离/中断亲和未设置导致抖动大（本篇 R06-024-rpi-pinout-scheduling 观察项）。
- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-024-rpi-pinout-scheduling 观察项）。
- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本篇 R06-024-rpi-pinout-scheduling 观察项）。
- 设置边界：电流表/USB 功率计（调频与功耗权衡） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R06-024-rpi-pinout-scheduling）。
- 版本边界：R06-024-rpi-pinout-scheduling 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-024-rpi-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-024-rpi-pinout-scheduling 迁移前先核对「isolcpus 与 nohz_full」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电流表/USB 功率计（调频与功耗权衡） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-024）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「isolcpus 与 nohz_full」在 电流表/USB 功率计（调频与功耗权衡） 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `/sys/kernel/tracing/（ftrace 事件开关，按内核设定）` 的读回值（R06-024-rpi-pinout-scheduling）。
- 任务 B：以 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 作交叉查验，对照 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 与 `电流表/USB 功率计（调频与功耗权衡）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-024 实测数据与日志（R06-024-rpi-pinout-scheduling）。
- 任务 C：构造「实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-024-rpi-pinout-scheduling）。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：调度与实时性（交叉五类）｜R06-024｜本篇 R06-024-rpi-pinout-scheduling｜核验人/日期：______。

```bash
# R06-024 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: isolcpus 与 nohz_full | 域: 调度与实时性 | 焦点: 电流表/USB 功率计（调频与功耗权衡）
pinctrl get 12
raspi-gpio get 18
vcgencmd measure_temp
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
echo 'verify R06-024 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 11/13：GPIO17/GPIO27；GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） / 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平、调试口与时钟约束 | R06-024-P945 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 18 ms；超时示例 743 ms | /sys/kernel/debug/sched/features（按内核版本） / /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；示例位域 0x42，按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 读回 | R06-024-R184 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1388 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-024-T276 |
| 保护/恢复与错误项 | 错误示例：CPU 降频/热节流导致延迟飙升（需记录温度/频率）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-024-E348 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回与版本 | R06-024-C270 |

- 本页核对顺序：物理 11/13：GPIO17/GPIO27 → /sys/kernel/debug/sched/features（按内核版本） → CPU 降频/热节流导致延迟飙升（需记录温度/频率） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-024-rpi-pinout-scheduling）。
- 本页唯一编号：R06-024-rpi-pinout-scheduling-4352；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）（本页 R06-024-rpi-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpiomon -c gpiochip0 17` | R06-024-rpi-pinout-scheduling-S1-9718 |
| 快照 2（调度与实时性） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `pinctrl get 12` | R06-024-rpi-pinout-scheduling-S2-4320 |
| 快照 3（调度与实时性） | 物理 11/13：GPIO17/GPIO27 | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `raspi-gpio get 18` | R06-024-rpi-pinout-scheduling-S3-8699 |
| 快照 4（调度与实时性） | 物理 12：GPIO18（PWM0/时钟） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `vcgencmd measure_temp` | R06-024-rpi-pinout-scheduling-S4-8559 |
| 快照 5（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-024-rpi-pinout-scheduling-S5-7124 |
| 快照 6（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpiodetect --version` | R06-024-rpi-pinout-scheduling-S6-8240 |
| 快照 7（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiodetect` | R06-024-rpi-pinout-scheduling-S7-3314 |
| 快照 8（调度与实时性） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpioinfo` | R06-024-rpi-pinout-scheduling-S8-8277 |
| 快照 9（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpioget -c gpiochip0 17` | R06-024-rpi-pinout-scheduling-S9-1165 |
| 快照 10（调度与实时性） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpiomon -c gpiochip0 17` | R06-024-rpi-pinout-scheduling-S10-3040 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=26ms JITTER=185us LOAD=40% SWITCH=20us DL=0x4E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V638 |
| V2 | `PERIOD=35ms JITTER=166us LOAD=54% SWITCH=14us DL=0x41` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V198 |
| V3 | `PERIOD=16ms JITTER=50us LOAD=48% SWITCH=20us DL=0xB4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V188 |
| V4 | `PERIOD=50ms JITTER=134us LOAD=84% SWITCH=16us DL=0x03` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V623 |
| V5 | `PERIOD=34ms JITTER=110us LOAD=80% SWITCH=1us DL=0x96` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V463 |
| V6 | `PERIOD=10ms JITTER=136us LOAD=5% SWITCH=28us DL=0x84` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V359 |
| V7 | `PERIOD=36ms JITTER=91us LOAD=62% SWITCH=7us DL=0xCD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V457 |
| V8 | `PERIOD=41ms JITTER=148us LOAD=11% SWITCH=27us DL=0x3F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V178 |
| V9 | `PERIOD=48ms JITTER=107us LOAD=31% SWITCH=25us DL=0x44` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V642 |
| V10 | `PERIOD=7ms JITTER=77us LOAD=59% SWITCH=27us DL=0xE9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-024-V624 |

## 来源与口径

- Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-024-rpi-pinout-scheduling）：适用 Raspberry Pi Zero 2 W，主题「isolcpus 与 nohz_full」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-025（同系列同表型）](./r06-rpi-pinout-025.md)
- [上一轮同类速查表 R05](./r05-rpi-pinout-024.md)
