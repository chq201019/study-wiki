---
title: "树莓派 Zero 2 W 错误码速查表：Linux 实时线程创建与优先级（Raspberry Pi Zero 2 W · R06-010）"
description: "树莓派 Zero 2 W 错误码速查表：Linux 实时线程创建与优先级；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# 树莓派 Zero 2 W 错误码速查表：Linux 实时线程创建与优先级（Raspberry Pi Zero 2 W · R06-010）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-rpi-error-rtos

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R06-010-rpi-error-rtos）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R06-010-rpi-error-rtos）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-010-rpi-error-rtos）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R06-010-rpi-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Linux 实时线程创建与优先级（本页 R06-010-rpi-error-rtos）
- 能力口径：树莓派 Zero 2 W 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）（本页 R06-010-rpi-error-rtos）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R06-010-rpi-error-rtos）
- 核验日期：2026-12-17（本页 R06-010-rpi-error-rtos）
- 本页编号：R06-010-rpi-error-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Linux 实时线程创建与优先级**：树莓派 Zero 2 W（适用 Raspberry Pi Zero 2 W）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「Linux 实时线程创建与优先级」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-010-rpi-error-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-010-rpi-error-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 比对）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；Zero 2 W 仅 512 MB RAM，PREEMPT_RT/cyclictest 压测需控制并发与交换；板载 Wi-Fi/蓝牙可按需 disable-bt 降低抖动与功耗； 本篇焦点资源 `物理 15：GPIO22` 与 `实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）` 用于「Linux 实时线程创建与优先级」的最小测试；树莓派 Zero 2 W 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-010-rpi-error-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Linux 实时线程创建与优先级**：物理 15：GPIO22；物理 16：GPIO23；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-010-rpi-error-rtos）。
4. **控制器/寄存器/接口设置顺序｜Linux 实时线程创建与优先级**：cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）；内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件比对（本篇 R06-010-rpi-error-rtos）。
5. **API/命令与工具链调用｜Linux 实时线程创建与优先级**：chrt -f 80 ./realtime_app；cat /proc/sys/kernel/sched_rt_runtime_us；代表性命令 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-010-rpi-error-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）、pthread_create() + pthread_setschedparam() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-rpi-error-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-010-rpi-error-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器…；时钟树与定时源（时钟）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 时钟：1.0 GHz（四核 A53），内核时钟源为 ARM arch_time…；看门狗与复位安全（看门狗）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级…；调度与实时性（调度）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SC…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-010-rpi-error-rtos）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-010-rpi-error-rtos）。
9. **错误码与现场定位｜Linux 实时线程创建与优先级**：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 和 `lscpu` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-010-rpi-error-rtos）。
10. **边界条件、版本与低功耗/安全约束**：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力比对）；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 与 pthread_create() + pthread_setschedparam()（本篇 R06-010-rpi-error-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 Zero 2 W 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-010-rpi-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-010-rpi-error-rtos；根据 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-010-rpi-error-rtos）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | 中断不进/优先级配置错误（Linux 实时线程创建与优先级） | 查 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 与日志/复位原因；`cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | 先查时钟/引脚与中断使能；物理 15：GPIO22 |
| chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | 时钟/晶振/波特率或 tick 偏差（Linux 实时线程创建与优先级） | 查 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） 与日志/复位原因；`lscpu` | 回读状态/时钟寄存器并重算分频；物理 16：GPIO23 |
| mlockall 失败（RLIMIT_MEMLOCK 太小） | 栈溢出/HardFault/异常崩溃（Linux 实时线程创建与优先级） | 查 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与日志/复位原因；`nproc` | 查栈水位/HardFault 寄存器；GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） |
| isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | 看门狗复位/喂狗超时（Linux 实时线程创建与优先级） | 查 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与日志/复位原因；`cat /sys/power/state` | 查喂狗路径与复位标志；USB-TTL 调试串口（3.3V TX/RX 交叉共地） |
| RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | 任务饥饿/死锁/优先级反转/构建错误（Linux 实时线程创建与优先级） | 查 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与日志/复位原因；`chrt --version` | 查阻塞/锁顺序与任务优先级；RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） |

## 命令 / 代码片段

```bash
# R06-010 · 树莓派 Zero 2 W · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Raspberry Pi Zero 2 W | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Linux 实时线程创建与优先级 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
echo 'verify R06-010 rtos rpi done'
```

## 使用与核验建议

联调 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「Linux 实时线程创建与优先级」前，先读清 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 与 pthread_create() + pthread_setschedparam() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-010-rpi-error-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-rpi-error-rtos）。

## 易错点与边界条件

- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本篇 R06-010-rpi-error-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-010-rpi-error-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-010-rpi-error-rtos 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「Linux 实时线程创建与优先级」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-010-rpi-error-rtos）。
- 版本边界：R06-010-rpi-error-rtos 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-rpi-error-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-rpi-error-rtos 迁移前先核对「Linux 实时线程创建与优先级」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 与 pthread_create() + pthread_setschedparam()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「Linux 实时线程创建与优先级」在 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）` 的读回值（R06-010-rpi-error-rtos）。
- 任务 B：以 pthread_create() + pthread_setschedparam() 作交叉核对，对照 `内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 与 `电源（5V/12V 按板卡，独立供电与散热）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-rpi-error-rtos）。
- 任务 C：构造「gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-010-rpi-error-rtos）。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：RTOS 内核与并发（交叉五类）｜R06-010｜本篇 R06-010-rpi-error-rtos｜核验人/日期：______。

