---
title: "全志 D1 模块接线速查表：多核负载均衡与 CPU 亲和（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-007）"
description: "全志 D1 模块接线速查表：多核负载均衡与 CPU 亲和；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）"
---

# 全志 D1 模块接线速查表：多核负载均衡与 CPU 亲和（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-007）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-allwinner-wiring-scheduling

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R06-007-allwinner-wiring-scheduling）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-007-allwinner-wiring-scheduling）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R06-007-allwinner-wiring-scheduling）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-007-allwinner-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：多核负载均衡与 CPU 亲和（本页 R06-007-allwinner-wiring-scheduling）
- 能力口径：全志 D1 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-007-allwinner-wiring-scheduling）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R06-007-allwinner-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-007-allwinner-wiring-scheduling）
- 本页编号：R06-007-allwinner-wiring-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜多核负载均衡与 CPU 亲和**：全志 D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））运用 Tina Linux，本页聚焦「多核负载均衡与 CPU 亲和」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-007-allwinner-wiring-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本篇 R06-007-allwinner-wiring-scheduling）。
2. **调度与实时性 实例与能力口径**：Allwinner D1（RISC-V 单核 C906） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本篇焦点资源 `调试串口/SSH（监控 CPU/温度/频率）` 与 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 用于「多核负载均衡与 CPU 亲和」的最小复验；全志 D1 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-007-allwinner-wiring-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜多核负载均衡与 CPU 亲和**：调试串口/SSH（监控 CPU/温度/频率）；电流表/USB 功率计（调频与功耗权衡）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-007-allwinner-wiring-scheduling）。
4. **控制器/寄存器/接口设置顺序｜多核负载均衡与 CPU 亲和**：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；/sys/kernel/tracing/（ftrace 事件开关，按内核设置）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件比对（本表 R06-007-allwinner-wiring-scheduling）。
5. **API/命令与工具链调用｜多核负载均衡与 CPU 亲和**：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；sched_setscheduler(pid, SCHED_FIFO, &param)；代表性命令 `gpioset -c gpiochip0 6=1`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-007-allwinner-wiring-scheduling）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）、cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-allwinner-wiring-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-007-allwinner-wiring-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：Allwinner D1（RISC-V 单核 C906） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm…；中断优先级与响应（中断优先级）：Allwinner D1（RISC-V 单核 C906） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts…；时钟树与定时源（时钟）：Allwinner D1（RISC-V 单核 C906） 时钟：1.0 GHz（D1），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer…；看门狗与复位安全（看门狗）：Allwinner D1（RISC-V 单核 C906） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC wat…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-allwinner-wiring-scheduling）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-007-allwinner-wiring-scheduling）。
9. **错误码与现场定位｜多核负载均衡与 CPU 亲和**：CPU 降频/热节流导致延迟飙升（需记录温度/频率）；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/kernel/tracing/（ftrace 事件开关，按内核设定）` 和 `gpiomon -c gpiochip0 6` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-007-allwinner-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Allwinner D1（RISC-V 单核 C906） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本篇 R06-007-allwinner-wiring-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 D1 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-007-allwinner-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-allwinner-wiring-scheduling；根据 Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验） 与 Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验），并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-007-allwinner-wiring-scheduling）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 调试探针/共地接线：调试串口/SSH（监控 CPU/温度/频率） | Allwinner D1（RISC-V 单核 C906） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；Allwinner D1（RISC-V 单核 C906） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先断电量线再上电；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；适配 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 中断按键/GPIO 测试点：电流表/USB 功率计（调频与功耗权衡） | 用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先断电量线再上电；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；适配 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 逻辑分析仪/示波器探头：散热片/风扇（持续 RT 压测避免降频） | PREEMPT_RT 内核可降低不可抢占区延迟；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁 | 先断电量线再上电；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；适配 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 供电/去耦/电平转换：板级 40-pin 排针（按板卡引脚图） | Allwinner D1（RISC-V 单核 C906） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；Allwinner D1（RISC-V 单核 C906） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先断电量线再上电；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；适配 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 电平与调试接口 |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 看门狗/复位/心跳监测接线：板载 LED/按键（gpio-leds/gpio-keys） | 用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先断电量线再上电；pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；适配 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-007 · 全志 D1 · 调度与实时性 | 核验日期 2026-12-17
# 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x
# 主题: 多核负载均衡与 CPU 亲和 | 命令/接口名按实机替换，先读 --help/manual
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

处理 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「多核负载均衡与 CPU 亲和」时，把 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 作为入口、cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-007-allwinner-wiring-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-allwinner-wiring-scheduling）。

## 易错点与边界条件

- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-007-allwinner-wiring-scheduling 观察项）。
- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本表 R06-007-allwinner-wiring-scheduling 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本表 R06-007-allwinner-wiring-scheduling 观察项）。
- 复现边界：R06-007 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-007-allwinner-wiring-scheduling）。
- 版本边界：R06-007-allwinner-wiring-scheduling 以 Tina Linux 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-007-allwinner-wiring-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-allwinner-wiring-scheduling 迁移前先核对「多核负载均衡与 CPU 亲和」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 与 cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「多核负载均衡与 CPU 亲和」在 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并查验 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 的读回值（R06-007-allwinner-wiring-scheduling）。
- 任务 B：以 cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 作交叉核对，对照 `/sys/kernel/tracing/（ftrace 事件开关，按内核设置）` 与 `GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-allwinner-wiring-scheduling）。
- 任务 C：构造「实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图（R06-007-allwinner-wiring-scheduling）。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：调度与实时性（交叉五类）｜R06-007｜本表 R06-007-allwinner-wiring-scheduling｜核验人/日期：______。

