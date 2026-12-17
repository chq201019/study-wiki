---
title: "全志 D1 移植/验证速查表：从 树莓派 5 迁到 全志 D1——RTC 时钟源 LSE 与 LSI 校准（树莓派 5 → 全志 D1 · R06-008）"
description: "全志 D1 移植/验证速查表：从 树莓派 5 迁到 全志 D1——RTC 时钟源 LSE 与 LSI 校准；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → 全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 全志 D1 移植/验证速查表：从 树莓派 5 迁到 全志 D1——RTC 时钟源 LSE 与 LSI 校准（树莓派 5 → 全志 D1 · R06-008）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-allwinner-porting-clock

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R06-008-allwinner-porting-clock）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-008-allwinner-porting-clock）
- 存储与 SDK：512 MB–1 GB DDR3；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R06-008-allwinner-porting-clock）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-008-allwinner-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准（本页 R06-008-allwinner-porting-clock）
- 源平台口径：树莓派 5 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-008-allwinner-porting-clock）
- 目标平台口径：全志 D1 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-008-allwinner-porting-clock）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R06-008-allwinner-porting-clock）
- 核验日期：2026-12-17（本页 R06-008-allwinner-porting-clock）
- 本页编号：R06-008-allwinner-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 5 平台迁到 全志 D1 平台**：本页比较 树莓派 5 与 全志 D1 在「RTC 时钟源 LSE 与 LSI 校准」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-008-allwinner-porting-clock；源 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK/RTOS 基线 Tina Linux，源文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt），目标文档 Allwinner D1 Datasheet 与 User Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-008-allwinner-porting-clock）。
2. **源/目标能力口径总览**：树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；全志 D1：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 物理 7：GPIO4（1-Wire/普通 IO） 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 分别来自源/目标，逐项查明后再动手改写（本篇 R06-008-allwinner-porting-clock）。
3. **引脚/调试/电平/供电对照**：树莓派 5：GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）；RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）；全志 D1：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-008-allwinner-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：树莓派 5：/sys/devices/system/cpu/cpuidle/（idle 状态）；/sys/class/thermal/thermal_zone*/temp；全志 D1：/sys/devices/system/cpu/cpuidle/（idle 状态）；/sys/class/thermal/thermal_zone*/temp；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Allwinner D1 Datasheet 与 User Manual 和 SDK 头文件为准（本表 R06-008-allwinner-porting-clock）。
5. **API/命令/工具链迁移**：树莓派 5：timerfd_settime() + epoll_wait()；cat /sys/devices/system/clocksource/clocksource0/current_clocksource；命令 `echo verify`；全志 D1：timerfd_settime() + epoll_wait()；cat /sys/devices/system/clocksource/clocksource0/current_clocksource；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-008-allwinner-porting-clock）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：树莓派 5：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；全志 D1：Allwinner D1（RISC-V 单核 C906） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-008-allwinner-porting-clock 定位码；先按 评审与测试时重点看 物理 7：GPIO4（1-Wire/普通 IO） 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-008-allwinner-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；全志 D1 Allwinner D1（RISC-V 单核 C906） 运行 Tina Linux / mainline Linux …；中断优先级与响应（中断优先级）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；全志 D1 Allwinner D1（RISC-V 单核 C906） 中断体系：Linux GPIO 中断：设备树 interrup…；看门狗与复位安全（看门狗）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watch…；全志 D1 Allwinner D1（RISC-V 单核 C906） 看门狗：Linux watchdog 子系统 /dev/wat…；调度与实时性（调度）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；全志 D1 Allwinner D1（RISC-V 单核 C906） 的调度与实时性：Linux CFS（SCHED_OTHER）负…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-008-allwinner-porting-clock）。
8. **模块接线与电源/保护迁移**：树莓派 5：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；全志 D1：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-008-allwinner-porting-clock）。
9. **错误码/日志定位与失败回退**：树莓派 5：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）；时钟源切换失败或采用低精度 jiffies 导致定时抖动；全志 D1：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）；时钟源切换失败或采用低精度 jiffies 导致定时抖动；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-008-allwinner-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 5：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；全志 D1：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Allwinner D1 Datasheet 与 User Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-008-allwinner-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 全志 D1 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 树莓派 5 与 全志 D1 两侧版本、实测值与遗留差异（本篇 R06-008-allwinner-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-008-allwinner-porting-clock；源侧 树莓派 5 根据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，目标侧 全志 D1 根据 Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-008-allwinner-porting-clock）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | 全志 D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | 全志 D1：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | 按「RTC 时钟源 LSE 与 LSI 校准」逐项改写并回归；先对照 树莓派 5 与 全志 D1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 控制器/寄存器/中断优先级 | 树莓派 5：/sys/devices/system/cpu/cpuidle/（idle 状态） | 全志 D1：/sys/devices/system/cpu/cpuidle/（idle 状态） | 按「RTC 时钟源 LSE 与 LSI 校准」逐项改写并回归；先对照 树莓派 5 与 全志 D1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| RTOS API/命令/工具链 | 树莓派 5：timerfd_settime() + epoll_wait() | 全志 D1：timerfd_settime() + epoll_wait() | 按「RTC 时钟源 LSE 与 LSI 校准」逐项改写并回归；先对照 树莓派 5 与 全志 D1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 错误码/喂狗/日志定位 | 树莓派 5：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | 全志 D1：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | 按「RTC 时钟源 LSE 与 LSI 校准」逐项改写并回归；先对照 树莓派 5 与 全志 D1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 验证/回归/迁移清单 | 树莓派 5：gpiodetect --version | 全志 D1：gpiodetect | 按「RTC 时钟源 LSE 与 LSI 校准」逐项改写并回归；先对照 树莓派 5 与 全志 D1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
# R06-008 · 树莓派 5 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
vcgencmd measure_temp
cat /boot/firmware/config.txt | tail -30
echo 'verify R06-008 clock rpi done'
```

### 全志 D1 侧片段

```bash
# R06-008 · 全志 D1 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 'verify R06-008 clock allwinner done'
```

## 使用与核验建议

本篇面向 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「RTC 时钟源 LSE 与 LSI 校准」场景，先锁定焦点接口 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-008-allwinner-porting-clock）。 本页给出从 树莓派 5 平台迁到 全志 D1 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-allwinner-porting-clock）。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本篇 R06-008-allwinner-porting-clock 观察项）。
- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）（本表 R06-008-allwinner-porting-clock 观察项）。
- 时钟源切换失败或采用低精度 jiffies 导致定时抖动（本表 R06-008-allwinner-porting-clock 观察项）。
- 设定边界：PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 对照复位值与保留位（本篇 R06-008-allwinner-porting-clock）。
- 版本边界：R06-008-allwinner-porting-clock 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-allwinner-porting-clock）。

## 从 树莓派 5 平台迁到 全志 D1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 全志 D1 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 的目标接口差异（R06-008-allwinner-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/devices/system/cpu/cpuidle/（idle 状态） 改写为目标侧 /sys/devices/system/cpu/cpuidle/（idle 状态），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-008-allwinner-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 timerfd_settime() + epoll_wait() 改写为目标侧 timerfd_settime() + epoll_wait()，重写任务/队列/信号量/定时器/中断/看门狗与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 的错误恢复（R06-008-allwinner-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiodetect` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-008-allwinner-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 全志 D1 版本、实测数据与遗留差异（R06-008-allwinner-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「RTC 时钟源 LSE 与 LSI 校准」在 PWM 复用引脚（pwm0/pwmX，按板级 DT） 上搭建最小复验，记录 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` 的输出，并比对 `/sys/class/thermal/thermal_zone*/temp` 的读回值（R06-008-allwinner-porting-clock）。
- 任务 B：以 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 作交叉核对，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-allwinner-porting-clock）。
- 任务 C：构造「RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图（R06-008-allwinner-porting-clock）。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：时钟树与定时源（交叉五类）｜R06-008｜本表 R06-008-allwinner-porting-clock｜核验人/日期：______。

```bash
# R06-008 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 域: 时钟树与定时源 | 焦点: PWM 复用引脚（pwm0/pwmX，按板级 DT）
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PWM 复用引脚（pwm0/pwmX，按板级 DT）；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/cpu/cpuidle/（idle 状态） / PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-008-P416 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 13 ms；超时示例 1916 ms | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；示例位域 0x4D，按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 读回 | R06-008-R871 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1234 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T390 |
| 保护/恢复与错误项 | 错误示例：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E944 |
| 复核命令与证据 | `echo 0 > /sys/class/pwm/pwmchip0/export` | 树莓派 5 → 全志 D1；保留日志/波形/寄存器读回与版本 | R06-008-C667 |

