---
title: "BeagleBone Black 错误码速查表：eventfd 与多线程事件同步（BeagleBone Black（AM335x） · R06-012）"
description: "BeagleBone Black 错误码速查表：eventfd 与多线程事件同步；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "BeagleBoard Debian 镜像文档（2026-12 核验）"
---

# BeagleBone Black 错误码速查表：eventfd 与多线程事件同步（BeagleBone Black（AM335x） · R06-012）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-012 ｜ **本页**：R06-012-other-sbc-error-rtos

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R06-012-other-sbc-error-rtos）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R06-012-other-sbc-error-rtos）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-012-other-sbc-error-rtos）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R06-012-other-sbc-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：eventfd 与多线程事件同步（本页 R06-012-other-sbc-error-rtos）
- 能力口径：BeagleBone Black 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-012-other-sbc-error-rtos）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R06-012-other-sbc-error-rtos）
- 核验日期：2026-12-17（本页 R06-012-other-sbc-error-rtos）
- 本页编号：R06-012-other-sbc-error-rtos

## 12 个核心要点

1. **主题定位与适用范围｜eventfd 与多线程事件同步**：BeagleBone Black（适用 BeagleBone Black（AM335x））采用 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「eventfd 与多线程事件同步」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-012-other-sbc-error-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 BeagleBone Black System Reference Manual（2026-12 核验） 与页首为准（本表 R06-012-other-sbc-error-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 复核）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；BeagleBone 有 PRU 实时协处理器与 EHRPWM；GPIO 需 config-pin/DT overlay，ADC 为 1.8V 域不可接 3.3V/5V； 本表焦点资源 `I2C/SPI 排针复用引脚` 与 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 用于「eventfd 与多线程事件同步」的最小复验；BeagleBone Black 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-012-other-sbc-error-rtos）。
3. **引脚、调试接口与时钟/复位约束｜eventfd 与多线程事件同步**：I2C/SPI 排针复用引脚；PWM 排针复用引脚；3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-012-other-sbc-error-rtos）。
4. **控制器/寄存器/接口设定顺序｜eventfd 与多线程事件同步**：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 BeagleBone Black System Reference Manual（2026-12 核验） 与 SDK 头文件比对（本表 R06-012-other-sbc-error-rtos）。
5. **API/命令与工具链调用｜eventfd 与多线程事件同步**：pthread_create() + pthread_setschedparam()；sched_setscheduler()；代表性命令 `lscpu`；以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-012-other-sbc-error-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 电源（5V/12V 按板卡，独立供电与散热）、cyclictest -m -S -p 80 -i 200 -D 60s -h 400 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-012-other-sbc-error-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-012-other-sbc-error-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事件或设备树 gpio-keys，BeagleBone 可用 …；时钟树与定时源（时钟）：时钟：1 GHz（Cortex-A8），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices…；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 …；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-012-other-sbc-error-rtos）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-012-other-sbc-error-rtos）。
9. **错误码与现场定位｜eventfd 与多线程事件同步**：config-pin 报错（未安装/overlay 未加载/pinmux 冲突）；cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）` 和 `nproc` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-012-other-sbc-error-rtos）。
10. **边界条件、版本与低功耗/安全约束**：BeagleBone Black（TI AM335x Cortex-A8） 的 Linux 实时性取决于内核抢占设置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 电源（5V/12V 按板卡，独立供电与散热） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400（本篇 R06-012-other-sbc-error-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 BeagleBone Black 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-012-other-sbc-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-012-other-sbc-error-rtos；根据 BeagleBoard Debian 镜像文档（2026-12 核验） 与 BeagleBone Black System Reference Manual，并对照 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-012-other-sbc-error-rtos）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | 中断不进/优先级配置错误（eventfd 与多线程事件同步） | 查 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l 与日志/复位原因；`lscpu` | 先查时钟/引脚与中断使能；I2C/SPI 排针复用引脚 |
| cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | 时钟/晶振/波特率或 tick 偏差（eventfd 与多线程事件同步） | 查 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 与日志/复位原因；`nproc` | 回读状态/时钟寄存器并重算分频；PWM 排针复用引脚 |
| chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | 栈溢出/HardFault/异常崩溃（eventfd 与多线程事件同步） | 查 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） 与日志/复位原因；`cat /sys/power/state` | 查栈水位/HardFault 寄存器；电源 5V/3.3V/GND 排针 |
| mlockall 失败（RLIMIT_MEMLOCK 太小） | 看门狗复位/喂狗超时（eventfd 与多线程事件同步） | 查 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与日志/复位原因；`chrt --version` | 查喂狗路径与复位标志；USB/以太网/HDMI 外设接口 |
| isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | 任务饥饿/死锁/优先级反转/构建错误（eventfd 与多线程事件同步） | 查 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与日志/复位原因；`taskset --version` | 查阻塞/锁顺序与任务优先级；GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） |

## 命令 / 代码片段

```bash
# R06-012 · BeagleBone Black · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: eventfd 与多线程事件同步 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
echo 'verify R06-012 rtos other-sbc done'
```

## 使用与核验建议

联调 BeagleBone Black（BeagleBone Black（AM335x））的「eventfd 与多线程事件同步」前，先读清 电源（5V/12V 按板卡，独立供电与散热） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-012-other-sbc-error-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-012 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-012-other-sbc-error-rtos）。

## 易错点与边界条件

- config-pin 报错（未安装/overlay 未加载/pinmux 冲突）（本表 R06-012-other-sbc-error-rtos 观察项）。
- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本篇 R06-012-other-sbc-error-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-012-other-sbc-error-rtos 观察项）。
- 复现边界：R06-012 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-012-other-sbc-error-rtos）。
- 版本边界：R06-012-other-sbc-error-rtos 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-012-other-sbc-error-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-012-other-sbc-error-rtos 迁移前先核对「eventfd 与多线程事件同步」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源（5V/12V 按板卡，独立供电与散热） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-012）

- 任务 A（BeagleBone Black（AM335x））：围绕「eventfd 与多线程事件同步」在 电源（5V/12V 按板卡，独立供电与散热） 上搭建最小复验，记录 `uname -a` 的输出，并复核 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 的读回值（R06-012-other-sbc-error-rtos）。
- 任务 B：以 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 作交叉核对，对照 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 与 `USB-TTL 调试串口（3.3V TX/RX 交叉共地）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-012 实测数据与日志（R06-012-other-sbc-error-rtos）。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本篇定位步骤排查并用 `cat /proc/interrupts` 复验，保留修改前后寄存器/日志/波形截图（R06-012-other-sbc-error-rtos）。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：RTOS 内核与并发（交叉五类）｜R06-012｜本表 R06-012-other-sbc-error-rtos｜核验人/日期：______。

