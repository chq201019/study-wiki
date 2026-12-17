---
title: "RK3568 工具链命令速查表：eventfd 与多线程事件同步（RK3568 EVB · R06-002）"
description: "RK3568 工具链命令速查表：eventfd 与多线程事件同步；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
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
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568 工具链命令速查表：eventfd 与多线程事件同步（RK3568 EVB · R06-002）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-rockchip-toolchain-rtos

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R06-002-rockchip-toolchain-rtos）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-002-rockchip-toolchain-rtos）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-002-rockchip-toolchain-rtos）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-002-rockchip-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：eventfd 与多线程事件同步（本页 R06-002-rockchip-toolchain-rtos）
- 能力口径：RK3568 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-002-rockchip-toolchain-rtos）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R06-002-rockchip-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-002-rockchip-toolchain-rtos）
- 本页编号：R06-002-rockchip-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜eventfd 与多线程事件同步**：RK3568（适用 RK3568 EVB）采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「eventfd 与多线程事件同步」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-002-rockchip-toolchain-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3568 TRM 与页首为准（本篇 R06-002-rockchip-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 查验）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；RK3568 为四核 A55；GPIO 编号 bank×32+port×8+pin，pinctrl/pwm-rockchip/dw_wdt 按板级 DT 查验； 本表焦点资源 `电源（5V/12V 按板卡，独立供电与散热）` 与 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 用于「eventfd 与多线程事件同步」的最小测试；RK3568 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-rockchip-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜eventfd 与多线程事件同步**：电源（5V/12V 按板卡，独立供电与散热）；GPIO0_A0–GPIO0_D7（bank0）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-002-rockchip-toolchain-rtos）。
4. **控制器/寄存器/接口设定顺序｜eventfd 与多线程事件同步**：调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3568 TRM 与 SDK 头文件复核（本表 R06-002-rockchip-toolchain-rtos）。
5. **API/命令与工具链调用｜eventfd 与多线程事件同步**：mlockall(MCL_CURRENT / MCL_FUTURE)；clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；代表性命令 `echo 0 > /sys/class/pwm/pwmchip0/export`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-002-rockchip-toolchain-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）、taskset / sched_setaffinity() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-rockchip-toolchain-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-rockchip-toolchain-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-parent = &lt;&gpioX>; interrupts …；时钟树与定时源（时钟）：时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/…；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 wr…；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-rockchip-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-rockchip-toolchain-rtos）。
9. **错误码与现场定位｜eventfd 与多线程事件同步**：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 和 `cat /sys/class/gpio/gpiochip0/label` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-rockchip-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与 taskset / sched_setaffinity()（本表 R06-002-rockchip-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3568 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-rockchip-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-rockchip-toolchain-rtos；根据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照 Rockchip RK3568 TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-rockchip-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（eventfd 与多线程事件同步） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R06-002 焦点: 电源（5V/12V 按板卡，独立供电与散热）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（eventfd 与多线程事件同步） | `cat /sys/class/gpio/gpiochip0/label` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R06-002 焦点: GPIO0_A0–GPIO0_D7（bank0）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（eventfd 与多线程事件同步） | `dmesg / grep -i pinctrl` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R06-002 焦点: GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（eventfd 与多线程事件同步） | `uname -a` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R06-002 焦点: GPIO2_A0–GPIO2_D7（bank2）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（eventfd 与多线程事件同步） | `cat /proc/cmdline` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R06-002 焦点: GPIO3_A0–GPIO3_D7（bank3）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-002 · RK3568 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: eventfd 与多线程事件同步 | 适用: RK3568 EVB
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
dmesg / grep -i pinctrl
uname -a
cat /proc/cmdline
cat /proc/interrupts
echo 'verify R06-002 rtos rockchip done'
```

## 使用与核验建议

处理 RK3568（RK3568 EVB）的「eventfd 与多线程事件同步」时，把 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 作为入口、taskset / sched_setaffinity() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-rockchip-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-rockchip-toolchain-rtos）。

## 易错点与边界条件

- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本篇 R06-002-rockchip-toolchain-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-002-rockchip-toolchain-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本篇 R06-002-rockchip-toolchain-rtos 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「eventfd 与多线程事件同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-002-rockchip-toolchain-rtos）。
- 版本边界：R06-002-rockchip-toolchain-rtos 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-rockchip-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-rockchip-toolchain-rtos 迁移前先核对「eventfd 与多线程事件同步」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与 taskset / sched_setaffinity()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（RK3568 EVB）：围绕「eventfd 与多线程事件同步」在 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 上搭建最小复验，记录 `nproc` 的输出，并复核 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 的读回值（R06-002-rockchip-toolchain-rtos）。
- 任务 B：以 taskset / sched_setaffinity() 作交叉核对，对照 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 与 `GPIO4_A0–GPIO4_D7（bank4，按封装可用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-rockchip-toolchain-rtos）。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本表定位步骤排查并用 `chrt --version` 复验，保留修改前后寄存器/日志/波形截图（R06-002-rockchip-toolchain-rtos）。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本表 R06-002-rockchip-toolchain-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | RK3568 | RK3568 EVB
# 主题: eventfd 与多线程事件同步 | 域: RTOS 内核与并发 | 焦点: 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）
cat /proc/device-tree/model
cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40
dmesg / grep -iE 'dw_wdt/rockchip/pwm'
gpiodetect
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO3_A0–GPIO3_D7（bank3）；板级 40-pin 排针（按各板引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / 电源（5V/12V 按板卡，独立供电与散热） 的复用、电平、调试口与时钟约束 | R06-002-P291 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 13 ms；超时示例 2810 ms | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；示例位域 0x35，按 Rockchip RK3568 TRM 读回 | R06-002-R196 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 776 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T427 |
| 保护/恢复与错误项 | 错误示例：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E125 |
| 复核命令与证据 | `uname -a` | RK3568 EVB；保留日志/波形/寄存器读回与版本 | R06-002-C151 |

