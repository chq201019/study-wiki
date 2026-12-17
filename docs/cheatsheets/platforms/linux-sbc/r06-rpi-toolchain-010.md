---
title: "树莓派 3B+ 工具链命令速查表：多核 CPU 亲和与 isolcpus（Raspberry Pi 3B+ · R06-010）"
description: "树莓派 3B+ 工具链命令速查表：多核 CPU 亲和与 isolcpus；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 3B+ 工具链命令速查表：多核 CPU 亲和与 isolcpus（Raspberry Pi 3B+ · R06-010）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-rpi-toolchain-rtos

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R06-010-rpi-toolchain-rtos）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R06-010-rpi-toolchain-rtos）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-010-rpi-toolchain-rtos）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R06-010-rpi-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：多核 CPU 亲和与 isolcpus（本页 R06-010-rpi-toolchain-rtos）
- 能力口径：树莓派 3B+ 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A53）（本页 R06-010-rpi-toolchain-rtos）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R06-010-rpi-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-010-rpi-toolchain-rtos）
- 本页编号：R06-010-rpi-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜多核 CPU 亲和与 isolcpus**：树莓派 3B+（适用 Raspberry Pi 3B+）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「多核 CPU 亲和与 isolcpus」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-010-rpi-toolchain-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与页首为准（本表 R06-010-rpi-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Raspberry Pi 3B+（BCM2837 四核 A53） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 复核）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；Pi 3B+ 为 BCM2837 四核 A53，资源较四核高主频板卡紧张；PREEMPT_RT 内核与 cyclictest 结果需按实际内核/负载记录； 本表焦点资源 `USB-TTL 调试串口（3.3V TX/RX 交叉共地）` 与 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 用于「多核 CPU 亲和与 isolcpus」的最小测试；树莓派 3B+ 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-010-rpi-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜多核 CPU 亲和与 isolcpus**：USB-TTL 调试串口（3.3V TX/RX 交叉共地）；RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-010-rpi-toolchain-rtos）。
4. **控制器/寄存器/接口设置顺序｜多核 CPU 亲和与 isolcpus**：调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件查验（本篇 R06-010-rpi-toolchain-rtos）。
5. **API/命令与工具链调用｜多核 CPU 亲和与 isolcpus**：taskset / sched_setaffinity()；cyclictest -m -S -p 80 -i 200 -D 60s -h 400；代表性命令 `cat /proc/interrupts`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-010-rpi-toolchain-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）、mlockall 失败（RLIMIT_MEMLOCK 太小） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-rpi-toolchain-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-010-rpi-toolchain-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：Raspberry Pi 3B+（BCM2837 四核 A53） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC，用户态用 libgp…；时钟树与定时源（时钟）：Raspberry Pi 3B+（BCM2837 四核 A53） 时钟：1.2 GHz（四核 A53），内核时钟源为 ARM arch_timer（或 RISC-V timer/S…；看门狗与复位安全（看门狗）：Raspberry Pi 3B+（BCM2837 四核 A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt 或板型…；调度与实时性（调度）：Raspberry Pi 3B+（BCM2837 四核 A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-010-rpi-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-010-rpi-toolchain-rtos）。
9. **错误码与现场定位｜多核 CPU 亲和与 isolcpus**：mlockall 失败（RLIMIT_MEMLOCK 太小）；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 和 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-010-rpi-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 与 mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-010-rpi-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 3B+ 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-010-rpi-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-010-rpi-toolchain-rtos；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验），并对照 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-010-rpi-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（多核 CPU 亲和与 isolcpus） | `cat /proc/interrupts` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-010 焦点: USB-TTL 调试串口（3.3V TX/RX 交叉共地）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（多核 CPU 亲和与 isolcpus） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-010 焦点: RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（多核 CPU 亲和与 isolcpus） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-010 焦点: 电源（5V/12V 按板卡，独立供电与散热）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（多核 CPU 亲和与 isolcpus） | `lscpu` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-010 焦点: 物理 1/17：3.3V；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（多核 CPU 亲和与 isolcpus） | `nproc` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-010 焦点: 物理 2/4：5V；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-010 · 树莓派 3B+ · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 多核 CPU 亲和与 isolcpus | 适用: Raspberry Pi 3B+
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
cat /sys/power/state
echo 'verify R06-010 rtos rpi done'
```

## 使用与核验建议

处理 树莓派 3B+（Raspberry Pi 3B+）的「多核 CPU 亲和与 isolcpus」时，把 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 作为入口、mlockall 失败（RLIMIT_MEMLOCK 太小） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-010-rpi-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-rpi-toolchain-rtos）。

## 易错点与边界条件

- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-010-rpi-toolchain-rtos 观察项）。
- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本表 R06-010-rpi-toolchain-rtos 观察项）。
- RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）（本篇 R06-010-rpi-toolchain-rtos 观察项）。
- 设定边界：GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 与 mlockall 失败（RLIMIT_MEMLOCK 太小） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R06-010-rpi-toolchain-rtos）。
- 版本边界：R06-010-rpi-toolchain-rtos 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-rpi-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-rpi-toolchain-rtos 迁移前先核对「多核 CPU 亲和与 isolcpus」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 与 mlockall 失败（RLIMIT_MEMLOCK 太小）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（Raspberry Pi 3B+）：围绕「多核 CPU 亲和与 isolcpus」在 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 上搭建最小测试，记录 `cat /boot/firmware/config.txt / tail -30` 的输出，并比对 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 的读回值（R06-010-rpi-toolchain-rtos）。
- 任务 B：以 mlockall 失败（RLIMIT_MEMLOCK 太小） 作交叉排查，对照 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-rpi-toolchain-rtos）。
- 任务 C：构造「cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-010-rpi-toolchain-rtos）。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：RTOS 内核与并发（交叉五类）｜R06-010｜本篇 R06-010-rpi-toolchain-rtos｜核验人/日期：______。

```bash
# R06-010 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 多核 CPU 亲和与 isolcpus | 域: RTOS 内核与并发 | 焦点: GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
raspi-gpio get 18
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 2/4：5V；物理 7：GPIO4（1-Wire/普通 IO） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / USB-TTL 调试串口（3.3V TX/RX 交叉共地） 的复用、电平、调试口与时钟约束 | R06-010-P836 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 4 ms；超时示例 1688 ms | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；示例位域 0x68，按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 读回 | R06-010-R244 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2239 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T544 |
| 保护/恢复与错误项 | 错误示例：isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E418 |
| 复核命令与证据 | `chrt --version` | Raspberry Pi 3B+；保留日志/波形/寄存器读回与版本 | R06-010-C046 |

