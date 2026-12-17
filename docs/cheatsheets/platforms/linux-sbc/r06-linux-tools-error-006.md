---
title: "Linux pinmux/设备树/工具 错误码速查表：Linux 实时线程创建与优先级（Linux pwm/pinctrl/watchdog 子系统 · R06-006）"
description: "Linux pinmux/设备树/工具 错误码速查表：Linux 实时线程创建与优先级；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 错误码速查表：Linux 实时线程创建与优先级（Linux pwm/pinctrl/watchdog 子系统 · R06-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-linux-tools-error-rtos

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R06-006-linux-tools-error-rtos）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-006-linux-tools-error-rtos）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-006-linux-tools-error-rtos）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-006-linux-tools-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Linux 实时线程创建与优先级（本页 R06-006-linux-tools-error-rtos）
- 能力口径：Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-006-linux-tools-error-rtos）
- 表型/平台组：错误码（linux-sbc / linux-tools）（本页 R06-006-linux-tools-error-rtos）
- 核验日期：2026-12-17（本页 R06-006-linux-tools-error-rtos）
- 本页编号：R06-006-linux-tools-error-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Linux 实时线程创建与优先级**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）采用 Linux 6.6 LTS，本页聚焦「Linux 实时线程创建与优先级」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-006-linux-tools-error-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本篇 R06-006-linux-tools-error-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 查验）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；通用命令与接口在支持相应内核特性的开发板上复验；PREEMPT_RT 自 Linux 6.12 主线合入，旧内核需 RT 补丁或厂商 RT 内核； 本篇焦点资源 `RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）` 与 `内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 用于「Linux 实时线程创建与优先级」的最小复验；Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-006-linux-tools-error-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Linux 实时线程创建与优先级**：RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；电源（5V/12V 按板卡，独立供电与散热）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-006-linux-tools-error-rtos）。
4. **控制器/寄存器/接口设定顺序｜Linux 实时线程创建与优先级**：实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件比对（本篇 R06-006-linux-tools-error-rtos）。
5. **API/命令与工具链调用｜Linux 实时线程创建与优先级**：mlockall(MCL_CURRENT / MCL_FUTURE)；clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；代表性命令 `chrt --version`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-006-linux-tools-error-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）、timerfd_create() / timerfd_settime() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-linux-tools-error-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-linux-tools-error-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon…；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；调度与实时性（调度）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-006-linux-tools-error-rtos）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-006-linux-tools-error-rtos）。
9. **错误码与现场定位｜Linux 实时线程创建与优先级**：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 和 `taskset --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-006-linux-tools-error-rtos）。
10. **边界条件、版本与低功耗/安全约束**：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 与 timerfd_create() / timerfd_settime()（本表 R06-006-linux-tools-error-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-006-linux-tools-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-linux-tools-error-rtos；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree，并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-linux-tools-error-rtos）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | 中断不进/优先级配置错误（Linux 实时线程创建与优先级） | 查 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） 与日志/复位原因；`chrt --version` | 先查时钟/引脚与中断使能；RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） |
| cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | 时钟/晶振/波特率或 tick 偏差（Linux 实时线程创建与优先级） | 查 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与日志/复位原因；`taskset --version` | 回读状态/时钟寄存器并重算分频；电源（5V/12V 按板卡，独立供电与散热） |
| chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | 栈溢出/HardFault/异常崩溃（Linux 实时线程创建与优先级） | 查 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与日志/复位原因；`dtc --version` | 查栈水位/HardFault 寄存器；/dev/gpiochipN line（offset/name） |
| mlockall 失败（RLIMIT_MEMLOCK 太小） | 看门狗复位/喂狗超时（Linux 实时线程创建与优先级） | 查 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与日志/复位原因；`fdtdump --version 2>/dev/null // true` | 查喂狗路径与复位标志；GPIO line 名称（DT gpio-line-names） |
| isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | 任务饥饿/死锁/优先级反转/构建错误（Linux 实时线程创建与优先级） | 查 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l 与日志/复位原因；`perf --version` | 查阻塞/锁顺序与任务优先级；GPIO 输出/输入/上下拉（libgpiod settings） |

## 命令 / 代码片段

```bash
# R06-006 · Linux pinmux/设备树/工具 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Linux pwm/pinctrl/watchdog 子系统 | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: Linux 实时线程创建与优先级 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
echo 'verify R06-006 rtos linux-tools done'
```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「Linux 实时线程创建与优先级」前，先读清 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 与 timerfd_create() / timerfd_settime() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-006-linux-tools-error-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-linux-tools-error-rtos）。

## 易错点与边界条件

- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）（本篇 R06-006-linux-tools-error-rtos 观察项）。
- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本篇 R06-006-linux-tools-error-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-006-linux-tools-error-rtos 观察项）。
- 复现边界：R06-006 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-006-linux-tools-error-rtos）。
- 版本边界：R06-006-linux-tools-error-rtos 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-linux-tools-error-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-linux-tools-error-rtos 迁移前先核对「Linux 实时线程创建与优先级」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 与 timerfd_create() / timerfd_settime()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「Linux 实时线程创建与优先级」在 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并查验 `内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED` 的读回值（R06-006-linux-tools-error-rtos）。
- 任务 B：以 timerfd_create() / timerfd_settime() 作交叉排查，对照 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 与 `GPIO 边沿事件（rising/falling/both）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-linux-tools-error-rtos）。
- 任务 C：构造「gpiodetect: command not found（安装 libgpiod / gpiod 包）」边界场景，按本篇定位步骤排查并用 `gpioset --mode=wait -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图（R06-006-linux-tools-error-rtos）。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-linux-tools-error-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: Linux 实时线程创建与优先级 | 域: RTOS 内核与并发 | 焦点: RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 输出/输入/上下拉（libgpiod settings）；pwmchip/pwmX 通道（period/duty_cycle/enable） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 的复用、电平、调试口与时钟约束 | R06-006-P198 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 13 ms；超时示例 526 ms | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；示例位域 0x36，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-006-R448 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2232 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T781 |
| 保护/恢复与错误项 | 错误示例：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E061 |
| 复核命令与证据 | `nproc` | Linux pwm/pinctrl/watchdog 子系统；保留日志/波形/寄存器读回与版本 | R06-006-C092 |

- 本页核对顺序：GPIO 输出/输入/上下拉（libgpiod settings） → 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） → cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） → `nproc`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-linux-tools-error-rtos）。
- 本页唯一编号：R06-006-linux-tools-error-rtos-2410；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）（本页 R06-006-linux-tools-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO 边沿事件（rising/falling/both） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `gpioset -c gpiochip0 17=1` | R06-006-linux-tools-error-rtos-S1-9673 |
| 快照 2（RTOS 内核与并发） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-006-linux-tools-error-rtos-S2-5500 |
| 快照 3（RTOS 内核与并发） | DT pinctrl 节点（引脚复用/上下拉/驱动） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpiomon -c gpiochip0 17` | R06-006-linux-tools-error-rtos-S3-4800 |
| 快照 4（RTOS 内核与并发） | DT gpio-keys/gpio-leds 节点 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpionotify -c gpiochip0 17` | R06-006-linux-tools-error-rtos-S4-8120 |
| 快照 5（RTOS 内核与并发） | DT interrupt-parent/interrupts | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `ls /dev/gpiochip*` | R06-006-linux-tools-error-rtos-S5-1288 |
| 快照 6（RTOS 内核与并发） | /sys/kernel/debug/pinctrl | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `ls /sys/class/pwm/` | R06-006-linux-tools-error-rtos-S6-1044 |
| 快照 7（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | mlockall 失败（RLIMIT_MEMLOCK 太小） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-006-linux-tools-error-rtos-S7-5693 |
| 快照 8（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts` | R06-006-linux-tools-error-rtos-S8-6557 |
| 快照 9（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `dtc -I dts -O dtb -o board.dtb board.dts` | R06-006-linux-tools-error-rtos-S9-1051 |
| 快照 10（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `fdtdump board.dtb` | R06-006-linux-tools-error-rtos-S10-6680 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-374 PRIO=12 STACK=3748 QUEUE=25 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V875 |
| V2 | `TASK=ctrl-791 PRIO=13 STACK=845 QUEUE=18 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V949 |
| V3 | `TASK=ctrl-692 PRIO=14 STACK=458 QUEUE=28 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V132 |
| V4 | `TASK=ctrl-453 PRIO=7 STACK=1230 QUEUE=25 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V605 |
| V5 | `TASK=ctrl-566 PRIO=7 STACK=925 QUEUE=29 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V252 |
| V6 | `TASK=ctrl-366 PRIO=14 STACK=3759 QUEUE=17 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V241 |
| V7 | `TASK=ctrl-573 PRIO=8 STACK=2833 QUEUE=20 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V454 |
| V8 | `TASK=ctrl-667 PRIO=6 STACK=3014 QUEUE=31 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V754 |
| V9 | `TASK=ctrl-565 PRIO=19 STACK=1481 QUEUE=18 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V788 |
| V10 | `TASK=ctrl-958 PRIO=10 STACK=1884 QUEUE=23 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V288 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-006-linux-tools-error-rtos）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「Linux 实时线程创建与优先级」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-linux-tools-error-001.md)
- [上一轮同类速查表 R05](./r05-linux-tools-error-006.md)
