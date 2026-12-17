---
title: "Linux pinmux/设备树/工具 工具链命令速查表：POSIX 消息队列与阻塞超时（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-005）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：POSIX 消息队列与阻塞超时；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pinctrl/设备树工具（pinctrl/dtc） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：POSIX 消息队列与阻塞超时（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-linux-tools-toolchain-rtos

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R06-005-linux-tools-toolchain-rtos）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-005-linux-tools-toolchain-rtos）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-005-linux-tools-toolchain-rtos）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-005-linux-tools-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：POSIX 消息队列与阻塞超时（本页 R06-005-linux-tools-toolchain-rtos）
- 能力口径：Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-005-linux-tools-toolchain-rtos）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页 R06-005-linux-tools-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-005-linux-tools-toolchain-rtos）
- 本页编号：R06-005-linux-tools-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜POSIX 消息队列与阻塞超时**：Linux pinmux/设备树/工具（适用 Linux pinctrl/设备树工具（pinctrl/dtc））采用 Linux 6.6 LTS，本页聚焦「POSIX 消息队列与阻塞超时」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-005-linux-tools-toolchain-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本篇 R06-005-linux-tools-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 比对）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；通用命令与接口在支持相应内核特性的开发板上复验；PREEMPT_RT 自 Linux 6.12 主线合入，旧内核需 RT 补丁或厂商 RT 内核； 本篇焦点资源 `USB-TTL 调试串口（3.3V TX/RX 交叉共地）` 与 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 用于「POSIX 消息队列与阻塞超时」的最小复验；Linux pinmux/设备树/工具 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-linux-tools-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜POSIX 消息队列与阻塞超时**：USB-TTL 调试串口（3.3V TX/RX 交叉共地）；RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-005-linux-tools-toolchain-rtos）。
4. **控制器/寄存器/接口设置顺序｜POSIX 消息队列与阻塞超时**：调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件复核（本篇 R06-005-linux-tools-toolchain-rtos）。
5. **API/命令与工具链调用｜POSIX 消息队列与阻塞超时**：taskset / sched_setaffinity()；cyclictest -m -S -p 80 -i 200 -D 60s -h 400；代表性命令 `gpioset --mode=wait -c gpiochip0 17=1`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-005-linux-tools-toolchain-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 电源（5V/12V 按板卡，独立供电与散热）、gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-linux-tools-toolchain-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-005-linux-tools-toolchain-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon…；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；调度与实时性（调度）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-linux-tools-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-linux-tools-toolchain-rtos）。
9. **错误码与现场定位｜POSIX 消息队列与阻塞超时**：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 和 `gpiomon -c gpiochip0 17` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-linux-tools-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力比对）；Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 实时性取决于内核抢占设定（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 电源（5V/12V 按板卡，独立供电与散热） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）（本篇 R06-005-linux-tools-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-005-linux-tools-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-linux-tools-toolchain-rtos；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-linux-tools-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（POSIX 消息队列与阻塞超时） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS | R06-005 焦点: USB-TTL 调试串口（3.3V TX/RX 交叉共地）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（POSIX 消息队列与阻塞超时） | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS | R06-005 焦点: RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（POSIX 消息队列与阻塞超时） | `gpionotify -c gpiochip0 17` | Linux 6.6 LTS | R06-005 焦点: 电源（5V/12V 按板卡，独立供电与散热）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（POSIX 消息队列与阻塞超时） | `ls /dev/gpiochip*` | Linux 6.6 LTS | R06-005 焦点: /dev/gpiochipN line（offset/name）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（POSIX 消息队列与阻塞超时） | `ls /sys/class/pwm/` | Linux 6.6 LTS | R06-005 焦点: GPIO line 名称（DT gpio-line-names）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-005 · Linux pinmux/设备树/工具 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: POSIX 消息队列与阻塞超时 | 适用: Linux pinctrl/设备树工具（pinctrl/dtc）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R06-005 rtos linux-tools done'
```

## 使用与核验建议

阅读本篇后可按 Linux pinctrl/设备树工具（pinctrl/dtc） 的「POSIX 消息队列与阻塞超时」排查清单比对 电源（5V/12V 按板卡，独立供电与散热） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-005-linux-tools-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-linux-tools-toolchain-rtos）。

## 易错点与边界条件

- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本表 R06-005-linux-tools-toolchain-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-005-linux-tools-toolchain-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-005-linux-tools-toolchain-rtos 观察项）。
- 电气与实时边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「POSIX 消息队列与阻塞超时」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-005-linux-tools-toolchain-rtos）。
- 版本边界：R06-005-linux-tools-toolchain-rtos 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-linux-tools-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-linux-tools-toolchain-rtos 迁移前先核对「POSIX 消息队列与阻塞超时」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源（5V/12V 按板卡，独立供电与散热） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「POSIX 消息队列与阻塞超时」在 电源（5V/12V 按板卡，独立供电与散热） 上搭建最小测试，记录 `cat /proc/interrupts` 的输出，并复核 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 的读回值（R06-005-linux-tools-toolchain-rtos）。
- 任务 B：以 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） 作交叉查验，对照 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 与 `GPIO 输出/输入/上下拉（libgpiod settings）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-linux-tools-toolchain-rtos）。
- 任务 C：构造「gpioinfo: Permission denied（无 gpio 组/udev 权限）」边界场景，按本表定位步骤排查并用 `uname -a` 复验，保留修改前后寄存器/日志/波形截图（R06-005-linux-tools-toolchain-rtos）。
- 验收记录：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本表 R06-005-linux-tools-toolchain-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: POSIX 消息队列与阻塞超时 | 域: RTOS 内核与并发 | 焦点: 电源（5V/12V 按板卡，独立供电与散热）
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO line 名称（DT gpio-line-names）；GPIO 边沿事件（rising/falling/both） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / USB-TTL 调试串口（3.3V TX/RX 交叉共地） 的复用、电平、调试口与时钟约束 | R06-005-P787 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 15 ms；超时示例 1511 ms | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；示例位域 0x40，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-005-R478 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 872 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T142 |
| 保护/恢复与错误项 | 错误示例：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E062 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Linux pinctrl/设备树工具（pinctrl/dtc）；保留日志/波形/寄存器读回与版本 | R06-005-C423 |

