---
title: "Orange Pi/NanoPi 移植/验证速查表：从 RK3568 迁到 Orange Pi/NanoPi——perf/ftrace 调度追踪（RK3568 → Orange Pi/NanoPi · R06-003）"
description: "Orange Pi/NanoPi 移植/验证速查表：从 RK3568 迁到 Orange Pi/NanoPi——perf/ftrace 调度追踪；适用 NanoPi NEO3/R6S 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 → Orange Pi/NanoPi / NanoPi NEO3/R6S / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Orange Pi / NanoPi 官方用户手册与设备树"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "板载 SoC（Allwinner/Rockchip）数据手册与 TRM"
---

# Orange Pi/NanoPi 移植/验证速查表：从 RK3568 迁到 Orange Pi/NanoPi——perf/ftrace 调度追踪（RK3568 → Orange Pi/NanoPi · R06-003）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-other-sbc-porting-rtos

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R06-003-other-sbc-porting-rtos）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R06-003-other-sbc-porting-rtos）
- 存储与 SDK：1–4 GB（按板型）；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-003-other-sbc-porting-rtos）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / 板卡官方用户手册与设备树（2026-12 核验）（本页 R06-003-other-sbc-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：perf/ftrace 调度追踪（本页 R06-003-other-sbc-porting-rtos）
- 源平台口径：RK3568 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-003-other-sbc-porting-rtos）
- 目标平台口径：Orange Pi/NanoPi 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）（本页 R06-003-other-sbc-porting-rtos）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R06-003-other-sbc-porting-rtos）
- 核验日期：2026-12-17（本页 R06-003-other-sbc-porting-rtos）
- 本页编号：R06-003-other-sbc-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 RK3568 平台迁到 Orange Pi/NanoPi 平台**：本页比较 RK3568 与 Orange Pi/NanoPi 在「perf/ftrace 调度追踪」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-other-sbc-porting-rtos；源 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，目标 SDK/RTOS 基线 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x），源文档 Rockchip RK3568 TRM，目标文档 板卡官方用户手册与设备树（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-other-sbc-porting-rtos）。
2. **源/目标能力口径总览**：RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；Orange Pi/NanoPi：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 板级 40-pin 排针（按各板引脚图） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-003-other-sbc-porting-rtos）。
3. **引脚/调试/电平/供电对照**：RK3568：I2C 引脚（i2cX_SDA/SCL 复用）；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；Orange Pi/NanoPi：电源 5V/3.3V/GND 排针；USB/以太网/HDMI 外设接口；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Orange Pi/NanoPi：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-other-sbc-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：RK3568：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；Orange Pi/NanoPi：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 板卡官方用户手册与设备树（2026-12 核验） 和 SDK 头文件为准（本表 R06-003-other-sbc-porting-rtos）。
5. **API/命令/工具链迁移**：RK3568：sched_setscheduler()；mlockall(MCL_CURRENT / MCL_FUTURE)；命令 `echo verify`；Orange Pi/NanoPi：sched_setscheduler()；mlockall(MCL_CURRENT / MCL_FUTURE)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-003-other-sbc-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：RK3568：勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；Orange Pi/NanoPi：勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-003-other-sbc-porting-rtos 定位码；先按 设定前核对 板级 40-pin 排针（按各板引脚图） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-003-other-sbc-porting-rtos）。
7. **五类主题跨平台迁移交叉复核**：除本域 RTOS 内核与并发（RTOS）外，迁移还要复核 中断优先级与响应（中断优先级）：RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-…；Orange Pi/NanoPi Orange Pi / NanoPi 等 ARM64 开发板（按板型） 中断体系：Linux GPIO 中断经板载 So…；时钟树与定时源（时钟）：RK3568 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；Orange Pi/NanoPi Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型），内核时钟…；看门狗与复位安全（看门狗）：RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；Orange Pi/NanoPi Orange Pi / NanoPi 等 ARM64 开发板（按板型） 看门狗：Linux watchdog 子系统 /…；调度与实时性（调度）：RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；Orange Pi/NanoPi Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的调度与实时性：Linux CFS（SCHED_…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-003-other-sbc-porting-rtos）。
8. **模块接线与电源/保护迁移**：RK3568：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；Orange Pi/NanoPi：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-other-sbc-porting-rtos）。
9. **错误码/日志定位与失败回退**：RK3568：gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）；gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）；Orange Pi/NanoPi：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-003-other-sbc-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：RK3568：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；Orange Pi/NanoPi：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 板卡官方用户手册与设备树（2026-12 核验） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-003-other-sbc-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 Orange Pi/NanoPi 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 RK3568 与 Orange Pi/NanoPi 两侧版本、实测值与遗留差异（本表 R06-003-other-sbc-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-other-sbc-porting-rtos；源侧 RK3568 依据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，目标侧 Orange Pi/NanoPi 依据 Orange Pi / NanoPi 官方用户手册与设备树 与 板载 SoC（Allwinner/Rockchip）数据手册与 TRM，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-other-sbc-porting-rtos）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | Orange Pi/NanoPi 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：I2C 引脚（i2cX_SDA/SCL 复用） | Orange Pi/NanoPi：电源 5V/3.3V/GND 排针 | 按「perf/ftrace 调度追踪」逐项改写并回归；先对照 RK3568 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | RK3568：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | Orange Pi/NanoPi：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | 按「perf/ftrace 调度追踪」逐项改写并回归；先对照 RK3568 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | RK3568：sched_setscheduler() | Orange Pi/NanoPi：sched_setscheduler() | 按「perf/ftrace 调度追踪」逐项改写并回归；先对照 RK3568 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | RK3568：gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | Orange Pi/NanoPi：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | 按「perf/ftrace 调度追踪」逐项改写并回归；先对照 RK3568 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | RK3568：cat /proc/interrupts | Orange Pi/NanoPi：cat /proc/cmdline | 按「perf/ftrace 调度追踪」逐项改写并回归；先对照 RK3568 与 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
# R06-003 · RK3568 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: perf/ftrace 调度追踪 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-003 rtos rockchip done'
```

### Orange Pi/NanoPi 侧片段

```bash
# R06-003 · Orange Pi/NanoPi · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: NanoPi NEO3/R6S | OS/内核: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）
# 主题: perf/ftrace 调度追踪 | 命令/接口名按实机替换，先读 --help/manual
set -u
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
cat /proc/cmdline
echo 'verify R06-003 rtos other-sbc done'
```

## 使用与核验建议

处理 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「perf/ftrace 调度追踪」时，把 电源（5V/12V 按板卡，独立供电与散热） 作为入口、isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-003-other-sbc-porting-rtos）。 本页给出从 RK3568 平台迁到 Orange Pi/NanoPi 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-other-sbc-porting-rtos）。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本篇 R06-003-other-sbc-porting-rtos 观察项）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本篇 R06-003-other-sbc-porting-rtos 观察项）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）（本表 R06-003-other-sbc-porting-rtos 观察项）。
- 电气边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Orange Pi/NanoPi：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 电源（5V/12V 按板卡，独立供电与散热） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-003-other-sbc-porting-rtos）。
- 版本边界：R06-003-other-sbc-porting-rtos 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-other-sbc-porting-rtos）。

## 从 RK3568 平台迁到 Orange Pi/NanoPi 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 Orange Pi/NanoPi 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 电源（5V/12V 按板卡，独立供电与散热） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 的目标接口差异（R06-003-other-sbc-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 改写为目标侧 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-other-sbc-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 sched_setscheduler() 改写为目标侧 sched_setscheduler()，重写任务/队列/信号量/定时器/中断/看门狗与 gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） 的错误恢复（R06-003-other-sbc-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/cmdline` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-other-sbc-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 Orange Pi/NanoPi 版本、实测数据与遗留差异（R06-003-other-sbc-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（NanoPi NEO3/R6S）：围绕「perf/ftrace 调度追踪」在 电源（5V/12V 按板卡，独立供电与散热） 上搭建最小测试，记录 `cat /proc/device-tree/model` 的输出，并查验 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 的读回值（R06-003-other-sbc-porting-rtos）。
- 任务 B：以 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） 作交叉排查，对照 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 与 `电源（5V/12V 按板卡，独立供电与散热）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-other-sbc-porting-rtos）。
- 任务 C：构造「isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）」边界场景，按本表定位步骤排查并用 `uname -a` 复验，保留修改前后寄存器/日志/波形截图（R06-003-other-sbc-porting-rtos）。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本篇 R06-003-other-sbc-porting-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: perf/ftrace 调度追踪 | 域: RTOS 内核与并发 | 焦点: 电源（5V/12V 按板卡，独立供电与散热）
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型）；调试串口 UART TX/RX/GND（3.3V 电平） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / 电源 5V/3.3V/GND 排针 的复用、电平、调试口与时钟约束 | R06-003-P643 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 14 ms；超时示例 856 ms | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；示例位域 0x41，按 Rockchip RK3568 TRM 读回 | R06-003-R848 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 417 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T986 |
| 保护/恢复与错误项 | 错误示例：gpioset EBUSY（被 gpio-keys/LED/驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E380 |
| 复核命令与证据 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | RK3568 → Orange Pi/NanoPi；保留日志/波形/寄存器读回与版本 | R06-003-C083 |

- 本页核对顺序：Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） → cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） → gpioset EBUSY（被 gpio-keys/LED/驱动占用） → `cat /sys/devices/system/clocksource/clocksource0/available_clocksource`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-other-sbc-porting-rtos）。
- 本页唯一编号：R06-003-other-sbc-porting-rtos-4752；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电源 5V/3.3V/GND 排针（本页 R06-003-other-sbc-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | I2C/SPI 排针复用引脚 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-003-other-sbc-porting-rtos-S1-9393 |
| 快照 2（RTOS 内核与并发） | PWM 排针复用引脚 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `lscpu` | R06-003-other-sbc-porting-rtos-S2-0629 |
| 快照 3（RTOS 内核与并发） | 电源 5V/3.3V/GND 排针 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `nproc` | R06-003-other-sbc-porting-rtos-S3-6673 |
| 快照 4（RTOS 内核与并发） | USB/以太网/HDMI 外设接口 | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/power/state` | R06-003-other-sbc-porting-rtos-S4-7021 |
| 快照 5（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `chrt --version` | R06-003-other-sbc-porting-rtos-S5-3767 |
| 快照 6（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `taskset --version` | R06-003-other-sbc-porting-rtos-S6-4967 |
| 快照 7（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `cat /proc/device-tree/model` | R06-003-other-sbc-porting-rtos-S7-4761 |
| 快照 8（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `dtc -I fs -O dts /proc/device-tree 2>/dev/null / head -40` | R06-003-other-sbc-porting-rtos-S8-4465 |
| 快照 9（RTOS 内核与并发） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | mlockall 失败（RLIMIT_MEMLOCK 太小） | `uname -a` | R06-003-other-sbc-porting-rtos-S9-5483 |
| 快照 10（RTOS 内核与并发） | 板载 LED/按键 GPIO | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /proc/cmdline` | R06-003-other-sbc-porting-rtos-S10-9149 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-357 PRIO=10 STACK=3018 QUEUE=24 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V823 |
| V2 | `TASK=ctrl-749 PRIO=11 STACK=1100 QUEUE=4 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V689 |
| V3 | `TASK=ctrl-910 PRIO=13 STACK=1992 QUEUE=13 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V571 |
| V4 | `TASK=ctrl-812 PRIO=13 STACK=831 QUEUE=4 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V461 |
| V5 | `TASK=ctrl-732 PRIO=12 STACK=1804 QUEUE=22 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V454 |
| V6 | `TASK=ctrl-891 PRIO=13 STACK=660 QUEUE=5 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V412 |
| V7 | `TASK=ctrl-792 PRIO=1 STACK=3783 QUEUE=22 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V088 |
| V8 | `TASK=ctrl-240 PRIO=4 STACK=4138 QUEUE=24 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V892 |
| V9 | `TASK=ctrl-283 PRIO=11 STACK=4268 QUEUE=16 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V831 |
| V10 | `TASK=ctrl-150 PRIO=13 STACK=290 QUEUE=21 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V293 |

## 来源与口径

- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Orange Pi / NanoPi 官方用户手册与设备树
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- 板载 SoC（Allwinner/Rockchip）数据手册与 TRM

- 口径说明（R06-003-other-sbc-porting-rtos）：适用 NanoPi NEO3/R6S，主题「perf/ftrace 调度追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-other-sbc-porting-004.md)
- [上一轮同类速查表 R05](./r05-other-sbc-porting-003.md)
