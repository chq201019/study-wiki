---
title: "树莓派 3B+ 错误码速查表：优先级反转与继承（Raspberry Pi 3B+ · R06-014）"
description: "树莓派 3B+ 错误码速查表：优先级反转与继承；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# 树莓派 3B+ 错误码速查表：优先级反转与继承（Raspberry Pi 3B+ · R06-014）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-014 ｜ **本页**：R06-014-rpi-error-scheduling

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R06-014-rpi-error-scheduling）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R06-014-rpi-error-scheduling）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-014-rpi-error-scheduling）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R06-014-rpi-error-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级反转与继承（本页 R06-014-rpi-error-scheduling）
- 能力口径：树莓派 3B+ 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A53）（本页 R06-014-rpi-error-scheduling）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R06-014-rpi-error-scheduling）
- 核验日期：2026-12-17（本页 R06-014-rpi-error-scheduling）
- 本页编号：R06-014-rpi-error-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜优先级反转与继承**：树莓派 3B+（适用 Raspberry Pi 3B+）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「优先级反转与继承」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-014-rpi-error-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-014-rpi-error-scheduling）。
2. **调度与实时性 实例与能力口径**：Raspberry Pi 3B+（BCM2837 四核 A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本表焦点资源 `物理 7：GPIO4（1-Wire/普通 IO）` 与 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 用于「优先级反转与继承」的最小测试；树莓派 3B+ 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-014-rpi-error-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜优先级反转与继承**：物理 7：GPIO4（1-Wire/普通 IO）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-014-rpi-error-scheduling）。
4. **控制器/寄存器/接口设置顺序｜优先级反转与继承**：/sys/kernel/tracing/（ftrace 事件开关，按内核设置）；/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；/sys/kernel/debug/sched/features（按内核版本）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件比对（本表 R06-014-rpi-error-scheduling）。
5. **API/命令与工具链调用｜优先级反转与继承**：chrt -r 50 ./app（SCHED_RR）；taskset -c 2 ./app（绑定 CPU2）；代表性命令 `gpioinfo`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-014-rpi-error-scheduling）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）、taskset -c 2 ./app（绑定 CPU2） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-014-rpi-error-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-014-rpi-error-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：Raspberry Pi 3B+（BCM2837 四核 A53） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/…；中断优先级与响应（中断优先级）：Raspberry Pi 3B+（BCM2837 四核 A53） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC，用户态用 libgp…；时钟树与定时源（时钟）：Raspberry Pi 3B+（BCM2837 四核 A53） 时钟：1.2 GHz（四核 A53），内核时钟源为 ARM arch_timer（或 RISC-V timer/S…；看门狗与复位安全（看门狗）：Raspberry Pi 3B+（BCM2837 四核 A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt 或板型…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-014-rpi-error-scheduling）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-014-rpi-error-scheduling）。
9. **错误码与现场定位｜优先级反转与继承**：实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；CPU 隔离/中断亲和未设定导致抖动大；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/kernel/debug/sched/features（按内核版本）` 和 `gpioget -c gpiochip0 17` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-014-rpi-error-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Raspberry Pi 3B+（BCM2837 四核 A53） 的 Linux 调度调优顺序：校验内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 与 taskset -c 2 ./app（绑定 CPU2）（本表 R06-014-rpi-error-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 3B+ 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-014-rpi-error-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-014-rpi-error-scheduling；依据 Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档，并对照 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-014-rpi-error-scheduling）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | 中断不进/优先级配置错误（优先级反转与继承） | 查 /sys/kernel/tracing/（ftrace 事件开关，按内核配置） 与日志/复位原因；`gpioinfo` | 先查时钟/引脚与中断使能；物理 7：GPIO4（1-Wire/普通 IO） |
| CPU 隔离/中断亲和未配置导致抖动大 | 时钟/晶振/波特率或 tick 偏差（优先级反转与继承） | 查 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat 与日志/复位原因；`gpioget -c gpiochip0 17` | 回读状态/时钟寄存器并重算分频；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） |
| CPU 降频/热节流导致延迟飙升（需记录温度/频率） | 栈溢出/HardFault/异常崩溃（优先级反转与继承） | 查 /sys/kernel/debug/sched/features（按内核版本） 与日志/复位原因；`gpiomon -c gpiochip0 17` | 查栈水位/HardFault 寄存器；物理 11/13：GPIO17/GPIO27 |
| cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | 看门狗复位/喂狗超时（优先级反转与继承） | 查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与日志/复位原因；`pinctrl get 12` | 查喂狗路径与复位标志；物理 12：GPIO18（PWM0/时钟） |
| gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | 任务饥饿/死锁/优先级反转/构建错误（优先级反转与继承） | 查 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与日志/复位原因；`raspi-gpio get 18` | 查阻塞/锁顺序与任务优先级；GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） |

## 命令 / 代码片段

```bash
# R06-014 · 树莓派 3B+ · 调度与实时性 | 核验日期 2026-12-17
# 适用: Raspberry Pi 3B+ | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 优先级反转与继承 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
echo 'verify R06-014 scheduling rpi done'
```

## 使用与核验建议

联调 树莓派 3B+（Raspberry Pi 3B+）的「优先级反转与继承」前，先读清 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 与 taskset -c 2 ./app（绑定 CPU2） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-014-rpi-error-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-014 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-014-rpi-error-scheduling）。

## 易错点与边界条件

- 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）（本篇 R06-014-rpi-error-scheduling 观察项）。
- CPU 隔离/中断亲和未设置导致抖动大（本篇 R06-014-rpi-error-scheduling 观察项）。
- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本篇 R06-014-rpi-error-scheduling 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-014-rpi-error-scheduling）。
- 版本边界：R06-014-rpi-error-scheduling 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-014-rpi-error-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-014-rpi-error-scheduling 迁移前先核对「优先级反转与继承」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 与 taskset -c 2 ./app（绑定 CPU2）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-014）

- 任务 A（Raspberry Pi 3B+）：围绕「优先级反转与继承」在 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 的读回值（R06-014-rpi-error-scheduling）。
- 任务 B：以 taskset -c 2 ./app（绑定 CPU2） 作交叉排查，对照 `/sys/kernel/debug/sched/features（按内核版本）` 与 `调试串口/SSH（监控 CPU/温度/频率）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-014 实测数据与日志（R06-014-rpi-error-scheduling）。
- 任务 C：构造「gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，切勿假设固定编号」边界场景，按本表定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-014-rpi-error-scheduling）。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：调度与实时性（交叉五类）｜R06-014｜本篇 R06-014-rpi-error-scheduling｜核验人/日期：______。

