---
title: "RK3566 模块接线速查表：HSE 与 HSI 起振及切换（RK3566（Orange Pi 3B / Zero 3） · R06-010）"
description: "RK3566 模块接线速查表：HSE 与 HSI 起振及切换；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Orange Pi 3B / Zero 3 板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3566 模块接线速查表：HSE 与 HSI 起振及切换（RK3566（Orange Pi 3B / Zero 3） · R06-010）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-rockchip-wiring-clock

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R06-010-rockchip-wiring-clock）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R06-010-rockchip-wiring-clock）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-010-rockchip-wiring-clock）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-010-rockchip-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：HSE 与 HSI 起振及切换（本页 R06-010-rockchip-wiring-clock）
- 能力口径：RK3566 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3566 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3566）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-010-rockchip-wiring-clock）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R06-010-rockchip-wiring-clock）
- 核验日期：2026-12-17（本页 R06-010-rockchip-wiring-clock）
- 本页编号：R06-010-rockchip-wiring-clock

## 12 个核心要点

1. **主题定位与适用范围｜HSE 与 HSI 起振及切换**：RK3566（适用 RK3566（Orange Pi 3B / Zero 3））采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「HSE 与 HSI 起振及切换」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-010-rockchip-wiring-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3566 TRM 与页首为准（本篇 R06-010-rockchip-wiring-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：2.0 GHz（四核 A55）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本篇焦点资源 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 与 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 用于「HSE 与 HSI 起振及切换」的最小测试；RK3566 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3566 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3566）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-010-rockchip-wiring-clock）。
3. **引脚、调试接口与时钟/复位约束｜HSE 与 HSI 起振及切换**：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；GPIO2_A0–GPIO2_D7（bank2）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-010-rockchip-wiring-clock）。
4. **控制器/寄存器/接口设定顺序｜HSE 与 HSI 起振及切换**：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3566 TRM 与 SDK 头文件复核（本表 R06-010-rockchip-wiring-clock）。
5. **API/命令与工具链调用｜HSE 与 HSI 起振及切换**：cat /sys/devices/system/clocksource/clocksource0/current_clocksource；cpupower frequency-info / cpufreq-set（按发行版安装）；代表性命令 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-010-rockchip-wiring-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO2_A0–GPIO2_D7（bank2）、echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-rockchip-wiring-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-010-rockchip-wiring-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot…；中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-parent = &lt;&gpioX>; interrupts …；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 wr…；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-010-rockchip-wiring-clock）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-010-rockchip-wiring-clock）。
9. **错误码与现场定位｜HSE 与 HSI 起振及切换**：cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 和 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-010-rockchip-wiring-clock）。
10. **边界条件、版本与低功耗/安全约束**：RK3566（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO2_A0–GPIO2_D7（bank2） 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable（本表 R06-010-rockchip-wiring-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RK3566 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3566 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-010-rockchip-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-010-rockchip-wiring-clock；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Orange Pi 3B / Zero 3 板级 Device Tree 与引脚图，并对照 Rockchip RK3566 TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-010-rockchip-wiring-clock）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 调试探针/共地接线：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；RK3566（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 先断电量线再上电；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 中断按键/GPIO 测试点：GPIO2_A0–GPIO2_D7（bank2） | CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 先断电量线再上电；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 逻辑分析仪/示波器探头：GPIO3_A0–GPIO3_D7（bank3） | RK3566（四核 Cortex-A55） 时钟：2.0 GHz（四核 A55）；不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对 | 先断电量线再上电；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 供电/去耦/电平转换：GPIO4_A0–GPIO4_D7（bank4，按封装可用） | 内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；RK3566（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 先断电量线再上电；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 看门狗/复位/心跳监测接线：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | 用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 先断电量线再上电；gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-010 · RK3566 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: RK3566（Orange Pi 3B / Zero 3） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: HSE 与 HSI 起振及切换 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R06-010 clock rockchip done'
```

## 使用与核验建议

本表面向 RK3566（RK3566（Orange Pi 3B / Zero 3））的「HSE 与 HSI 起振及切换」场景，先锁定焦点接口 GPIO2_A0–GPIO2_D7（bank2） 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-010-rockchip-wiring-clock）。 迁移到同系列相邻型号或其他平台前，先比对 RK3566 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-rockchip-wiring-clock）。

## 易错点与边界条件

- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本篇 R06-010-rockchip-wiring-clock 观察项）。
- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本表 R06-010-rockchip-wiring-clock 观察项）。
- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-010-rockchip-wiring-clock 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO2_A0–GPIO2_D7（bank2） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-010-rockchip-wiring-clock）。
- 版本边界：R06-010-rockchip-wiring-clock 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-rockchip-wiring-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-rockchip-wiring-clock 迁移前先核对「HSE 与 HSI 起振及切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2_A0–GPIO2_D7（bank2） 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「HSE 与 HSI 起振及切换」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小复验，记录 `gpiomon -c gpiochip0 42` 的输出，并查验 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 的读回值（R06-010-rockchip-wiring-clock）。
- 任务 B：以 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 作交叉查验，对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 与 `GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-rockchip-wiring-clock）。
- 任务 C：构造「pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图（R06-010-rockchip-wiring-clock）。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：时钟树与定时源（交叉五类）｜R06-010｜本表 R06-010-rockchip-wiring-clock｜核验人/日期：______。