- 本页核对顺序：物理 2/4：5V → 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） → isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） → `chrt --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-rpi-toolchain-rtos）。
- 本页唯一编号：R06-010-rpi-toolchain-rtos-5814；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 USB-TTL 调试串口（3.3V TX/RX 交叉共地）（本页 R06-010-rpi-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `dtoverlay -l` | R06-010-rpi-toolchain-rtos-S1-4652 |
| 快照 2（RTOS 内核与并发） | 物理 7：GPIO4（1-Wire/普通 IO） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `uname -a` | R06-010-rpi-toolchain-rtos-S2-3225 |
| 快照 3（RTOS 内核与并发） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /proc/cmdline` | R06-010-rpi-toolchain-rtos-S3-9448 |
| 快照 4（RTOS 内核与并发） | 物理 11/13：GPIO17/GPIO27 | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /proc/interrupts` | R06-010-rpi-toolchain-rtos-S4-0610 |
| 快照 5（RTOS 内核与并发） | 物理 12：GPIO18（PWM0/时钟） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-010-rpi-toolchain-rtos-S5-1291 |
| 快照 6（RTOS 内核与并发） | 物理 15：GPIO22 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-010-rpi-toolchain-rtos-S6-5596 |
| 快照 7（RTOS 内核与并发） | 物理 16：GPIO23 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `lscpu` | R06-010-rpi-toolchain-rtos-S7-6573 |
| 快照 8（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `nproc` | R06-010-rpi-toolchain-rtos-S8-7549 |
| 快照 9（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `cat /sys/power/state` | R06-010-rpi-toolchain-rtos-S9-1852 |
| 快照 10（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `chrt --version` | R06-010-rpi-toolchain-rtos-S10-4352 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-564 PRIO=10 STACK=3168 QUEUE=22 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V327 |
| V2 | `TASK=ctrl-449 PRIO=1 STACK=416 QUEUE=11 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V961 |
| V3 | `TASK=ctrl-560 PRIO=1 STACK=2063 QUEUE=12 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V374 |
| V4 | `TASK=ctrl-840 PRIO=20 STACK=1054 QUEUE=21 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V307 |
| V5 | `TASK=ctrl-499 PRIO=11 STACK=3739 QUEUE=15 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V070 |
| V6 | `TASK=ctrl-350 PRIO=20 STACK=1523 QUEUE=17 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V085 |
| V7 | `TASK=ctrl-899 PRIO=4 STACK=3399 QUEUE=14 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V236 |
| V8 | `TASK=ctrl-983 PRIO=16 STACK=2278 QUEUE=20 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V475 |
| V9 | `TASK=ctrl-835 PRIO=3 STACK=2084 QUEUE=30 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V645 |
| V10 | `TASK=ctrl-202 PRIO=9 STACK=1274 QUEUE=16 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V454 |

## 来源与口径

- Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-010-rpi-toolchain-rtos）：适用 Raspberry Pi 3B+，主题「多核 CPU 亲和与 isolcpus」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-rpi-toolchain-011.md)
- [上一轮同类速查表 R05](./r05-rpi-toolchain-010.md)
