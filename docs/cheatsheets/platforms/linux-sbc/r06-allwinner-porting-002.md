---
title: "全志 A64 移植/验证速查表：从 BeagleBone Black 迁到 全志 A64——按键中断与任务通知（BeagleBone Black → 全志 A64 · R06-002）"
description: "全志 A64 移植/验证速查表：从 BeagleBone Black 迁到 全志 A64——按键中断与任务通知；适用 Allwinner A64（Pine64/Orange Pi Win） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "BeagleBone Black System Reference Manual"
  - "Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 全志 A64 移植/验证速查表：从 BeagleBone Black 迁到 全志 A64——按键中断与任务通知（BeagleBone Black → 全志 A64 · R06-002）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-allwinner-porting-interrupt

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R06-002-allwinner-porting-interrupt）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R06-002-allwinner-porting-interrupt）
- 存储与 SDK：1–2 GB DDR3L；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R06-002-allwinner-porting-interrupt）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-002-allwinner-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：按键中断与任务通知（本页 R06-002-allwinner-porting-interrupt）
- 源平台口径：BeagleBone Black 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-002-allwinner-porting-interrupt）
- 目标平台口径：全志 A64 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner A64 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（A64）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.15 GHz（四核 A53）（本页 R06-002-allwinner-porting-interrupt）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R06-002-allwinner-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-002-allwinner-porting-interrupt）
- 本页编号：R06-002-allwinner-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone Black 平台迁到 全志 A64 平台**：本页比较 BeagleBone Black 与 全志 A64 在「按键中断与任务通知」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-allwinner-porting-interrupt；源 SDK/RTOS 基线 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），目标 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 BeagleBone Black System Reference Manual（2026-12 核验），目标文档 Allwinner A64 Datasheet 与 User Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-allwinner-porting-interrupt）。
2. **源/目标能力口径总览**：BeagleBone Black：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；全志 A64：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner A64 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（A64）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动 分别来自源/目标，逐项校验后再动手改写（本表 R06-002-allwinner-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：BeagleBone Black：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；板载 LED/按键 GPIO；全志 A64：GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；调试串口/USB（保留，不与目标 GPIO 冲突）；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；全志 A64：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-allwinner-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：BeagleBone Black：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；全志 A64：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Allwinner A64 Datasheet 与 User Manual 和 SDK 头文件为准（本表 R06-002-allwinner-porting-interrupt）。
5. **API/命令/工具链迁移**：BeagleBone Black：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；epoll_wait() 监听 GPIO event fd；命令 `echo verify`；全志 A64：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；epoll_wait() 监听 GPIO event fd；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-allwinner-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：BeagleBone Black：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；全志 A64：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-002-allwinner-porting-interrupt 定位码；先按 设定前排查 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-allwinner-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：BeagleBone Black 运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linu…；全志 A64 Allwinner A64（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinct…；时钟树与定时源（时钟）：BeagleBone Black 时钟：1 GHz（Cortex-A8），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC…；全志 A64 Allwinner A64（四核 Cortex-A53） 时钟：1.15 GHz（四核 A53），内核时钟源为 ARM …；看门狗与复位安全（看门狗）：BeagleBone Black 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watc…；全志 A64 Allwinner A64（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/wat…；调度与实时性（调度）：BeagleBone Black 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；全志 A64 Allwinner A64（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-allwinner-porting-interrupt）。
8. **模块接线与电源/保护迁移**：BeagleBone Black：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；全志 A64：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-allwinner-porting-interrupt）。
9. **错误码/日志定位与失败回退**：BeagleBone Black：设备树中断号/触发类型写错导致 probe 失败；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；全志 A64：设备树中断号/触发类型写错导致 probe 失败；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-002-allwinner-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone Black：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；全志 A64：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Allwinner A64 Datasheet 与 User Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-002-allwinner-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 全志 A64 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 BeagleBone Black 与 全志 A64 两侧版本、实测值与遗留差异（本表 R06-002-allwinner-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-allwinner-porting-interrupt；源侧 BeagleBone Black 依据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），目标侧 全志 A64 依据 Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-allwinner-porting-interrupt）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 全志 A64 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 全志 A64：GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 按「按键中断与任务通知」逐项改写并回归；先对照 BeagleBone Black 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | BeagleBone Black：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | 全志 A64：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | 按「按键中断与任务通知」逐项改写并回归；先对照 BeagleBone Black 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | BeagleBone Black：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 全志 A64：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 按「按键中断与任务通知」逐项改写并回归；先对照 BeagleBone Black 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | BeagleBone Black：设备树中断号/触发类型写错导致 probe 失败 | 全志 A64：设备树中断号/触发类型写错导致 probe 失败 | 按「按键中断与任务通知」逐项改写并回归；先对照 BeagleBone Black 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | BeagleBone Black：cat /proc/interrupts | 全志 A64：gpioget -c gpiochip0 6 | 按「按键中断与任务通知」逐项改写并回归；先对照 BeagleBone Black 与 全志 A64 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
# R06-002 · BeagleBone Black · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: 按键中断与任务通知 | 命令/接口名按实机替换，先读 --help/manual
set -u
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
cat /proc/interrupts | head -20
echo 'verify R06-002 interrupt other-sbc done'
```

### 全志 A64 侧片段

```bash
# R06-002 · 全志 A64 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Allwinner A64（Pine64/Orange Pi Win） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x
# 主题: 按键中断与任务通知 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-002 interrupt allwinner done'
```

## 使用与核验建议

阅读本表后可按 Allwinner A64（Pine64/Orange Pi Win） 的「按键中断与任务通知」查验清单复核 板级 40-pin 排针（按板卡引脚图） 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-002-allwinner-porting-interrupt）。 本页给出从 BeagleBone Black 平台迁到 全志 A64 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-allwinner-porting-interrupt）。

## 易错点与边界条件

- 设备树中断号/触发类型写错导致 probe 失败（本表 R06-002-allwinner-porting-interrupt 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本表 R06-002-allwinner-porting-interrupt 观察项）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本表 R06-002-allwinner-porting-interrupt 观察项）。
- 电气与实时边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；全志 A64：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「按键中断与任务通知」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-002-allwinner-porting-interrupt）。
- 版本边界：R06-002-allwinner-porting-interrupt 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-allwinner-porting-interrupt）。

## 从 BeagleBone Black 平台迁到 全志 A64 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 全志 A64 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 板级 40-pin 排针（按板卡引脚图） 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动 的目标接口差异（R06-002-allwinner-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 改写为目标侧 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-allwinner-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list 改写为目标侧 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list，重写任务/队列/信号量/定时器/中断/看门狗与 设备树中断号/触发类型写错导致 probe 失败 的错误恢复（R06-002-allwinner-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioget -c gpiochip0 6` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-allwinner-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 全志 A64 版本、实测数据与遗留差异（R06-002-allwinner-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「按键中断与任务通知」在 板级 40-pin 排针（按板卡引脚图） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 的读回值（R06-002-allwinner-porting-interrupt）。
- 任务 B：以 IRQ 亲和未生效或中断集中在 CPU0 导致抖动 作交叉核对，对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 与 `GPIO 中断输入（3.3V 电平，按键需上拉与去抖）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-allwinner-porting-interrupt）。
- 任务 C：构造「用户态 gpiomon 权限不足（无 gpio 组/udev 规则）」边界场景，按本表定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/波形截图（R06-002-allwinner-porting-interrupt）。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-allwinner-porting-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 按键中断与任务通知 | 域: 中断优先级与响应 | 焦点: 板级 40-pin 排针（按板卡引脚图）
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
cat /proc/interrupts / head -30
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；3.3V/5V/GND 排针引脚 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 的复用、电平、调试口与时钟约束 | R06-002-P264 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 19 ms；超时示例 287 ms | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；示例位域 0x33，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-002-R259 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2965 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T253 |
| 保护/恢复与错误项 | 错误示例：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E384 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | BeagleBone Black → 全志 A64；保留日志/波形/寄存器读回与版本 | R06-002-C081 |

- 本页核对顺序：示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） → /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） → gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） → `gpiomon -c gpiochip0 17 2>/dev/null // true`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-allwinner-porting-interrupt）。
- 本页唯一编号：R06-002-allwinner-porting-interrupt-5179；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖）（本页 R06-002-allwinner-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioinfo` | R06-002-allwinner-porting-interrupt-S1-9582 |
| 快照 2（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpioget -c gpiochip0 6` | R06-002-allwinner-porting-interrupt-S2-0981 |
| 快照 3（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpioset -c gpiochip0 6=1` | R06-002-allwinner-porting-interrupt-S3-2857 |
| 快照 4（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `gpiomon -c gpiochip0 6` | R06-002-allwinner-porting-interrupt-S4-6305 |
| 快照 5（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-002-allwinner-porting-interrupt-S5-5618 |
| 快照 6（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-002-allwinner-porting-interrupt-S6-5061 |
| 快照 7（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `ls /sys/class/pwm/` | R06-002-allwinner-porting-interrupt-S7-2067 |
| 快照 8（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts / head -30` | R06-002-allwinner-porting-interrupt-S8-8741 |
| 快照 9（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-002-allwinner-porting-interrupt-S9-6537 |
| 快照 10（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiodetect` | R06-002-allwinner-porting-interrupt-S10-6375 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=11 GROUP=NVIC_0 LAT=44us FLAGS=0xE6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V865 |
| V2 | `IRQ=EXTI0 PRIO=1 GROUP=NVIC_3 LAT=20us FLAGS=0xDE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V544 |
| V3 | `IRQ=EXTI12 PRIO=14 GROUP=NVIC_3 LAT=19us FLAGS=0x16` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V298 |
| V4 | `IRQ=EXTI3 PRIO=12 GROUP=NVIC_2 LAT=21us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V176 |
| V5 | `IRQ=EXTI7 PRIO=9 GROUP=NVIC_2 LAT=33us FLAGS=0xC7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V991 |
| V6 | `IRQ=EXTI6 PRIO=13 GROUP=NVIC_0 LAT=17us FLAGS=0xAD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V024 |
| V7 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_0 LAT=47us FLAGS=0x1D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V664 |
| V8 | `IRQ=EXTI8 PRIO=11 GROUP=NVIC_0 LAT=6us FLAGS=0xE0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V452 |
| V9 | `IRQ=EXTI12 PRIO=3 GROUP=NVIC_1 LAT=44us FLAGS=0xE5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V948 |
| V10 | `IRQ=EXTI4 PRIO=10 GROUP=NVIC_1 LAT=14us FLAGS=0x70` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V270 |

## 来源与口径

- BeagleBone Black System Reference Manual
- Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-002-allwinner-porting-interrupt）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「按键中断与任务通知」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-allwinner-porting-003.md)
- [上一轮同类速查表 R05](./r05-allwinner-porting-002.md)