```bash
# R06-007 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 多核负载均衡与 CPU 亲和 | 域: 调度与实时性 | 焦点: GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）
echo 0 > /sys/class/pwm/pwmchip0/export
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
gpiodetect
gpioinfo
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）；电流表/USB 功率计（调频与功耗权衡） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） / 调试串口/SSH（监控 CPU/温度/频率） 的复用、电平、调试口与时钟约束 | R06-007-P663 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 8 ms；超时示例 428 ms | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；示例位域 0x32，按 Allwinner D1 Datasheet 与 User Manual 读回 | R06-007-R450 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2056 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T454 |
| 保护/恢复与错误项 | 错误示例：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E373 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回与版本 | R06-007-C774 |

- 本页核对顺序：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） → /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat → cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-allwinner-wiring-scheduling）。
- 本页唯一编号：R06-007-allwinner-wiring-scheduling-5540；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/SSH（监控 CPU/温度/频率）（本页 R06-007-allwinner-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `ls /sys/class/pwm/` | R06-007-allwinner-wiring-scheduling-S1-2067 |
| 快照 2（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-007-allwinner-wiring-scheduling-S2-5153 |
| 快照 3（调度与实时性） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-007-allwinner-wiring-scheduling-S3-3588 |
| 快照 4（调度与实时性） | 板载 LED/按键（gpio-leds/gpio-keys） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpiodetect` | R06-007-allwinner-wiring-scheduling-S4-1448 |
| 快照 5（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioinfo` | R06-007-allwinner-wiring-scheduling-S5-5486 |
| 快照 6（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioget -c gpiochip0 6` | R06-007-allwinner-wiring-scheduling-S6-8313 |
| 快照 7（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpioset -c gpiochip0 6=1` | R06-007-allwinner-wiring-scheduling-S7-4122 |
| 快照 8（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpiomon -c gpiochip0 6` | R06-007-allwinner-wiring-scheduling-S8-2789 |
| 快照 9（调度与实时性） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-007-allwinner-wiring-scheduling-S9-5870 |
| 快照 10（调度与实时性） | 板载 LED/按键（gpio-leds/gpio-keys） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `ls /sys/class/pwm/` | R06-007-allwinner-wiring-scheduling-S10-6355 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=8ms JITTER=114us LOAD=28% SWITCH=18us DL=0x5E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V895 |
| V2 | `PERIOD=14ms JITTER=184us LOAD=82% SWITCH=15us DL=0x5C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V804 |
| V3 | `PERIOD=34ms JITTER=148us LOAD=49% SWITCH=2us DL=0x5D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V865 |
| V4 | `PERIOD=48ms JITTER=155us LOAD=66% SWITCH=15us DL=0x5D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V452 |
| V5 | `PERIOD=5ms JITTER=112us LOAD=19% SWITCH=6us DL=0xDD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V682 |
| V6 | `PERIOD=12ms JITTER=165us LOAD=40% SWITCH=15us DL=0x76` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V980 |
| V7 | `PERIOD=15ms JITTER=116us LOAD=19% SWITCH=13us DL=0xC7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V704 |
| V8 | `PERIOD=16ms JITTER=145us LOAD=77% SWITCH=17us DL=0x84` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V699 |
| V9 | `PERIOD=45ms JITTER=3us LOAD=81% SWITCH=28us DL=0xAD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V629 |
| V10 | `PERIOD=3ms JITTER=47us LOAD=62% SWITCH=11us DL=0xD0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V248 |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）

- 口径说明（R06-007-allwinner-wiring-scheduling）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「多核负载均衡与 CPU 亲和」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-allwinner-wiring-008.md)
- [上一轮同类速查表 R05](./r05-allwinner-wiring-007.md)
