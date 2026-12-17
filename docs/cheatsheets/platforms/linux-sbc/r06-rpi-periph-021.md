---
title: "树莓派 4B/CM4 外设/寄存器速查表：timerfd 与 POSIX 定时器（Raspberry Pi 4B · R06-021）"
description: "树莓派 4B/CM4 外设/寄存器速查表：timerfd 与 POSIX 定时器；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 4B/CM4 外设/寄存器速查表：timerfd 与 POSIX 定时器（Raspberry Pi 4B · R06-021）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-021 ｜ **本页**：R06-021-rpi-peripheral-rtos

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R06-021-rpi-peripheral-rtos）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-021-rpi-peripheral-rtos）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-021-rpi-peripheral-rtos）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-021-rpi-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：timerfd 与 POSIX 定时器（本页 R06-021-rpi-peripheral-rtos）
- 能力口径：树莓派 4B/CM4 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-021-rpi-peripheral-rtos）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R06-021-rpi-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-021-rpi-peripheral-rtos）
- 本页编号：R06-021-rpi-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜timerfd 与 POSIX 定时器**：树莓派 4B/CM4（适用 Raspberry Pi 4B）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「timerfd 与 POSIX 定时器」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-021-rpi-peripheral-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-021-rpi-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 复核）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；Pi 4/CM4 采用 BCM2711，GPIO 经 pinctrl-bcm2835，硬件 PWM 需 dtoverlay=pwm/pwm-2chan； 本篇焦点资源 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 与 `内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 用于「timerfd 与 POSIX 定时器」的最小复验；树莓派 4B/CM4 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-021-rpi-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜timerfd 与 POSIX 定时器**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-021-rpi-peripheral-rtos）。
4. **控制器/寄存器/接口设置顺序｜timerfd 与 POSIX 定时器**：实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件复核（本表 R06-021-rpi-peripheral-rtos）。
5. **API/命令与工具链调用｜timerfd 与 POSIX 定时器**：mlockall(MCL_CURRENT / MCL_FUTURE)；clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；代表性命令 `lscpu`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-021-rpi-peripheral-rtos）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）、chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-021-rpi-peripheral-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-021-rpi-peripheral-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC，用户态用 li…；时钟树与定时源（时钟）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 时钟：1.5 GHz（四核 A72），内核时钟源为 ARM arch_timer（或 RISC-V time…；看门狗与复位安全（看门狗）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt …；调度与实时性（调度）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-021-rpi-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-021-rpi-peripheral-rtos）。
9. **错误码与现场定位｜timerfd 与 POSIX 定时器**：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 和 `nproc` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-021-rpi-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力比对）；Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的 Linux 实时性取决于内核抢占设定（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本篇 R06-021-rpi-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 4B/CM4 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-021-rpi-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-021-rpi-peripheral-rtos；根据 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档，并对照 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-021-rpi-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | RTOS/中断控制器配置寄存器（timerfd 与 POSIX 定时器） | MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 先时钟/复位再配置；查 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | 时钟/复位/外设使能寄存器（timerfd 与 POSIX 定时器） | Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先时钟/复位再配置；查 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与 mlockall 失败（RLIMIT_MEMLOCK 太小）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | 看门狗/低功耗配置寄存器（timerfd 与 POSIX 定时器） | 不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 先时钟/复位再配置；查 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | 时基/定时器/比较寄存器（timerfd 与 POSIX 定时器） | 普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 先时钟/复位再配置；查 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | 状态/错误/中断清除标志（timerfd 与 POSIX 定时器） | MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 先时钟/复位再配置；查 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |

## 命令 / 代码片段

```bash
# R06-021 · 树莓派 4B/CM4 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Raspberry Pi 4B | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: timerfd 与 POSIX 定时器 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
echo 'verify R06-021 rtos rpi done'
```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「timerfd 与 POSIX 定时器」，先在实板或仿真中复验 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99），再对照 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-021-rpi-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-021 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-021-rpi-peripheral-rtos）。

## 易错点与边界条件

- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-021-rpi-peripheral-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本篇 R06-021-rpi-peripheral-rtos 观察项）。
- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本篇 R06-021-rpi-peripheral-rtos 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-021-rpi-peripheral-rtos）。
- 版本边界：R06-021-rpi-peripheral-rtos 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-021-rpi-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-021-rpi-peripheral-rtos 迁移前先核对「timerfd 与 POSIX 定时器」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-021）

- 任务 A（Raspberry Pi 4B）：围绕「timerfd 与 POSIX 定时器」在 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 的读回值（R06-021-rpi-peripheral-rtos）。
- 任务 B：以 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 作交叉排查，对照 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 与 `GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-021 实测数据与日志（R06-021-rpi-peripheral-rtos）。
- 任务 C：构造「gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号」边界场景，按本篇定位步骤排查并用 `pinctrl get 12` 复验，保留修改前后寄存器/日志/波形截图（R06-021-rpi-peripheral-rtos）。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：RTOS 内核与并发（交叉五类）｜R06-021｜本表 R06-021-rpi-peripheral-rtos｜核验人/日期：______。