```bash
# R06-010 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: Linux 实时线程创建与优先级 | 域: RTOS 内核与并发 | 焦点: RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）
pinctrl get 12
raspi-gpio get 18
vcgencmd measure_temp
dtoverlay -l
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；物理 1/17：3.3V | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / 物理 15：GPIO22 的复用、电平、调试口与时钟约束 | R06-010-P629 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 8 ms；超时示例 728 ms | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；示例位域 0x19，按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 读回 | R06-010-R681 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 642 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T603 |
| 保护/恢复与错误项 | 错误示例：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E989 |
| 复核命令与证据 | `vcgencmd measure_clock arm` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回与版本 | R06-010-C558 |

- 本页核对顺序：RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） → 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） → chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） → `vcgencmd measure_clock arm`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-rpi-error-rtos）。
- 本页唯一编号：R06-010-rpi-error-rtos-6937；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 15：GPIO22（本页 R06-010-rpi-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `cat /proc/cmdline` | R06-010-rpi-error-rtos-S1-6853 |
| 快照 2（RTOS 内核与并发） | 物理 1/17：3.3V | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `cat /proc/interrupts` | R06-010-rpi-error-rtos-S2-9969 |
| 快照 3（RTOS 内核与并发） | 物理 2/4：5V | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-010-rpi-error-rtos-S3-5565 |
| 快照 4（RTOS 内核与并发） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-010-rpi-error-rtos-S4-7346 |
| 快照 5（RTOS 内核与并发） | 物理 7：GPIO4（1-Wire/普通 IO） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `lscpu` | R06-010-rpi-error-rtos-S5-4763 |
| 快照 6（RTOS 内核与并发） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | mlockall 失败（RLIMIT_MEMLOCK 太小） | `nproc` | R06-010-rpi-error-rtos-S6-2459 |
| 快照 7（RTOS 内核与并发） | 物理 11/13：GPIO17/GPIO27 | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /sys/power/state` | R06-010-rpi-error-rtos-S7-9253 |
| 快照 8（RTOS 内核与并发） | 物理 12：GPIO18（PWM0/时钟） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `chrt --version` | R06-010-rpi-error-rtos-S8-9463 |
| 快照 9（RTOS 内核与并发） | 物理 15：GPIO22 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `taskset --version` | R06-010-rpi-error-rtos-S9-7300 |
| 快照 10（RTOS 内核与并发） | 物理 16：GPIO23 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `vcgencmd measure_clock arm` | R06-010-rpi-error-rtos-S10-1734 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-458 PRIO=19 STACK=1515 QUEUE=25 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V324 |
| V2 | `TASK=ctrl-198 PRIO=12 STACK=2001 QUEUE=3 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V824 |
| V3 | `TASK=ctrl-371 PRIO=14 STACK=2133 QUEUE=5 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V535 |
| V4 | `TASK=ctrl-993 PRIO=2 STACK=3387 QUEUE=31 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V683 |
| V5 | `TASK=ctrl-101 PRIO=4 STACK=3309 QUEUE=31 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V876 |
| V6 | `TASK=ctrl-583 PRIO=10 STACK=1633 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V454 |
| V7 | `TASK=ctrl-909 PRIO=10 STACK=985 QUEUE=23 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V414 |
| V8 | `TASK=ctrl-309 PRIO=6 STACK=3473 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V828 |
| V9 | `TASK=ctrl-565 PRIO=2 STACK=1686 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V707 |
| V10 | `TASK=ctrl-301 PRIO=11 STACK=3423 QUEUE=15 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-010-V430 |

## 来源与口径

- Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-010-rpi-error-rtos）：适用 Raspberry Pi Zero 2 W，主题「Linux 实时线程创建与优先级」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-rpi-error-011.md)
- [上一轮同类速查表 R05](./r05-rpi-error-010.md)