```bash
# R06-014 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 优先级反转与继承 | 域: 调度与实时性 | 焦点: /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）
raspi-gpio get 18
vcgencmd measure_temp
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
gpiodetect --version
echo 'verify R06-014 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 12：GPIO18（PWM0/时钟） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / 物理 7：GPIO4（1-Wire/普通 IO） 的复用、电平、调试口与时钟约束 | R06-014-P694 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 18 ms；超时示例 1040 ms | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；示例位域 0x27，按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 读回 | R06-014-R668 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1260 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-014-T863 |
| 保护/恢复与错误项 | 错误示例：CPU 隔离/中断亲和未配置导致抖动大；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-014-E945 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi 3B+；保留日志/波形/寄存器读回与版本 | R06-014-C853 |

- 本页核对顺序：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） → /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor → CPU 隔离/中断亲和未配置导致抖动大 → `gpioinfo`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-014-rpi-error-scheduling）。
- 本页唯一编号：R06-014-rpi-error-scheduling-7781；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 7：GPIO4（1-Wire/普通 IO）（本页 R06-014-rpi-error-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `pinctrl get 12` | R06-014-rpi-error-scheduling-S1-2625 |
| 快照 2（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `raspi-gpio get 18` | R06-014-rpi-error-scheduling-S2-3071 |
| 快照 3（调度与实时性） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `vcgencmd measure_temp` | R06-014-rpi-error-scheduling-S3-9831 |
| 快照 4（调度与实时性） | 物理 11/13：GPIO17/GPIO27 | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-014-rpi-error-scheduling-S4-2919 |
| 快照 5（调度与实时性） | 物理 12：GPIO18（PWM0/时钟） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpiodetect --version` | R06-014-rpi-error-scheduling-S5-2401 |
| 快照 6（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/debug/sched/features（按内核版本） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpiodetect` | R06-014-rpi-error-scheduling-S6-1203 |
| 快照 7（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioinfo` | R06-014-rpi-error-scheduling-S7-4344 |
| 快照 8（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpioget -c gpiochip0 17` | R06-014-rpi-error-scheduling-S8-6189 |
| 快照 9（调度与实时性） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | sched_setscheduler(pid, SCHED_FIFO, &param) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiomon -c gpiochip0 17` | R06-014-rpi-error-scheduling-S9-4166 |
| 快照 10（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | pthread_setschedparam() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `pinctrl get 12` | R06-014-rpi-error-scheduling-S10-7308 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=11ms JITTER=55us LOAD=46% SWITCH=7us DL=0x1F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V483 |
| V2 | `PERIOD=5ms JITTER=112us LOAD=11% SWITCH=5us DL=0x98` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V349 |
| V3 | `PERIOD=12ms JITTER=87us LOAD=9% SWITCH=25us DL=0x48` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V960 |
| V4 | `PERIOD=37ms JITTER=65us LOAD=29% SWITCH=14us DL=0xF0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V579 |
| V5 | `PERIOD=15ms JITTER=65us LOAD=48% SWITCH=3us DL=0xCF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V906 |
| V6 | `PERIOD=15ms JITTER=184us LOAD=37% SWITCH=13us DL=0xDB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V864 |
| V7 | `PERIOD=34ms JITTER=173us LOAD=47% SWITCH=27us DL=0x97` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V840 |
| V8 | `PERIOD=23ms JITTER=83us LOAD=31% SWITCH=13us DL=0x65` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V455 |
| V9 | `PERIOD=33ms JITTER=137us LOAD=47% SWITCH=29us DL=0x5E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V201 |
| V10 | `PERIOD=37ms JITTER=13us LOAD=93% SWITCH=1us DL=0x22` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-014-V711 |

## 来源与口径

- Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-014-rpi-error-scheduling）：适用 Raspberry Pi 3B+，主题「优先级反转与继承」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-015（同系列同表型）](./r06-rpi-error-015.md)
- [上一轮同类速查表 R05](./r05-rpi-error-014.md)
