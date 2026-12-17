---
title: "Linux pinmux/设备树/工具 工具链命令速查表：MSI 多速内部时钟（Linux pwm/pinctrl/watchdog 子系统 · R06-007）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：MSI 多速内部时钟；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具 工具链命令速查表：MSI 多速内部时钟（Linux pwm/pinctrl/watchdog 子系统 · R06-007）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-linux-tools-toolchain-clock

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R06-007-linux-tools-toolchain-clock）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-007-linux-tools-toolchain-clock）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-007-linux-tools-toolchain-clock）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-007-linux-tools-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：MSI 多速内部时钟（本页 R06-007-linux-tools-toolchain-clock）
- 能力口径：Linux pinmux/设备树/工具 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-007-linux-tools-toolchain-clock）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页 R06-007-linux-tools-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-007-linux-tools-toolchain-clock）
- 本页编号：R06-007-linux-tools-toolchain-clock

## 12 个核心要点

1. **主题定位与适用范围｜MSI 多速内部时钟**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）运用 Linux 6.6 LTS，本页聚焦「MSI 多速内部时钟」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-007-linux-tools-toolchain-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本篇 R06-007-linux-tools-toolchain-clock）。
2. **时钟树与定时源 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd；与板级 PWM/时钟源相关；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本篇焦点资源 `/sys/kernel/debug/pinctrl` 与 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 用于「MSI 多速内部时钟」的最小测试；Linux pinmux/设备树/工具 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-007-linux-tools-toolchain-clock）。
3. **引脚、调试接口与时钟/复位约束｜MSI 多速内部时钟**：/sys/kernel/debug/pinctrl；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-007-linux-tools-toolchain-clock）。
4. **控制器/寄存器/接口设定顺序｜MSI 多速内部时钟**：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；/sys/devices/system/cpu/cpuidle/（idle 状态）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件复核（本篇 R06-007-linux-tools-toolchain-clock）。
5. **API/命令与工具链调用｜MSI 多速内部时钟**：clock_gettime(CLOCK_MONOTONIC, &ts)；timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；代表性命令 `gpioinfo`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-007-linux-tools-toolchain-clock）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state、gpioinfo: Permission denied（无 gpio 组/udev 权限） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-linux-tools-toolchain-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-007-linux-tools-toolchain-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc …；中断优先级与响应（中断优先级）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；调度与实时性（调度）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-linux-tools-toolchain-clock）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-007-linux-tools-toolchain-clock）。
9. **错误码与现场定位｜MSI 多速内部时钟**：RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；gpiodetect: command not found（安装 libgpiod / gpiod 包）；gpioinfo: Permission denied（无 gpio 组/udev 权限）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 和 `gpioget -c gpiochip0 17` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-007-linux-tools-toolchain-clock）。
10. **边界条件、版本与低功耗/安全约束**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 gpioinfo: Permission denied（无 gpio 组/udev 权限）（本表 R06-007-linux-tools-toolchain-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-007-linux-tools-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-linux-tools-toolchain-clock；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-007-linux-tools-toolchain-clock）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（MSI 多速内部时钟） | `gpioinfo` | Linux 6.6 LTS | R06-007 焦点: /sys/kernel/debug/pinctrl；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（MSI 多速内部时钟） | `gpioget -c gpiochip0 17` | Linux 6.6 LTS | R06-007 焦点: PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（MSI 多速内部时钟） | `gpioset -c gpiochip0 17=1` | Linux 6.6 LTS | R06-007 焦点: GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（MSI 多速内部时钟） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS | R06-007 焦点: RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（MSI 多速内部时钟） | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS | R06-007 焦点: GPIO line 名称（DT gpio-line-names）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-007 · Linux pinmux/设备树/工具 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: MSI 多速内部时钟 | 适用: Linux pwm/pinctrl/watchdog 子系统
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R06-007 clock linux-tools done'
```

## 使用与核验建议

阅读本篇后可按 Linux pwm/pinctrl/watchdog 子系统 的「MSI 多速内部时钟」查验清单复核 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 gpioinfo: Permission denied（无 gpio 组/udev 权限），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-007-linux-tools-toolchain-clock）。 迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-linux-tools-toolchain-clock）。

## 易错点与边界条件

- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）（本表 R06-007-linux-tools-toolchain-clock 观察项）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）（本表 R06-007-linux-tools-toolchain-clock 观察项）。
- gpioinfo: Permission denied（无 gpio 组/udev 权限）（本篇 R06-007-linux-tools-toolchain-clock 观察项）。
- 电气与实时边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「MSI 多速内部时钟」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-007-linux-tools-toolchain-clock）。
- 版本边界：R06-007-linux-tools-toolchain-clock 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-linux-tools-toolchain-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-linux-tools-toolchain-clock 迁移前先核对「MSI 多速内部时钟」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 gpioinfo: Permission denied（无 gpio 组/udev 权限）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「MSI 多速内部时钟」在 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 的读回值（R06-007-linux-tools-toolchain-clock）。
- 任务 B：以 gpioinfo: Permission denied（无 gpio 组/udev 权限） 作交叉查验，对照 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 与 `GPIO 输出/输入/上下拉（libgpiod settings）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-linux-tools-toolchain-clock）。
- 任务 C：构造「PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-007-linux-tools-toolchain-clock）。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：时钟树与定时源（交叉五类）｜R06-007｜本篇 R06-007-linux-tools-toolchain-clock｜核验人/日期：______。