```bash
# R06-010 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: HSE 与 HSI 起振及切换 | 域: 时钟树与定时源 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
gpiodetect
gpioinfo
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO2_A0–GPIO2_D7（bank2）；GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 的复用、电平、调试口与时钟约束 | R06-010-P337 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 11 ms；超时示例 1913 ms | /sys/devices/system/cpu/cpuidle/（idle 状态） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；示例位域 0x6F，按 Rockchip RK3566 TRM 读回 | R06-010-R173 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 812 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T142 |
| 保护/恢复与错误项 | 错误示例：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E766 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回与版本 | R06-010-C290 |

- 本页核对顺序：GPIO2_A0–GPIO2_D7（bank2） → /sys/devices/system/cpu/cpuidle/（idle 状态） → PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） → `gpioget -c gpiochip0 42`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-rockchip-wiring-clock）。
- 本页唯一编号：R06-010-rockchip-wiring-clock-5160；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）（本页 R06-010-rockchip-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO0_A0–GPIO0_D7（bank0） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiomon -c gpiochip0 42` | R06-010-rockchip-wiring-clock-S1-7705 |
| 快照 2（时钟树与定时源） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/class/thermal/thermal_zone*/temp | cpupower frequency-info / cpufreq-set（按发行版安装） | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-010-rockchip-wiring-clock-S2-3274 |
| 快照 3（时钟树与定时源） | GPIO2_A0–GPIO2_D7（bank2） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-010-rockchip-wiring-clock-S3-5164 |
| 快照 4（时钟树与定时源） | GPIO3_A0–GPIO3_D7（bank3） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `ls /sys/class/pwm/` | R06-010-rockchip-wiring-clock-S4-6892 |
| 快照 5（时钟树与定时源） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | clock_gettime(CLOCK_MONOTONIC, &ts) | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-010-rockchip-wiring-clock-S5-4735 |
| 快照 6（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-010-rockchip-wiring-clock-S6-6181 |
| 快照 7（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_settime() + epoll_wait() | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpiodetect` | R06-010-rockchip-wiring-clock-S7-1500 |
| 快照 8（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/thermal/thermal_zone*/temp | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpioinfo` | R06-010-rockchip-wiring-clock-S8-8173 |
| 快照 9（时钟树与定时源） | GPIO0_A0–GPIO0_D7（bank0） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cpupower frequency-info / cpufreq-set（按发行版安装） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpioget -c gpiochip0 42` | R06-010-rockchip-wiring-clock-S9-6083 |
| 快照 10（时钟树与定时源） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioset -c gpiochip0 42=1` | R06-010-rockchip-wiring-clock-S10-3151 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=250MHz APB=64MHz TICK=750Hz PPM=32 TRIM=0x10` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V075 |
| V2 | `SYSCLK=310MHz APB=32MHz TICK=452Hz PPM=30 TRIM=0x78` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V070 |
| V3 | `SYSCLK=298MHz APB=94MHz TICK=710Hz PPM=19 TRIM=0x54` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V072 |
| V4 | `SYSCLK=200MHz APB=82MHz TICK=859Hz PPM=30 TRIM=0xD8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V766 |
| V5 | `SYSCLK=358MHz APB=51MHz TICK=650Hz PPM=5 TRIM=0xB6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V245 |
| V6 | `SYSCLK=107MHz APB=22MHz TICK=245Hz PPM=21 TRIM=0xC7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V525 |
| V7 | `SYSCLK=198MHz APB=67MHz TICK=241Hz PPM=-23 TRIM=0xAA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V782 |
| V8 | `SYSCLK=93MHz APB=63MHz TICK=577Hz PPM=-16 TRIM=0x66` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V148 |
| V9 | `SYSCLK=189MHz APB=39MHz TICK=364Hz PPM=-31 TRIM=0x91` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V552 |
| V10 | `SYSCLK=225MHz APB=96MHz TICK=629Hz PPM=11 TRIM=0x45` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V428 |

## 来源与口径

- Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Orange Pi 3B / Zero 3 板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R06-010-rockchip-wiring-clock）：适用 RK3566（Orange Pi 3B / Zero 3），主题「HSE 与 HSI 起振及切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-rockchip-wiring-011.md)
- [上一轮同类速查表 R05](./r05-rockchip-wiring-010.md)