- 本页核对顺序：PWM 复用引脚（pwm0/pwmX，按板级 DT） → /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state → pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） → `echo 0 > /sys/class/pwm/pwmchip0/export`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-allwinner-porting-clock）。
- 本页唯一编号：R06-008-allwinner-porting-clock-1761；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）（本页 R06-008-allwinner-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_settime() + epoll_wait() | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-008-allwinner-porting-clock-S1-3538 |
| 快照 2（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpiodetect` | R06-008-allwinner-porting-clock-S2-0585 |
| 快照 3（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cpupower frequency-info / cpufreq-set（按发行版安装） | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioinfo` | R06-008-allwinner-porting-clock-S3-5299 |
| 快照 4（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpioget -c gpiochip0 6` | R06-008-allwinner-porting-clock-S4-7226 |
| 快照 5（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioset -c gpiochip0 6=1` | R06-008-allwinner-porting-clock-S5-9074 |
| 快照 6（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | clock_gettime(CLOCK_MONOTONIC, &ts) | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpiomon -c gpiochip0 6` | R06-008-allwinner-porting-clock-S6-8799 |
| 快照 7（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-008-allwinner-porting-clock-S7-5378 |
| 快照 8（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | timerfd_settime() + epoll_wait() | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `ls /sys/class/pwm/` | R06-008-allwinner-porting-clock-S8-7317 |
| 快照 9（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-008-allwinner-porting-clock-S9-6273 |
| 快照 10（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cpupower frequency-info / cpufreq-set（按发行版安装） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-008-allwinner-porting-clock-S10-6926 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=282MHz APB=96MHz TICK=661Hz PPM=26 TRIM=0x72` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V092 |
| V2 | `SYSCLK=372MHz APB=33MHz TICK=826Hz PPM=-27 TRIM=0x5C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V386 |
| V3 | `SYSCLK=409MHz APB=18MHz TICK=313Hz PPM=9 TRIM=0x33` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V899 |
| V4 | `SYSCLK=274MHz APB=45MHz TICK=409Hz PPM=-5 TRIM=0x2B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V653 |
| V5 | `SYSCLK=61MHz APB=51MHz TICK=675Hz PPM=18 TRIM=0x56` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V498 |
| V6 | `SYSCLK=257MHz APB=47MHz TICK=558Hz PPM=-25 TRIM=0x09` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V541 |
| V7 | `SYSCLK=323MHz APB=20MHz TICK=435Hz PPM=16 TRIM=0x9C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V734 |
| V8 | `SYSCLK=106MHz APB=77MHz TICK=676Hz PPM=-35 TRIM=0x4D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V059 |
| V9 | `SYSCLK=383MHz APB=48MHz TICK=705Hz PPM=-14 TRIM=0x7C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V950 |
| V10 | `SYSCLK=424MHz APB=77MHz TICK=486Hz PPM=19 TRIM=0x0B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V990 |

## 来源与口径

- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-008-allwinner-porting-clock）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「RTC 时钟源 LSE 与 LSI 校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-allwinner-porting-009.md)
- [上一轮同类速查表 R05](./r05-allwinner-porting-008.md)
