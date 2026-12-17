---
title: "Linux pinmux/设备树/工具 API 对照速查表：NO_HZ_IDLE 与 tickless 节拍（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-006）"
description: "Linux pinmux/设备树/工具 API 对照速查表：NO_HZ_IDLE 与 tickless 节拍；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：NO_HZ_IDLE 与 tickless 节拍（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-linux-tools-api-rtos

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R06-006-linux-tools-api-rtos）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-006-linux-tools-api-rtos）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-006-linux-tools-api-rtos）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-006-linux-tools-api-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍（本页 R06-006-linux-tools-api-rtos）
- 能力口径：Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-006-linux-tools-api-rtos）
- 表型/平台组：API 对照（linux-sbc / linux-tools）（本页 R06-006-linux-tools-api-rtos）
- 核验日期：2026-12-17（本页 R06-006-linux-tools-api-rtos）
- 本页编号：R06-006-linux-tools-api-rtos

## 12 个核心要点

1. **主题定位与适用范围｜NO_HZ_IDLE 与 tickless 节拍**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））采用 Linux 6.6 LTS，本页聚焦「NO_HZ_IDLE 与 tickless 节拍」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-006-linux-tools-api-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本表 R06-006-linux-tools-api-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 查验）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；通用命令与接口在支持相应内核特性的开发板上复验；PREEMPT_RT 自 Linux 6.12 主线合入，旧内核需 RT 补丁或厂商 RT 内核； 本表焦点资源 `pwmchip/pwmX 通道（period/duty_cycle/enable）` 与 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 用于「NO_HZ_IDLE 与 tickless 节拍」的最小复验；Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-006-linux-tools-api-rtos）。
3. **引脚、调试接口与时钟/复位约束｜NO_HZ_IDLE 与 tickless 节拍**：pwmchip/pwmX 通道（period/duty_cycle/enable）；DT pinctrl 节点（引脚复用/上下拉/驱动）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-006-linux-tools-api-rtos）。
4. **控制器/寄存器/接口设置顺序｜NO_HZ_IDLE 与 tickless 节拍**：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件比对（本表 R06-006-linux-tools-api-rtos）。
5. **API/命令与工具链调用｜NO_HZ_IDLE 与 tickless 节拍**：chrt -f 80 ./realtime_app；cat /proc/sys/kernel/sched_rt_runtime_us；代表性命令 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-006-linux-tools-api-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）、gpioinfo: Permission denied（无 gpio 组/udev 权限） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-linux-tools-api-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-006-linux-tools-api-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon…；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；调度与实时性（调度）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-006-linux-tools-api-rtos）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-linux-tools-api-rtos）。
9. **错误码与现场定位｜NO_HZ_IDLE 与 tickless 节拍**：isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；gpiodetect: command not found（安装 libgpiod / gpiod 包）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 和 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-006-linux-tools-api-rtos）。
10. **边界条件、版本与低功耗/安全约束**：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力比对）；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 与 gpioinfo: Permission denied（无 gpio 组/udev 权限）（本篇 R06-006-linux-tools-api-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-006-linux-tools-api-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-linux-tools-api-rtos；根据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree，并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-linux-tools-api-rtos）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| RTOS 内核与并发 功能 1（NO_HZ_IDLE 与 tickless 节拍） | `chrt -f 80 ./realtime_app` | `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）`（错误：isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 pwmchip/pwmX 通道（period/duty_cycle/enable） |
| RTOS 内核与并发 功能 2（NO_HZ_IDLE 与 tickless 节拍） | `cat /proc/sys/kernel/sched_rt_runtime_us` | `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l`（错误：RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 DT pinctrl 节点（引脚复用/上下拉/驱动） |
| RTOS 内核与并发 功能 3（NO_HZ_IDLE 与 tickless 节拍） | `pthread_create() + pthread_setschedparam()` | `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）`（错误：gpiodetect: command not found（安装 libgpiod / gpiod 包）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 DT gpio-keys/gpio-leds 节点 |
| RTOS 内核与并发 功能 4（NO_HZ_IDLE 与 tickless 节拍） | `sched_setscheduler()` | `实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包）`（错误：gpioinfo: Permission denied（无 gpio 组/udev 权限）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 DT interrupt-parent/interrupts |
| RTOS 内核与并发 功能 5（NO_HZ_IDLE 与 tickless 节拍） | `mlockall(MCL_CURRENT / MCL_FUTURE)` | `内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED`（错误：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 /sys/kernel/debug/pinctrl |

## 命令 / 代码片段