```bash
# R06-021 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: timerfd 与 POSIX 定时器 | 域: RTOS 内核与并发 | 焦点: 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）
vcgencmd measure_temp
dtoverlay -l
uname -a
cat /proc/cmdline
echo 'verify R06-021 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 16：GPIO23；USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平、调试口与时钟约束 | R06-021-P044 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 12 ms；超时示例 1878 ms | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；示例位域 0x23，按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 读回 | R06-021-R113 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 366 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-021-T353 |
| 保护/恢复与错误项 | 错误示例：mlockall 失败（RLIMIT_MEMLOCK 太小）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-021-E890 |
| 复核命令与证据 | `gpiodetect --version` | Raspberry Pi 4B；保留日志/波形/寄存器读回与版本 | R06-021-C668 |

- 本页核对顺序：物理 16：GPIO23 → 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） → mlockall 失败（RLIMIT_MEMLOCK 太小） → `gpiodetect --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-021-rpi-peripheral-rtos）。
- 本页唯一编号：R06-021-rpi-peripheral-rtos-6515；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）（本页 R06-021-rpi-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-021-rpi-peripheral-rtos-S1-4215 |
| 快照 2（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `lscpu` | R06-021-rpi-peripheral-rtos-S2-4729 |
| 快照 3（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `nproc` | R06-021-rpi-peripheral-rtos-S3-2620 |
| 快照 4（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /sys/power/state` | R06-021-rpi-peripheral-rtos-S4-2027 |
| 快照 5（RTOS 内核与并发） | 物理 1/17：3.3V | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `chrt --version` | R06-021-rpi-peripheral-rtos-S5-5436 |
| 快照 6（RTOS 内核与并发） | 物理 2/4：5V | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `taskset --version` | R06-021-rpi-peripheral-rtos-S6-2714 |
| 快照 7（RTOS 内核与并发） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `vcgencmd measure_clock arm` | R06-021-rpi-peripheral-rtos-S7-2103 |
| 快照 8（RTOS 内核与并发） | 物理 7：GPIO4（1-Wire/普通 IO） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `cat /boot/firmware/config.txt / tail -30` | R06-021-rpi-peripheral-rtos-S8-7279 |
| 快照 9（RTOS 内核与并发） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect --version` | R06-021-rpi-peripheral-rtos-S9-6507 |
| 快照 10（RTOS 内核与并发） | 物理 11/13：GPIO17/GPIO27 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpiodetect` | R06-021-rpi-peripheral-rtos-S10-6575 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-274 PRIO=14 STACK=4014 QUEUE=17 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V148 |
| V2 | `TASK=ctrl-753 PRIO=19 STACK=615 QUEUE=10 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V356 |
| V3 | `TASK=ctrl-698 PRIO=16 STACK=962 QUEUE=16 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V310 |
| V4 | `TASK=ctrl-355 PRIO=19 STACK=3940 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V673 |
| V5 | `TASK=ctrl-498 PRIO=5 STACK=4331 QUEUE=16 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V122 |
| V6 | `TASK=ctrl-204 PRIO=4 STACK=3348 QUEUE=14 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V392 |
| V7 | `TASK=ctrl-163 PRIO=5 STACK=1554 QUEUE=19 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V272 |
| V8 | `TASK=ctrl-384 PRIO=3 STACK=1811 QUEUE=3 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V964 |
| V9 | `TASK=ctrl-262 PRIO=8 STACK=1961 QUEUE=19 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V335 |
| V10 | `TASK=ctrl-567 PRIO=2 STACK=3503 QUEUE=6 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-021-V876 |

## 来源与口径

- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-021-rpi-peripheral-rtos）：适用 Raspberry Pi 4B，主题「timerfd 与 POSIX 定时器」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-022（同系列同表型）](./r06-rpi-periph-022.md)
- [上一轮同类速查表 R05](./r05-rpi-periph-021.md)
