---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：NO_HZ_IDLE 与 tickless 节拍（Device Tree Compiler（dtc 1.7.x） · R06-008）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：NO_HZ_IDLE 与 tickless 节拍；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：NO_HZ_IDLE 与 tickless 节拍（Device Tree Compiler（dtc 1.7.x） · R06-008）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-linux-tools-peripheral-rtos

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R06-008-linux-tools-peripheral-rtos）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-008-linux-tools-peripheral-rtos）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-008-linux-tools-peripheral-rtos）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-008-linux-tools-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍（本页 R06-008-linux-tools-peripheral-rtos）
- 能力口径：Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-008-linux-tools-peripheral-rtos）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）（本页 R06-008-linux-tools-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-008-linux-tools-peripheral-rtos）
- 本页编号：R06-008-linux-tools-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜NO_HZ_IDLE 与 tickless 节拍**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））采用 Linux 6.6 LTS，本页聚焦「NO_HZ_IDLE 与 tickless 节拍」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-008-linux-tools-peripheral-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本表 R06-008-linux-tools-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 复核）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；通用命令与接口在支持相应内核特性的开发板上复验；PREEMPT_RT 自 Linux 6.12 主线合入，旧内核需 RT 补丁或厂商 RT 内核； 本篇焦点资源 `DT gpio-keys/gpio-leds 节点` 与 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 用于「NO_HZ_IDLE 与 tickless 节拍」的最小复验；Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-008-linux-tools-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜NO_HZ_IDLE 与 tickless 节拍**：DT gpio-keys/gpio-leds 节点；DT interrupt-parent/interrupts；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-008-linux-tools-peripheral-rtos）。
4. **控制器/寄存器/接口设定顺序｜NO_HZ_IDLE 与 tickless 节拍**：内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件复核（本篇 R06-008-linux-tools-peripheral-rtos）。
5. **API/命令与工具链调用｜NO_HZ_IDLE 与 tickless 节拍**：clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；timerfd_create() / timerfd_settime()；代表性命令 `cat /proc/cmdline`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-008-linux-tools-peripheral-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO 输出/输入/上下拉（libgpiod settings）、cyclictest -m -S -p 80 -i 200 -D 60s -h 400 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-linux-tools-peripheral-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-008-linux-tools-peripheral-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon…；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；调度与实时性（调度）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-008-linux-tools-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-008-linux-tools-peripheral-rtos）。
9. **错误码与现场定位｜NO_HZ_IDLE 与 tickless 节拍**：mlockall 失败（RLIMIT_MEMLOCK 太小）；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 和 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-008-linux-tools-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 实时性取决于内核抢占设定（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；切勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO 输出/输入/上下拉（libgpiod settings） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400（本表 R06-008-linux-tools-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-008-linux-tools-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-linux-tools-peripheral-rtos；依据 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验），并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-linux-tools-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | RTOS/中断控制器配置寄存器（NO_HZ_IDLE 与 tickless 节拍） | Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先时钟/复位再配置；查 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与 mlockall 失败（RLIMIT_MEMLOCK 太小）；SDK Linux 6.6 LTS |
| 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | 时钟/复位/外设使能寄存器（NO_HZ_IDLE 与 tickless 节拍） | 不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 先时钟/复位再配置；查 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；SDK Linux 6.6 LTS |
| 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | 看门狗/低功耗配置寄存器（NO_HZ_IDLE 与 tickless 节拍） | 普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 先时钟/复位再配置；查 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；SDK Linux 6.6 LTS |
| 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | 时基/定时器/比较寄存器（NO_HZ_IDLE 与 tickless 节拍） | MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 先时钟/复位再配置；查 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 与 gpiodetect: command not found（安装 libgpiod / gpiod 包）；SDK Linux 6.6 LTS |
| cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | 状态/错误/中断清除标志（NO_HZ_IDLE 与 tickless 节拍） | Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先时钟/复位再配置；查 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） 与 gpioinfo: Permission denied（无 gpio 组/udev 权限）；SDK Linux 6.6 LTS |

## 命令 / 代码片段

```bash
# R06-008 · Linux pinmux/设备树/工具 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Device Tree Compiler（dtc 1.7.x） | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: NO_HZ_IDLE 与 tickless 节拍 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
echo 'verify R06-008 rtos linux-tools done'
```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「NO_HZ_IDLE 与 tickless 节拍」前，先读清 GPIO 输出/输入/上下拉（libgpiod settings） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-008-linux-tools-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-linux-tools-peripheral-rtos）。

## 易错点与边界条件

- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-008-linux-tools-peripheral-rtos 观察项）。
- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本篇 R06-008-linux-tools-peripheral-rtos 观察项）。
- RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）（本篇 R06-008-linux-tools-peripheral-rtos 观察项）。
- 设定边界：GPIO 输出/输入/上下拉（libgpiod settings） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本表 R06-008-linux-tools-peripheral-rtos）。
- 版本边界：R06-008-linux-tools-peripheral-rtos 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-linux-tools-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-linux-tools-peripheral-rtos 迁移前先核对「NO_HZ_IDLE 与 tickless 节拍」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 输出/输入/上下拉（libgpiod settings） 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「NO_HZ_IDLE 与 tickless 节拍」在 GPIO 输出/输入/上下拉（libgpiod settings） 上搭建最小复验，记录 `fdtdump --version 2>/dev/null // true` 的输出，并复核 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 的读回值（R06-008-linux-tools-peripheral-rtos）。
- 任务 B：以 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 作交叉核对，对照 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 与 `RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-linux-tools-peripheral-rtos）。
- 任务 C：构造「cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）」边界场景，按本篇定位步骤排查并用 `trace-cmd --version 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-008-linux-tools-peripheral-rtos）。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本表 R06-008-linux-tools-peripheral-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: NO_HZ_IDLE 与 tickless 节拍 | 域: RTOS 内核与并发 | 焦点: GPIO 输出/输入/上下拉（libgpiod settings）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USB-TTL 调试串口（3.3V TX/RX 交叉共地）；电源（5V/12V 按板卡，独立供电与散热） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / DT gpio-keys/gpio-leds 节点 的复用、电平、调试口与时钟约束 | R06-008-P928 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 13 ms；超时示例 1312 ms | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包）；示例位域 0x60，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-008-R561 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1712 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T918 |
| 保护/恢复与错误项 | 错误示例：isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E561 |
| 复核命令与证据 | `dmesg / grep -i gpio` | Device Tree Compiler（dtc 1.7.x）；保留日志/波形/寄存器读回与版本 | R06-008-C531 |

- 本页核对顺序：USB-TTL 调试串口（3.3V TX/RX 交叉共地） → 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l → isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） → `dmesg / grep -i gpio`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-linux-tools-peripheral-rtos）。
- 本页唯一编号：R06-008-linux-tools-peripheral-rtos-4686；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 DT gpio-keys/gpio-leds 节点（本页 R06-008-linux-tools-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `perf --version` | R06-008-linux-tools-peripheral-rtos-S1-6215 |
| 快照 2（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `trace-cmd --version 2>/dev/null // true` | R06-008-linux-tools-peripheral-rtos-S2-4524 |
| 快照 3（RTOS 内核与并发） | /dev/gpiochipN line（offset/name） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpiodetect --version` | R06-008-linux-tools-peripheral-rtos-S3-1768 |
| 快照 4（RTOS 内核与并发） | GPIO line 名称（DT gpio-line-names） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiodetect` | R06-008-linux-tools-peripheral-rtos-S4-3543 |
| 快照 5（RTOS 内核与并发） | GPIO 输出/输入/上下拉（libgpiod settings） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `gpioinfo` | R06-008-linux-tools-peripheral-rtos-S5-5765 |
| 快照 6（RTOS 内核与并发） | GPIO 边沿事件（rising/falling/both） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `gpioget -c gpiochip0 17` | R06-008-linux-tools-peripheral-rtos-S6-2826 |
| 快照 7（RTOS 内核与并发） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpioset -c gpiochip0 17=1` | R06-008-linux-tools-peripheral-rtos-S7-5940 |
| 快照 8（RTOS 内核与并发） | DT pinctrl 节点（引脚复用/上下拉/驱动） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-008-linux-tools-peripheral-rtos-S8-8358 |
| 快照 9（RTOS 内核与并发） | DT gpio-keys/gpio-leds 节点 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpiomon -c gpiochip0 17` | R06-008-linux-tools-peripheral-rtos-S9-6584 |
| 快照 10（RTOS 内核与并发） | DT interrupt-parent/interrupts | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpionotify -c gpiochip0 17` | R06-008-linux-tools-peripheral-rtos-S10-4567 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-178 PRIO=12 STACK=535 QUEUE=26 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V835 |
| V2 | `TASK=ctrl-691 PRIO=12 STACK=1324 QUEUE=23 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V408 |
| V3 | `TASK=ctrl-371 PRIO=5 STACK=1133 QUEUE=14 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V952 |
| V4 | `TASK=ctrl-964 PRIO=2 STACK=1980 QUEUE=24 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V875 |
| V5 | `TASK=ctrl-301 PRIO=13 STACK=3462 QUEUE=26 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V791 |
| V6 | `TASK=ctrl-232 PRIO=3 STACK=3930 QUEUE=5 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V340 |
| V7 | `TASK=ctrl-602 PRIO=15 STACK=1703 QUEUE=19 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V295 |
| V8 | `TASK=ctrl-874 PRIO=4 STACK=439 QUEUE=3 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V641 |
| V9 | `TASK=ctrl-163 PRIO=8 STACK=3249 QUEUE=8 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V665 |
| V10 | `TASK=ctrl-207 PRIO=2 STACK=2354 QUEUE=9 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V077 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-008-linux-tools-peripheral-rtos）：适用 Device Tree Compiler（dtc 1.7.x），主题「NO_HZ_IDLE 与 tickless 节拍」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-linux-tools-periph-001.md)
- [上一轮同类速查表 R05](./r05-linux-tools-periph-008.md)