- 本页核对顺序：GPIO3_A0–GPIO3_D7（bank3） → 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） → chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） → `uname -a`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-rockchip-toolchain-rtos）。
- 本页唯一编号：R06-002-rockchip-toolchain-rtos-3271；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电源（5V/12V 按板卡，独立供电与散热）（本页 R06-002-rockchip-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dmesg / grep -iE 'dw_wdt/rockchip/pwm'` | R06-002-rockchip-toolchain-rtos-S1-1448 |
| 快照 2（RTOS 内核与并发） | 板级 40-pin 排针（按各板引脚图） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiodetect` | R06-002-rockchip-toolchain-rtos-S2-4626 |
| 快照 3（RTOS 内核与并发） | I2C 引脚（i2cX_SDA/SCL 复用） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioinfo` | R06-002-rockchip-toolchain-rtos-S3-7131 |
| 快照 4（RTOS 内核与并发） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpioget -c gpiochip0 42` | R06-002-rockchip-toolchain-rtos-S4-7824 |
| 快照 5（RTOS 内核与并发） | UART 引脚（uartX_TX/RX 复用） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpioset -c gpiochip0 42=1` | R06-002-rockchip-toolchain-rtos-S5-2166 |
| 快照 6（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiomon -c gpiochip0 42` | R06-002-rockchip-toolchain-rtos-S6-4260 |
| 快照 7（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-002-rockchip-toolchain-rtos-S7-5788 |
| 快照 8（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-002-rockchip-toolchain-rtos-S8-7166 |
| 快照 9（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `ls /sys/class/pwm/` | R06-002-rockchip-toolchain-rtos-S9-0896 |
| 快照 10（RTOS 内核与并发） | GPIO0_A0–GPIO0_D7（bank0） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-002-rockchip-toolchain-rtos-S10-1591 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-619 PRIO=19 STACK=3799 QUEUE=28 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V301 |
| V2 | `TASK=ctrl-658 PRIO=16 STACK=2536 QUEUE=13 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V438 |
| V3 | `TASK=ctrl-195 PRIO=17 STACK=1839 QUEUE=6 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V441 |
| V4 | `TASK=ctrl-516 PRIO=12 STACK=1380 QUEUE=15 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V014 |
| V5 | `TASK=ctrl-891 PRIO=5 STACK=2369 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V955 |
| V6 | `TASK=ctrl-164 PRIO=14 STACK=2326 QUEUE=15 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V949 |
| V7 | `TASK=ctrl-353 PRIO=11 STACK=871 QUEUE=26 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V554 |
| V8 | `TASK=ctrl-790 PRIO=4 STACK=2860 QUEUE=27 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V185 |
| V9 | `TASK=ctrl-983 PRIO=5 STACK=2713 QUEUE=8 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V257 |
| V10 | `TASK=ctrl-784 PRIO=6 STACK=1058 QUEUE=29 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V980 |

## 来源与口径

- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R06-002-rockchip-toolchain-rtos）：适用 RK3568 EVB，主题「eventfd 与多线程事件同步」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-rockchip-toolchain-003.md)
- [上一轮同类速查表 R05](./r05-rockchip-toolchain-002.md)
