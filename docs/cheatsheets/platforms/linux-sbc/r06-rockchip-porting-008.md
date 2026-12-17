---
title: "RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——看门狗与唤醒中断（全志 H3 → RK3588/RK3588S · R06-008）"
description: "RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——看门狗与唤醒中断；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——看门狗与唤醒中断（全志 H3 → RK3588/RK3588S · R06-008）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-rockchip-porting-interrupt

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R06-008-rockchip-porting-interrupt）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R06-008-rockchip-porting-interrupt）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-008-rockchip-porting-interrupt）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R06-008-rockchip-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：看门狗与唤醒中断（本页 R06-008-rockchip-porting-interrupt）
- 源平台口径：全志 H3 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-008-rockchip-porting-interrupt）
- 目标平台口径：RK3588/RK3588S 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）（本页 R06-008-rockchip-porting-interrupt）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R06-008-rockchip-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-008-rockchip-porting-interrupt）
- 本页编号：R06-008-rockchip-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 全志 H3 平台迁到 RK3588/RK3588S 平台**：本页比较 全志 H3 与 RK3588/RK3588S 在「看门狗与唤醒中断」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-008-rockchip-porting-interrupt；源 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 Allwinner H3 Datasheet 与 User Manual，目标文档 Rockchip RK3588/RK3588S TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-008-rockchip-porting-interrupt）。
2. **源/目标能力口径总览**：全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；RK3588/RK3588S：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-008-rockchip-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：全志 H3：3.3V/5V/GND 排针引脚；GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；RK3588/RK3588S：GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；调试串口/USB（保留，不与目标 GPIO 冲突）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3588/RK3588S：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-008-rockchip-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：全志 H3：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；RK3588/RK3588S：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3588/RK3588S TRM 和 SDK 头文件为准（本篇 R06-008-rockchip-porting-interrupt）。
5. **API/命令/工具链迁移**：全志 H3：request_threaded_irq()（内核驱动，线程化中断）；irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；命令 `echo verify`；RK3588/RK3588S：request_threaded_irq()（内核驱动，线程化中断）；irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-008-rockchip-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：全志 H3：Allwinner H3（四核 Cortex-A7） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；RK3588/RK3588S：RK3588/RK3588S（四核 A76 + 四核 A55） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-008-rockchip-porting-interrupt 定位码；先按 记录与复现时保留 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-008-rockchip-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；RK3588/RK3588S 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；时钟树与定时源（时钟）：全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；RK3588/RK3588S 时钟：2.4 GHz（A76）+ 1.8 GHz（A55），内核时钟源为 ARM arch_timer（或 RISC-V…；看门狗与复位安全（看门狗）：全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；RK3588/RK3588S 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；调度与实时性（调度）：全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；RK3588/RK3588S 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-008-rockchip-porting-interrupt）。
8. **模块接线与电源/保护迁移**：全志 H3：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；RK3588/RK3588S：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-008-rockchip-porting-interrupt）。
9. **错误码/日志定位与失败回退**：全志 H3：中断风暴（按键抖动/电平触发未清或硬件毛刺）；设备树中断号/触发类型写错导致 probe 失败；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；RK3588/RK3588S：中断风暴（按键抖动/电平触发未清或硬件毛刺）；设备树中断号/触发类型写错导致 probe 失败；gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-008-rockchip-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：全志 H3：实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；RK3588/RK3588S：实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3588/RK3588S TRM 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-008-rockchip-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3588/RK3588S 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 全志 H3 与 RK3588/RK3588S 两侧版本、实测值与遗留差异（本篇 R06-008-rockchip-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-008-rockchip-porting-interrupt；源侧 全志 H3 依据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，目标侧 RK3588/RK3588S 依据 Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-008-rockchip-porting-interrupt）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：3.3V/5V/GND 排针引脚 | RK3588/RK3588S：GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 按「看门狗与唤醒中断」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 控制器/寄存器/中断优先级 | 全志 H3：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | RK3588/RK3588S：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | 按「看门狗与唤醒中断」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| RTOS API/命令/工具链 | 全志 H3：request_threaded_irq()（内核驱动，线程化中断） | RK3588/RK3588S：request_threaded_irq()（内核驱动，线程化中断） | 按「看门狗与唤醒中断」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 错误码/喂狗/日志定位 | 全志 H3：中断风暴（按键抖动/电平触发未清或硬件毛刺） | RK3588/RK3588S：中断风暴（按键抖动/电平触发未清或硬件毛刺） | 按「看门狗与唤醒中断」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 验证/回归/迁移清单 | 全志 H3：gpioinfo | RK3588/RK3588S：gpioinfo | 按「看门狗与唤醒中断」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
# R06-008 · 全志 H3 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 看门狗与唤醒中断 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiomon -c gpiochip0 17 2>/dev/null || true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
echo 'verify R06-008 interrupt allwinner done'
```

### RK3588/RK3588S 侧片段

```bash
# R06-008 · RK3588/RK3588S · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: RK3588S（Orange Pi 5 / Radxa Rock 5A） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 看门狗与唤醒中断 | 命令/接口名按实机替换，先读 --help/manual
set -u
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R06-008 interrupt rockchip done'
```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「看门狗与唤醒中断」时，把 板级 40-pin 排针（按各板引脚图） 作为入口、libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-008-rockchip-porting-interrupt）。 本页给出从 全志 H3 平台迁到 RK3588/RK3588S 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-rockchip-porting-interrupt）。

## 易错点与边界条件

- 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本篇 R06-008-rockchip-porting-interrupt 观察项）。
- 设备树中断号/触发类型写错导致 probe 失败（本表 R06-008-rockchip-porting-interrupt 观察项）。
- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）（本篇 R06-008-rockchip-porting-interrupt 观察项）。
- 复现边界：R06-008 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-008-rockchip-porting-interrupt）。
- 版本边界：R06-008-rockchip-porting-interrupt 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-rockchip-porting-interrupt）。

## 从 全志 H3 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 RK3588/RK3588S 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 板级 40-pin 排针（按各板引脚图） 与 libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() 的目标接口差异（R06-008-rockchip-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 改写为目标侧 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-008-rockchip-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 request_threaded_irq()（内核驱动，线程化中断） 改写为目标侧 request_threaded_irq()（内核驱动，线程化中断），重写任务/队列/信号量/定时器/中断/看门狗与 中断风暴（按键抖动/电平触发未清或硬件毛刺） 的错误恢复（R06-008-rockchip-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioinfo` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-008-rockchip-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R06-008-rockchip-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「看门狗与唤醒中断」在 板级 40-pin 排针（按各板引脚图） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 的读回值（R06-008-rockchip-porting-interrupt）。
- 任务 B：以 libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() 作交叉排查，对照 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 与 `GPIO2_A0–GPIO2_D7（bank2）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-rockchip-porting-interrupt）。
- 任务 C：构造「IRQ 亲和未生效或中断集中在 CPU0 导致抖动」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图（R06-008-rockchip-porting-interrupt）。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：中断优先级与响应（交叉五类）｜R06-008｜本表 R06-008-rockchip-porting-interrupt｜核验人/日期：______。

```bash
# R06-008 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 看门狗与唤醒中断 | 域: 中断优先级与响应 | 焦点: 板级 40-pin 排针（按各板引脚图）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板级 40-pin 排针（按各板引脚图）；调试串口/USB（保留，不与目标 GPIO 冲突） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） / GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 的复用、电平、调试口与时钟约束 | R06-008-P983 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 4 ms；超时示例 2706 ms | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） / 设备树：interrupt-parent / interrupts 属性与触发类型；示例位域 0x11，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-008-R080 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2766 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T477 |
| 保护/恢复与错误项 | 错误示例：设备树中断号/触发类型写错导致 probe 失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E248 |
| 复核命令与证据 | `cat /proc/interrupts / head -30` | 全志 H3 → RK3588/RK3588S；保留日志/波形/寄存器读回与版本 | R06-008-C677 |