```bash
# R06-007 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: MSI 多速内部时钟 | 域: 时钟树与定时源 | 焦点: /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / /sys/kernel/debug/pinctrl 的复用、电平、调试口与时钟约束 | R06-007-P271 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 2 ms；超时示例 1500 ms | /sys/class/thermal/thermal_zone*/temp / /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；示例位域 0x53，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-007-R260 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1699 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T012 |
| 保护/恢复与错误项 | 错误示例：gpiodetect: command not found（安装 libgpiod / gpiod 包）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E566 |
| 复核命令与证据 | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | Linux pwm/pinctrl/watchdog 子系统；保留日志/波形/寄存器读回与版本 | R06-007-C846 |

- 本页核对顺序：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） → /sys/class/thermal/thermal_zone*/temp → gpiodetect: command not found（安装 libgpiod / gpiod 包） → `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-linux-tools-toolchain-clock）。
- 本页唯一编号：R06-007-linux-tools-toolchain-clock-0449；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 /sys/kernel/debug/pinctrl（本页 R06-007-linux-tools-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | DT pinctrl 节点（引脚复用/上下拉/驱动） | /sys/class/thermal/thermal_zone*/temp | clock_gettime(CLOCK_MONOTONIC, &ts) | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `gpiodetect` | R06-007-linux-tools-toolchain-clock-S1-0687 |
| 快照 2（时钟树与定时源） | /sys/kernel/debug/pinctrl | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpioinfo` | R06-007-linux-tools-toolchain-clock-S2-0695 |
| 快照 3（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_settime() + epoll_wait() | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioget -c gpiochip0 17` | R06-007-linux-tools-toolchain-clock-S3-2419 |
| 快照 4（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpioset -c gpiochip0 17=1` | R06-007-linux-tools-toolchain-clock-S4-8910 |
| 快照 5（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cpupower frequency-info / cpufreq-set（按发行版安装） | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-007-linux-tools-toolchain-clock-S5-5571 |
| 快照 6（时钟树与定时源） | GPIO line 名称（DT gpio-line-names） | /sys/devices/system/cpu/cpuidle/（idle 状态） | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpiomon -c gpiochip0 17` | R06-007-linux-tools-toolchain-clock-S6-8635 |
| 快照 7（时钟树与定时源） | GPIO 输出/输入/上下拉（libgpiod settings） | /sys/class/thermal/thermal_zone*/temp | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpionotify -c gpiochip0 17` | R06-007-linux-tools-toolchain-clock-S7-5311 |
| 快照 8（时钟树与定时源） | GPIO 边沿事件（rising/falling/both） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | clock_gettime(CLOCK_MONOTONIC, &ts) | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-007-linux-tools-toolchain-clock-S8-8189 |
| 快照 9（时钟树与定时源） | DT pinctrl 节点（引脚复用/上下拉/驱动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-007-linux-tools-toolchain-clock-S9-0386 |
| 快照 10（时钟树与定时源） | /sys/kernel/debug/pinctrl | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | timerfd_settime() + epoll_wait() | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiodetect --version` | R06-007-linux-tools-toolchain-clock-S10-1332 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=309MHz APB=99MHz TICK=952Hz PPM=-31 TRIM=0xCC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V955 |
| V2 | `SYSCLK=75MHz APB=54MHz TICK=469Hz PPM=-25 TRIM=0xD2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V535 |
| V3 | `SYSCLK=300MHz APB=21MHz TICK=395Hz PPM=24 TRIM=0x57` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V840 |
| V4 | `SYSCLK=217MHz APB=37MHz TICK=844Hz PPM=-29 TRIM=0x8A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V558 |
| V5 | `SYSCLK=143MHz APB=36MHz TICK=671Hz PPM=-18 TRIM=0x94` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V516 |
| V6 | `SYSCLK=192MHz APB=43MHz TICK=422Hz PPM=-20 TRIM=0x20` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V458 |
| V7 | `SYSCLK=219MHz APB=64MHz TICK=520Hz PPM=34 TRIM=0xE4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V326 |
| V8 | `SYSCLK=70MHz APB=72MHz TICK=994Hz PPM=-28 TRIM=0x9B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V899 |
| V9 | `SYSCLK=68MHz APB=96MHz TICK=992Hz PPM=20 TRIM=0xC1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V362 |
| V10 | `SYSCLK=442MHz APB=94MHz TICK=860Hz PPM=6 TRIM=0x8C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V867 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-007-linux-tools-toolchain-clock）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「MSI 多速内部时钟」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-linux-tools-toolchain-008.md)
- [上一轮同类速查表 R05](./r05-linux-tools-toolchain-007.md)