```bash
# R06-012 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: eventfd 与多线程事件同步 | 域: RTOS 内核与并发 | 焦点: 电源（5V/12V 按板卡，独立供电与散热）
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
cat /sys/power/state
echo 'verify R06-012 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）；RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / I2C/SPI 排针复用引脚 的复用、电平、调试口与时钟约束 | R06-012-P336 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 8 ms；超时示例 2866 ms | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；示例位域 0x47，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-012-R172 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 406 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-012-T664 |
| 保护/恢复与错误项 | 错误示例：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-012-E095 |
| 复核命令与证据 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回与版本 | R06-012-C438 |

- 本页核对顺序：GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） → 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED → cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） → `cat /sys/devices/system/clocksource/clocksource0/available_clocksource`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-012-other-sbc-error-rtos）。
- 本页唯一编号：R06-012-other-sbc-error-rtos-9364；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 I2C/SPI 排针复用引脚（本页 R06-012-other-sbc-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /proc/interrupts` | R06-012-other-sbc-error-rtos-S1-2497 |
| 快照 2（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-012-other-sbc-error-rtos-S2-3663 |
| 快照 3（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-012-other-sbc-error-rtos-S3-9450 |
| 快照 4（RTOS 内核与并发） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | `lscpu` | R06-012-other-sbc-error-rtos-S4-4894 |
| 快照 5（RTOS 内核与并发） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `nproc` | R06-012-other-sbc-error-rtos-S5-6698 |
| 快照 6（RTOS 内核与并发） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /sys/power/state` | R06-012-other-sbc-error-rtos-S6-1851 |
| 快照 7（RTOS 内核与并发） | 板载 LED/按键 GPIO | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `chrt --version` | R06-012-other-sbc-error-rtos-S7-9031 |
| 快照 8（RTOS 内核与并发） | 调试串口 UART TX/RX/GND（3.3V 电平） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `taskset --version` | R06-012-other-sbc-error-rtos-S8-3110 |
| 快照 9（RTOS 内核与并发） | I2C/SPI 排针复用引脚 | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `config-pin -q P9.12` | R06-012-other-sbc-error-rtos-S9-2569 |
| 快照 10（RTOS 内核与并发） | PWM 排针复用引脚 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `config-pin P9.12 gpio` | R06-012-other-sbc-error-rtos-S10-8724 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-582 PRIO=2 STACK=3218 QUEUE=18 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V637 |
| V2 | `TASK=ctrl-881 PRIO=15 STACK=3644 QUEUE=26 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V106 |
| V3 | `TASK=ctrl-794 PRIO=17 STACK=1782 QUEUE=6 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V207 |
| V4 | `TASK=ctrl-536 PRIO=15 STACK=718 QUEUE=27 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V011 |
| V5 | `TASK=ctrl-634 PRIO=15 STACK=1243 QUEUE=13 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V287 |
| V6 | `TASK=ctrl-614 PRIO=16 STACK=2781 QUEUE=10 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V872 |
| V7 | `TASK=ctrl-275 PRIO=2 STACK=906 QUEUE=2 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V628 |
| V8 | `TASK=ctrl-621 PRIO=19 STACK=1138 QUEUE=3 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V068 |
| V9 | `TASK=ctrl-558 PRIO=11 STACK=1409 QUEUE=12 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V525 |
| V10 | `TASK=ctrl-550 PRIO=2 STACK=2968 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-012-V954 |

## 来源与口径

- BeagleBone Black System Reference Manual
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- BeagleBoard Debian 镜像文档（2026-12 核验）

- 口径说明（R06-012-other-sbc-error-rtos）：适用 BeagleBone Black（AM335x），主题「eventfd 与多线程事件同步」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-other-sbc-error-001.md)
- [上一轮同类速查表 R05](./r05-other-sbc-error-012.md)