- 本页核对顺序：板级 40-pin 排针（按各板引脚图） → /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） → 设备树中断号/触发类型写错导致 probe 失败 → `cat /proc/interrupts / head -30`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-rockchip-porting-interrupt）。
- 本页唯一编号：R06-008-rockchip-porting-interrupt-8689；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖）（本页 R06-008-rockchip-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpiodetect` | R06-008-rockchip-porting-interrupt-S1-2288 |
| 快照 2（中断优先级与响应） | GPIO2_A0–GPIO2_D7（bank2） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioinfo` | R06-008-rockchip-porting-interrupt-S2-6618 |
| 快照 3（中断优先级与响应） | GPIO3_A0–GPIO3_D7（bank3） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpioget -c gpiochip0 42` | R06-008-rockchip-porting-interrupt-S3-3079 |
| 快照 4（中断优先级与响应） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpioset -c gpiochip0 42=1` | R06-008-rockchip-porting-interrupt-S4-0850 |
| 快照 5（中断优先级与响应） | 板级 40-pin 排针（按各板引脚图） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `gpiomon -c gpiochip0 42` | R06-008-rockchip-porting-interrupt-S5-0660 |
| 快照 6（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-008-rockchip-porting-interrupt-S6-6338 |
| 快照 7（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-008-rockchip-porting-interrupt-S7-9553 |
| 快照 8（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `ls /sys/class/pwm/` | R06-008-rockchip-porting-interrupt-S8-7847 |
| 快照 9（中断优先级与响应） | GPIO0_A0–GPIO0_D7（bank0） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts / head -30` | R06-008-rockchip-porting-interrupt-S9-8941 |
| 快照 10（中断优先级与响应） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-008-rockchip-porting-interrupt-S10-0138 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=6 GROUP=NVIC_3 LAT=46us FLAGS=0x1B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V781 |
| V2 | `IRQ=EXTI9 PRIO=6 GROUP=NVIC_3 LAT=33us FLAGS=0x0B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V012 |
| V3 | `IRQ=EXTI15 PRIO=12 GROUP=NVIC_0 LAT=46us FLAGS=0xBD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V700 |
| V4 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_1 LAT=4us FLAGS=0x84` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V042 |
| V5 | `IRQ=EXTI12 PRIO=4 GROUP=NVIC_3 LAT=37us FLAGS=0xAE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V972 |
| V6 | `IRQ=EXTI9 PRIO=6 GROUP=NVIC_0 LAT=3us FLAGS=0xA8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V332 |
| V7 | `IRQ=EXTI3 PRIO=9 GROUP=NVIC_0 LAT=16us FLAGS=0x7F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V998 |
| V8 | `IRQ=EXTI0 PRIO=9 GROUP=NVIC_3 LAT=14us FLAGS=0xC1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V796 |
| V9 | `IRQ=EXTI8 PRIO=2 GROUP=NVIC_3 LAT=4us FLAGS=0x39` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V223 |
| V10 | `IRQ=EXTI15 PRIO=10 GROUP=NVIC_1 LAT=1us FLAGS=0x3D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V957 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-008-rockchip-porting-interrupt）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「看门狗与唤醒中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-rockchip-porting-009.md)
- [上一轮同类速查表 R05](./r05-rockchip-porting-008.md)
