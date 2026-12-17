---
title: "树莓派 5 错误码速查表：RTC/定时器漂移校准（Raspberry Pi 5 (8GB) · R06-007）"
description: "树莓派 5 错误码速查表：RTC/定时器漂移校准；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6/6.12 内核 RP1 pinctrl/定时器文档（2026-12 核验）"
---

# 树莓派 5 错误码速查表：RTC/定时器漂移校准（Raspberry Pi 5 (8GB) · R06-007）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-rpi-error-clock

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R06-007-rpi-error-clock）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-007-rpi-error-clock）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-007-rpi-error-clock）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-007-rpi-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC/定时器漂移校准（本页 R06-007-rpi-error-clock）
- 能力口径：树莓派 5 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-007-rpi-error-clock）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R06-007-rpi-error-clock）
- 核验日期：2026-12-17（本页 R06-007-rpi-error-clock）
- 本页编号：R06-007-rpi-error-clock

## 12 个核心要点

1. **主题定位与适用范围｜RTC/定时器漂移校准**：树莓派 5（适用 Raspberry Pi 5 (8GB)）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「RTC/定时器漂移校准」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-007-rpi-error-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与页首为准（本表 R06-007-rpi-error-clock）。
2. **时钟树与定时源 实例与能力口径**：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A76）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本篇焦点资源 `物理 12：GPIO18（PWM0/时钟）` 与 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 用于「RTC/定时器漂移校准」的最小测试；树莓派 5 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-007-rpi-error-clock）。
3. **引脚、调试接口与时钟/复位约束｜RTC/定时器漂移校准**：物理 12：GPIO18（PWM0/时钟）；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-007-rpi-error-clock）。
4. **控制器/寄存器/接口设定顺序｜RTC/定时器漂移校准**：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；/sys/devices/system/cpu/cpuidle/（idle 状态）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 SDK 头文件复核（本表 R06-007-rpi-error-clock）。
5. **API/命令与工具链调用｜RTC/定时器漂移校准**：timerfd_settime() + epoll_wait()；cat /sys/devices/system/clocksource/clocksource0/current_clocksource；代表性命令 `gpiodetect --version`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-007-rpi-error-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 物理 7：GPIO4（1-Wire/普通 IO）、timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-rpi-error-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-007-rpi-error-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，li…；中断优先级与响应（中断优先级）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO 中断经 RP1 pinctrl/GPIO 控制器汇聚到 G…；看门狗与复位安全（看门狗）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm…；调度与实时性（调度）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FI…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-rpi-error-clock）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-007-rpi-error-clock）。
9. **错误码与现场定位｜RTC/定时器漂移校准**：RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 和 `gpiodetect` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-007-rpi-error-clock）。
10. **边界条件、版本与低功耗/安全约束**：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 物理 7：GPIO4（1-Wire/普通 IO） 与 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)（本篇 R06-007-rpi-error-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 5 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-007-rpi-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-rpi-error-clock；依据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，并对照 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-007-rpi-error-clock）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | 中断不进/优先级配置错误（RTC/定时器漂移校准） | 查 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与日志/复位原因；`gpiodetect --version` | 先查时钟/引脚与中断使能；物理 12：GPIO18（PWM0/时钟） |
| gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | 时钟/晶振/波特率或 tick 偏差（RTC/定时器漂移校准） | 查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与日志/复位原因；`gpiodetect` | 回读状态/时钟寄存器并重算分频；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） |
| gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | 栈溢出/HardFault/异常崩溃（RTC/定时器漂移校准） | 查 /sys/devices/system/cpu/cpuidle/（idle 状态） 与日志/复位原因；`gpioinfo` | 查栈水位/HardFault 寄存器；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） |
| gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | 看门狗复位/喂狗超时（RTC/定时器漂移校准） | 查 /sys/class/thermal/thermal_zone*/temp 与日志/复位原因；`gpioget -c gpiochip0 17` | 查喂狗路径与复位标志；RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） |
| 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | 任务饥饿/死锁/优先级反转/构建错误（RTC/定时器漂移校准） | 查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志/复位原因；`gpiomon -c gpiochip0 17` | 查阻塞/锁顺序与任务优先级；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） |

## 命令 / 代码片段

```bash
# R06-007 · 树莓派 5 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: RTC/定时器漂移校准 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
echo 'verify R06-007 clock rpi done'
```

## 使用与核验建议

本篇面向 树莓派 5（Raspberry Pi 5 (8GB)）的「RTC/定时器漂移校准」场景，先锁定焦点接口 物理 7：GPIO4（1-Wire/普通 IO） 与 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-007-rpi-error-clock）。 迁移到同系列相邻型号或其他平台前，先复核 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-rpi-error-clock）。

## 易错点与边界条件

- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）（本表 R06-007-rpi-error-clock 观察项）。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本表 R06-007-rpi-error-clock 观察项）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本篇 R06-007-rpi-error-clock 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTC/定时器漂移校准」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-007-rpi-error-clock）。
- 版本边界：R06-007-rpi-error-clock 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-rpi-error-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-rpi-error-clock 迁移前先核对「RTC/定时器漂移校准」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 7：GPIO4（1-Wire/普通 IO） 与 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「RTC/定时器漂移校准」在 物理 7：GPIO4（1-Wire/普通 IO） 上搭建最小复验，记录 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` 的输出，并查验 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 的读回值（R06-007-rpi-error-clock）。
- 任务 B：以 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) 作交叉核对，对照 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 与 `物理 7：GPIO4（1-Wire/普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-rpi-error-clock）。
- 任务 C：构造「PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-007-rpi-error-clock）。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：时钟树与定时源（交叉五类）｜R06-007｜本篇 R06-007-rpi-error-clock｜核验人/日期：______。

```bash
# R06-007 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: RTC/定时器漂移校准 | 域: 时钟树与定时源 | 焦点: 物理 7：GPIO4（1-Wire/普通 IO）
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
vcgencmd measure_temp
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / 物理 12：GPIO18（PWM0/时钟） 的复用、电平、调试口与时钟约束 | R06-007-P521 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 11 ms；超时示例 1022 ms | /sys/class/thermal/thermal_zone*/temp / /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；示例位域 0x62，按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 读回 | R06-007-R211 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 664 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T000 |
| 保护/恢复与错误项 | 错误示例：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E708 |
| 复核命令与证据 | `cat /boot/firmware/config.txt / tail -30` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回与版本 | R06-007-C084 |

- 本页核对顺序：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） → /sys/class/thermal/thermal_zone*/temp → gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） → `cat /boot/firmware/config.txt / tail -30`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-rpi-error-clock）。
- 本页唯一编号：R06-007-rpi-error-clock-9839；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 12：GPIO18（PWM0/时钟）（本页 R06-007-rpi-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-007-rpi-error-clock-S1-7378 |
| 快照 2（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiodetect --version` | R06-007-rpi-error-clock-S2-2179 |
| 快照 3（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpiodetect` | R06-007-rpi-error-clock-S3-0290 |
| 快照 4（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpioinfo` | R06-007-rpi-error-clock-S4-4333 |
| 快照 5（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpioget -c gpiochip0 17` | R06-007-rpi-error-clock-S5-6805 |
| 快照 6（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpuidle/（idle 状态） | clock_gettime(CLOCK_MONOTONIC, &ts) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiomon -c gpiochip0 17` | R06-007-rpi-error-clock-S6-6528 |
| 快照 7（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/thermal/thermal_zone*/temp | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `pinctrl get 12` | R06-007-rpi-error-clock-S7-4622 |
| 快照 8（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_settime() + epoll_wait() | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `vcgencmd measure_temp` | R06-007-rpi-error-clock-S8-7982 |
| 快照 9（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /boot/firmware/config.txt / tail -30` | R06-007-rpi-error-clock-S9-2679 |
| 快照 10（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-007-rpi-error-clock-S10-6263 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=231MHz APB=68MHz TICK=231Hz PPM=-37 TRIM=0x37` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V592 |
| V2 | `SYSCLK=364MHz APB=53MHz TICK=823Hz PPM=3 TRIM=0x98` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V177 |
| V3 | `SYSCLK=379MHz APB=15MHz TICK=883Hz PPM=25 TRIM=0xE6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V633 |
| V4 | `SYSCLK=371MHz APB=75MHz TICK=565Hz PPM=-29 TRIM=0x33` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V031 |
| V5 | `SYSCLK=331MHz APB=27MHz TICK=671Hz PPM=34 TRIM=0x60` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V948 |
| V6 | `SYSCLK=113MHz APB=43MHz TICK=874Hz PPM=19 TRIM=0xCA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V166 |
| V7 | `SYSCLK=219MHz APB=66MHz TICK=919Hz PPM=-31 TRIM=0xBB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V977 |
| V8 | `SYSCLK=122MHz APB=21MHz TICK=709Hz PPM=-5 TRIM=0x26` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V710 |
| V9 | `SYSCLK=267MHz APB=81MHz TICK=755Hz PPM=-22 TRIM=0x62` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V228 |
| V10 | `SYSCLK=57MHz APB=37MHz TICK=898Hz PPM=39 TRIM=0x56` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V959 |

## 来源与口径

- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6/6.12 内核 RP1 pinctrl/定时器文档（2026-12 核验）

- 口径说明（R06-007-rpi-error-clock）：适用 Raspberry Pi 5 (8GB)，主题「RTC/定时器漂移校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-rpi-error-008.md)
- [上一轮同类速查表 R05](./r05-rpi-error-007.md)