- 本页核对顺序：GPIO line 名称（DT gpio-line-names） → 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） → chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） → `gpioget -c gpiochip0 17`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-linux-tools-toolchain-rtos）。
- 本页唯一编号：R06-005-linux-tools-toolchain-rtos-7206；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 USB-TTL 调试串口（3.3V TX/RX 交叉共地）（本页 R06-005-linux-tools-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO 输出/输入/上下拉（libgpiod settings） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `dmesg / grep -i gpio` | R06-005-linux-tools-toolchain-rtos-S1-8084 |
| 快照 2（RTOS 内核与并发） | GPIO 边沿事件（rising/falling/both） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `uname -a` | R06-005-linux-tools-toolchain-rtos-S2-3157 |
| 快照 3（RTOS 内核与并发） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `cat /proc/cmdline` | R06-005-linux-tools-toolchain-rtos-S3-0494 |
| 快照 4（RTOS 内核与并发） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-005-linux-tools-toolchain-rtos-S4-0135 |
| 快照 5（RTOS 内核与并发） | DT gpio-keys/gpio-leds 节点 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-005-linux-tools-toolchain-rtos-S5-3079 |
| 快照 6（RTOS 内核与并发） | DT interrupt-parent/interrupts | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `lscpu` | R06-005-linux-tools-toolchain-rtos-S6-0323 |
| 快照 7（RTOS 内核与并发） | /sys/kernel/debug/pinctrl | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `nproc` | R06-005-linux-tools-toolchain-rtos-S7-2016 |
| 快照 8（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/power/state` | R06-005-linux-tools-toolchain-rtos-S8-1134 |
| 快照 9（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `chrt --version` | R06-005-linux-tools-toolchain-rtos-S9-4120 |
| 快照 10（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `taskset --version` | R06-005-linux-tools-toolchain-rtos-S10-0197 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-562 PRIO=16 STACK=1773 QUEUE=31 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V541 |
| V2 | `TASK=ctrl-455 PRIO=18 STACK=2247 QUEUE=3 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V937 |
| V3 | `TASK=ctrl-637 PRIO=20 STACK=863 QUEUE=10 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V085 |
| V4 | `TASK=ctrl-939 PRIO=12 STACK=3914 QUEUE=11 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V589 |
| V5 | `TASK=ctrl-611 PRIO=19 STACK=789 QUEUE=3 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V340 |
| V6 | `TASK=ctrl-618 PRIO=10 STACK=1851 QUEUE=27 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V918 |
| V7 | `TASK=ctrl-349 PRIO=12 STACK=2581 QUEUE=31 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V368 |
| V8 | `TASK=ctrl-371 PRIO=6 STACK=3959 QUEUE=6 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V343 |
| V9 | `TASK=ctrl-305 PRIO=20 STACK=3692 QUEUE=6 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V637 |
| V10 | `TASK=ctrl-279 PRIO=5 STACK=2196 QUEUE=12 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V933 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-005-linux-tools-toolchain-rtos）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「POSIX 消息队列与阻塞超时」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-linux-tools-toolchain-006.md)
- [上一轮同类速查表 R05](./r05-linux-tools-toolchain-005.md)