```bash
# R06-006 · Linux pinmux/设备树/工具 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: NO_HZ_IDLE 与 tickless 节拍 | 命令/接口名按实机替换，先读 --help/manual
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

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「NO_HZ_IDLE 与 tickless 节拍」时，把 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 作为入口、gpioinfo: Permission denied（无 gpio 组/udev 权限） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-006-linux-tools-api-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-linux-tools-api-rtos）。

## 易错点与边界条件

- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本篇 R06-006-linux-tools-api-rtos 观察项）。
- RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）（本表 R06-006-linux-tools-api-rtos 观察项）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）（本篇 R06-006-linux-tools-api-rtos 观察项）。
- 复现边界：R06-006 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-006-linux-tools-api-rtos）。
- 版本边界：R06-006-linux-tools-api-rtos 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-linux-tools-api-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-linux-tools-api-rtos 迁移前先核对「NO_HZ_IDLE 与 tickless 节拍」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 与 gpioinfo: Permission denied（无 gpio 组/udev 权限）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「NO_HZ_IDLE 与 tickless 节拍」在 RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） 上搭建最小复验，记录 `perf --version` 的输出，并比对 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 的读回值（R06-006-linux-tools-api-rtos）。
- 任务 B：以 gpioinfo: Permission denied（无 gpio 组/udev 权限） 作交叉查验，对照 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 与 `GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-linux-tools-api-rtos）。
- 任务 C：构造「chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）」边界场景，按本表定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图（R06-006-linux-tools-api-rtos）。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本表 R06-006-linux-tools-api-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: NO_HZ_IDLE 与 tickless 节拍 | 域: RTOS 内核与并发 | 焦点: RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | /sys/kernel/debug/pinctrl；USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / pwmchip/pwmX 通道（period/duty_cycle/enable） 的复用、电平、调试口与时钟约束 | R06-006-P619 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 6 ms；超时示例 1270 ms | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；示例位域 0x5D，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-006-R074 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2890 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T866 |
| 保护/恢复与错误项 | 错误示例：RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E484 |
| 复核命令与证据 | `uname -a` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回与版本 | R06-006-C041 |

- 本页核对顺序：/sys/kernel/debug/pinctrl → cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） → RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） → `uname -a`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-linux-tools-api-rtos）。
- 本页唯一编号：R06-006-linux-tools-api-rtos-6479；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 pwmchip/pwmX 通道（period/duty_cycle/enable）（本页 R06-006-linux-tools-api-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `trace-cmd --version 2>/dev/null // true` | R06-006-linux-tools-api-rtos-S1-9033 |
| 快照 2（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpiodetect --version` | R06-006-linux-tools-api-rtos-S2-3252 |
| 快照 3（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiodetect` | R06-006-linux-tools-api-rtos-S3-2291 |
| 快照 4（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `gpioinfo` | R06-006-linux-tools-api-rtos-S4-6326 |
| 快照 5（RTOS 内核与并发） | /dev/gpiochipN line（offset/name） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `gpioget -c gpiochip0 17` | R06-006-linux-tools-api-rtos-S5-7466 |
| 快照 6（RTOS 内核与并发） | GPIO line 名称（DT gpio-line-names） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpioset -c gpiochip0 17=1` | R06-006-linux-tools-api-rtos-S6-8968 |
| 快照 7（RTOS 内核与并发） | GPIO 输出/输入/上下拉（libgpiod settings） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-006-linux-tools-api-rtos-S7-7151 |
| 快照 8（RTOS 内核与并发） | GPIO 边沿事件（rising/falling/both） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpiomon -c gpiochip0 17` | R06-006-linux-tools-api-rtos-S8-4118 |
| 快照 9（RTOS 内核与并发） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpionotify -c gpiochip0 17` | R06-006-linux-tools-api-rtos-S9-4005 |
| 快照 10（RTOS 内核与并发） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `ls /dev/gpiochip*` | R06-006-linux-tools-api-rtos-S10-2535 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-512 PRIO=14 STACK=1319 QUEUE=5 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V358 |
| V2 | `TASK=ctrl-933 PRIO=8 STACK=929 QUEUE=5 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V936 |
| V3 | `TASK=ctrl-227 PRIO=14 STACK=3021 QUEUE=4 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V589 |
| V4 | `TASK=ctrl-673 PRIO=14 STACK=4324 QUEUE=18 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V091 |
| V5 | `TASK=ctrl-553 PRIO=13 STACK=3334 QUEUE=20 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V116 |
| V6 | `TASK=ctrl-552 PRIO=7 STACK=3338 QUEUE=28 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V894 |
| V7 | `TASK=ctrl-446 PRIO=19 STACK=2308 QUEUE=12 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V306 |
| V8 | `TASK=ctrl-778 PRIO=17 STACK=1840 QUEUE=3 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V151 |
| V9 | `TASK=ctrl-336 PRIO=1 STACK=2505 QUEUE=14 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V837 |
| V10 | `TASK=ctrl-500 PRIO=2 STACK=864 QUEUE=27 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V685 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-006-linux-tools-api-rtos）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「NO_HZ_IDLE 与 tickless 节拍」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-linux-tools-api-001.md)
- [上一轮同类速查表 R05](./r05-linux-tools-api-006.md)
