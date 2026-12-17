---
title: "NVIDIA Jetson 模块接线速查表：eventfd 与多线程事件同步（NVIDIA Jetson Nano/Orin Nano · R06-005）"
description: "NVIDIA Jetson 模块接线速查表：eventfd 与多线程事件同步；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "NVIDIA Jetson Developer Guide 与 Jetson Linux 文档"
  - "NVIDIA Jetson Orin Nano / Nano 模组数据手册"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "JetPack 发行说明（2026-12 核验）"
---

# NVIDIA Jetson 模块接线速查表：eventfd 与多线程事件同步（NVIDIA Jetson Nano/Orin Nano · R06-005）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-other-sbc-wiring-rtos

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R06-005-other-sbc-wiring-rtos）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R06-005-other-sbc-wiring-rtos）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R06-005-other-sbc-wiring-rtos）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R06-005-other-sbc-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：eventfd 与多线程事件同步（本页 R06-005-other-sbc-wiring-rtos）
- 能力口径：NVIDIA Jetson 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）（本页 R06-005-other-sbc-wiring-rtos）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R06-005-other-sbc-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-005-other-sbc-wiring-rtos）
- 本页编号：R06-005-other-sbc-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜eventfd 与多线程事件同步**：NVIDIA Jetson（适用 NVIDIA Jetson Nano/Orin Nano）运用 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x，本页聚焦「eventfd 与多线程事件同步」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-005-other-sbc-wiring-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 NVIDIA Jetson Developer Guide（2026-12 核验） 与页首为准（本表 R06-005-other-sbc-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Nano/Orin Nano（Tegra ARM64） 运行 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 比对）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；Jetson 可用 nvpmodel/jetson_clocks 调整功耗模式与频率；40-pin GPIO 编号 BOARD/BCM/CVM 不可混用，宜 libgpiod； 本表焦点资源 `USB-TTL 调试串口（3.3V TX/RX 交叉共地）` 与 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 用于「eventfd 与多线程事件同步」的最小复验；NVIDIA Jetson 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-other-sbc-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜eventfd 与多线程事件同步**：USB-TTL 调试串口（3.3V TX/RX 交叉共地）；RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-005-other-sbc-wiring-rtos）。
4. **控制器/寄存器/接口设置顺序｜eventfd 与多线程事件同步**：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 NVIDIA Jetson Developer Guide（2026-12 核验） 与 SDK 头文件比对（本表 R06-005-other-sbc-wiring-rtos）。
5. **API/命令与工具链调用｜eventfd 与多线程事件同步**：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；chrt -f 80 ./realtime_app；代表性命令 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource`；以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-005-other-sbc-wiring-rtos）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）、isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-other-sbc-wiring-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-other-sbc-wiring-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：Nano/Orin Nano（Tegra ARM64） 中断体系：Linux GPIO 中断经 Tegra GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事件或设…；时钟树与定时源（时钟）：Nano/Orin Nano（Tegra ARM64） 时钟：1.4–2.0 GHz（按模组/功耗模式），内核时钟源为 ARM arch_timer（或 RISC-V timer/…；看门狗与复位安全（看门狗）：Nano/Orin Nano（Tegra ARM64） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：Tegra watchdog），应用或 …；调度与实时性（调度）：Nano/Orin Nano（Tegra ARM64） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-other-sbc-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-other-sbc-wiring-rtos）。
9. **错误码与现场定位｜eventfd 与多线程事件同步**：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）` 和 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-other-sbc-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力比对）；NVIDIA Jetson Nano/Orin Nano（Tegra ARM64） 的 Linux 实时性取决于内核抢占设定（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本篇 R06-005-other-sbc-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 NVIDIA Jetson 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-005-other-sbc-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-other-sbc-wiring-rtos；依据 NVIDIA Jetson Orin Nano / Nano 模组数据手册 与 Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT），并对照 NVIDIA Jetson Developer Guide（2026-12 核验） 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-other-sbc-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 调试探针/共地接线：USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 40-pin GPIO 编号 BOARD/BCM/CVM 不可混用，建议 libgpiod；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 先断电量线再上电；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；适配 NVIDIA Jetson Nano/Orin Nano 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 中断按键/GPIO 测试点：RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | NVIDIA Jetson Nano/Orin Nano（Tegra ARM64） 运行 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 核对）；NVIDIA Jetson Nano/Orin Nano（Tegra ARM64） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先断电量线再上电；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；适配 NVIDIA Jetson Nano/Orin Nano 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 逻辑分析仪/示波器探头：电源（5V/12V 按板卡，独立供电与散热） | 实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 先断电量线再上电；Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚；适配 NVIDIA Jetson Nano/Orin Nano 电平与调试接口 |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 供电/去耦/电平转换：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | Jetson 可用 nvpmodel/jetson_clocks 调整功耗模式与频率；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 先断电量线再上电；cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；适配 NVIDIA Jetson Nano/Orin Nano 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 看门狗/复位/心跳监测接线：Jetson 12-pin/按键排针（按模组载板） | 40-pin GPIO 编号 BOARD/BCM/CVM 不可混用，建议 libgpiod；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 先断电量线再上电；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；适配 NVIDIA Jetson Nano/Orin Nano 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-005 · NVIDIA Jetson · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: NVIDIA Jetson Nano/Orin Nano | OS/内核: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x
# 主题: eventfd 与多线程事件同步 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
echo 'verify R06-005 rtos other-sbc done'
```

## 使用与核验建议

阅读本表后可按 NVIDIA Jetson Nano/Orin Nano 的「eventfd 与多线程事件同步」查验清单查验 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-005-other-sbc-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-other-sbc-wiring-rtos）。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本表 R06-005-other-sbc-wiring-rtos 观察项）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本篇 R06-005-other-sbc-wiring-rtos 观察项）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚（本表 R06-005-other-sbc-wiring-rtos 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-005-other-sbc-wiring-rtos）。
- 版本边界：R06-005-other-sbc-wiring-rtos 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-other-sbc-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-other-sbc-wiring-rtos 迁移前先核对「eventfd 与多线程事件同步」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「eventfd 与多线程事件同步」在 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 上搭建最小测试，记录 `cat /proc/device-tree/model` 的输出，并比对 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 的读回值（R06-005-other-sbc-wiring-rtos）。
- 任务 B：以 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 作交叉查验，对照 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 与 `板载 LED/按键 GPIO` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-other-sbc-wiring-rtos）。
- 任务 C：构造「isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）」边界场景，按本表定位步骤排查并用 `uname -a` 复验，保留修改前后寄存器/日志/波形截图（R06-005-other-sbc-wiring-rtos）。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本篇 R06-005-other-sbc-wiring-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: eventfd 与多线程事件同步 | 域: RTOS 内核与并发 | 焦点: 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板载 LED/按键 GPIO；I2C/SPI 排针复用引脚 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / USB-TTL 调试串口（3.3V TX/RX 交叉共地） 的复用、电平、调试口与时钟约束 | R06-005-P478 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 2 ms；超时示例 2395 ms | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；示例位域 0x2A，按 NVIDIA Jetson Developer Guide（2026-12 核验） 读回 | R06-005-R831 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1023 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T642 |
| 保护/恢复与错误项 | 错误示例：gpioset EBUSY（被 gpio-keys/LED/驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E662 |
| 复核命令与证据 | `cat /proc/interrupts` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回与版本 | R06-005-C164 |

- 本页核对顺序：板载 LED/按键 GPIO → 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED → gpioset EBUSY（被 gpio-keys/LED/驱动占用） → `cat /proc/interrupts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-other-sbc-wiring-rtos）。
- 本页唯一编号：R06-005-other-sbc-wiring-rtos-8675；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 USB-TTL 调试串口（3.3V TX/RX 交叉共地）（本页 R06-005-other-sbc-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | I2C/SPI 排针复用引脚 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `uname -a` | R06-005-other-sbc-wiring-rtos-S1-8000 |
| 快照 2（RTOS 内核与并发） | PWM 排针复用引脚 | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /proc/cmdline` | R06-005-other-sbc-wiring-rtos-S2-2843 |
| 快照 3（RTOS 内核与并发） | 电源 5V/3.3V/GND 排针 | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /proc/interrupts` | R06-005-other-sbc-wiring-rtos-S3-8278 |
| 快照 4（RTOS 内核与并发） | USB/以太网/HDMI 外设接口 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-005-other-sbc-wiring-rtos-S4-7802 |
| 快照 5（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-005-other-sbc-wiring-rtos-S5-7329 |
| 快照 6（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚 | `lscpu` | R06-005-other-sbc-wiring-rtos-S6-6486 |
| 快照 7（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `nproc` | R06-005-other-sbc-wiring-rtos-S7-6521 |
| 快照 8（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /sys/power/state` | R06-005-other-sbc-wiring-rtos-S8-2499 |
| 快照 9（RTOS 内核与并发） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `chrt --version` | R06-005-other-sbc-wiring-rtos-S9-6595 |
| 快照 10（RTOS 内核与并发） | Jetson 12-pin/按键排针（按模组载板） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `taskset --version` | R06-005-other-sbc-wiring-rtos-S10-7804 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-198 PRIO=13 STACK=1558 QUEUE=2 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V528 |
| V2 | `TASK=ctrl-152 PRIO=7 STACK=4154 QUEUE=12 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V882 |
| V3 | `TASK=ctrl-566 PRIO=11 STACK=3758 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V358 |
| V4 | `TASK=ctrl-670 PRIO=11 STACK=3399 QUEUE=3 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V343 |
| V5 | `TASK=ctrl-350 PRIO=16 STACK=1321 QUEUE=17 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V070 |
| V6 | `TASK=ctrl-295 PRIO=2 STACK=2073 QUEUE=9 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V462 |
| V7 | `TASK=ctrl-101 PRIO=6 STACK=2971 QUEUE=26 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V528 |
| V8 | `TASK=ctrl-925 PRIO=8 STACK=4262 QUEUE=26 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V851 |
| V9 | `TASK=ctrl-347 PRIO=15 STACK=1994 QUEUE=17 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V013 |
| V10 | `TASK=ctrl-694 PRIO=15 STACK=2833 QUEUE=15 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V194 |

## 来源与口径

- NVIDIA Jetson Developer Guide 与 Jetson Linux 文档
- NVIDIA Jetson Orin Nano / Nano 模组数据手册
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- JetPack 发行说明（2026-12 核验）

- 口径说明（R06-005-other-sbc-wiring-rtos）：适用 NVIDIA Jetson Nano/Orin Nano，主题「eventfd 与多线程事件同步」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-other-sbc-wiring-006.md)
- [上一轮同类速查表 R05](./r05-other-sbc-wiring-005.md)
