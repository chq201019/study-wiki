---
title: "RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——Linux SCHED_DEADLINE（树莓派 5 → RK3566 · R06-006）"
description: "RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——Linux SCHED_DEADLINE；适用 RK3566（Orange Pi 3B / Zero 3） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → RK3566 / RK3566（Orange Pi 3B / Zero 3） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——Linux SCHED_DEADLINE（树莓派 5 → RK3566 · R06-006）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-rockchip-porting-scheduling

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R06-006-rockchip-porting-scheduling）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R06-006-rockchip-porting-scheduling）
- 存储与 SDK：1–8 GB LPDDR4/4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-006-rockchip-porting-scheduling）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-006-rockchip-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：Linux SCHED_DEADLINE（本页 R06-006-rockchip-porting-scheduling）
- 源平台口径：树莓派 5 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-006-rockchip-porting-scheduling）
- 目标平台口径：RK3566 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3566 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3566）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-006-rockchip-porting-scheduling）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R06-006-rockchip-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-006-rockchip-porting-scheduling）
- 本页编号：R06-006-rockchip-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 5 平台迁到 RK3566 平台**：本页比较 树莓派 5 与 RK3566 在「Linux SCHED_DEADLINE」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-006-rockchip-porting-scheduling；源 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt），目标文档 Rockchip RK3566 TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-006-rockchip-porting-scheduling）。
2. **源/目标能力口径总览**：树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；RK3566：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3566 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3566）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 调试串口/SSH（监控 CPU/温度/频率） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-006-rockchip-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：树莓派 5：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）；调试串口/SSH（监控 CPU/温度/频率）；RK3566：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）；调试串口/SSH（监控 CPU/温度/频率）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3566：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-006-rockchip-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：树莓派 5：/sys/kernel/tracing/（ftrace 事件开关，按内核设置）；/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；RK3566：/sys/kernel/tracing/（ftrace 事件开关，按内核设置）；/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3566 TRM 和 SDK 头文件为准（本表 R06-006-rockchip-porting-scheduling）。
5. **API/命令/工具链迁移**：树莓派 5：pthread_setschedparam()；perf sched record / perf sched latency；命令 `echo verify`；RK3566：pthread_setschedparam()；perf sched record / perf sched latency；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-006-rockchip-porting-scheduling）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：树莓派 5：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 调度调优顺序：校验内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；RK3566：RK3566（四核 Cortex-A55） 的 Linux 调度调优顺序：校验内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-006-rockchip-porting-scheduling 定位码；先按 评审与测试时重点看 调试串口/SSH（监控 CPU/温度/频率） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-006-rockchip-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；RK3566 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；中断优先级与响应（中断优先级）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；RK3566 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-…；时钟树与定时源（时钟）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；RK3566 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watch…；RK3566 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-006-rockchip-porting-scheduling）。
8. **模块接线与电源/保护迁移**：树莓派 5：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；RK3566：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-006-rockchip-porting-scheduling）。
9. **错误码/日志定位与失败回退**：树莓派 5：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）；RK3566：gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）；gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-006-rockchip-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 5：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；RK3566：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3566 TRM 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-006-rockchip-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3566 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 树莓派 5 与 RK3566 两侧版本、实测值与遗留差异（本表 R06-006-rockchip-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-006-rockchip-porting-scheduling；源侧 树莓派 5 依据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，目标侧 RK3566 依据 Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-006-rockchip-porting-scheduling）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | RK3566 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | RK3566：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | 按「Linux SCHED_DEADLINE」逐项改写并回归；先对照 树莓派 5 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 控制器/寄存器/中断优先级 | 树莓派 5：/sys/kernel/tracing/（ftrace 事件开关，按内核配置） | RK3566：/sys/kernel/tracing/（ftrace 事件开关，按内核配置） | 按「Linux SCHED_DEADLINE」逐项改写并回归；先对照 树莓派 5 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| RTOS API/命令/工具链 | 树莓派 5：pthread_setschedparam() | RK3566：pthread_setschedparam() | 按「Linux SCHED_DEADLINE」逐项改写并回归；先对照 树莓派 5 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 错误码/喂狗/日志定位 | 树莓派 5：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | RK3566：gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | 按「Linux SCHED_DEADLINE」逐项改写并回归；先对照 树莓派 5 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 验证/回归/迁移清单 | 树莓派 5：pinctrl get 12 | RK3566：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts | 按「Linux SCHED_DEADLINE」逐项改写并回归；先对照 树莓派 5 与 RK3566 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
# R06-006 · 树莓派 5 · 调度与实时性 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Linux SCHED_DEADLINE | 命令/接口名按实机替换，先读 --help/manual
set -u
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-006 scheduling rpi done'
```

### RK3566 侧片段

```bash
# R06-006 · RK3566 · 调度与实时性 | 核验日期 2026-12-17
# 适用: RK3566（Orange Pi 3B / Zero 3） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Linux SCHED_DEADLINE | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
echo 'verify R06-006 scheduling rockchip done'
```

## 使用与核验建议

本表面向 RK3566（RK3566（Orange Pi 3B / Zero 3））的「Linux SCHED_DEADLINE」场景，先锁定焦点接口 调试串口/SSH（监控 CPU/温度/频率） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-006-rockchip-porting-scheduling）。 本页给出从 树莓派 5 平台迁到 RK3566 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-rockchip-porting-scheduling）。

## 易错点与边界条件

- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）（本篇 R06-006-rockchip-porting-scheduling 观察项）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）（本表 R06-006-rockchip-porting-scheduling 观察项）。
- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）（本表 R06-006-rockchip-porting-scheduling 观察项）。
- 电气边界：树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3566：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 调试串口/SSH（监控 CPU/温度/频率） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-006-rockchip-porting-scheduling）。
- 版本边界：R06-006-rockchip-porting-scheduling 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-rockchip-porting-scheduling）。

## 从 树莓派 5 平台迁到 RK3566 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 RK3566 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 调试串口/SSH（监控 CPU/温度/频率） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 的目标接口差异（R06-006-rockchip-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/kernel/tracing/（ftrace 事件开关，按内核配置） 改写为目标侧 /sys/kernel/tracing/（ftrace 事件开关，按内核配置），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-rockchip-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 pthread_setschedparam() 改写为目标侧 pthread_setschedparam()，重写任务/队列/信号量/定时器/中断/看门狗与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） 的错误恢复（R06-006-rockchip-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-rockchip-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3566 版本、实测数据与遗留差异（R06-006-rockchip-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「Linux SCHED_DEADLINE」在 调试串口/SSH（监控 CPU/温度/频率） 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 的输出，并比对 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 的读回值（R06-006-rockchip-porting-scheduling）。
- 任务 B：以 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 作交叉查验，对照 `/sys/kernel/debug/sched/features（按内核版本）` 与 `GPIO2_A0–GPIO2_D7（bank2）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-rockchip-porting-scheduling）。
- 任务 C：构造「CPU 降频/热节流导致延迟飙升（需记录温度/频率）」边界场景，按本表定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图（R06-006-rockchip-porting-scheduling）。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：调度与实时性（交叉五类）｜R06-006｜本篇 R06-006-rockchip-porting-scheduling｜核验人/日期：______。

```bash
# R06-006 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: Linux SCHED_DEADLINE | 域: 调度与实时性 | 焦点: 调试串口/SSH（监控 CPU/温度/频率）
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/SSH（监控 CPU/温度/频率）；GPIO0_A0–GPIO0_D7（bank0） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 的复用、电平、调试口与时钟约束 | R06-006-P563 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 20 ms；超时示例 974 ms | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；示例位域 0x50，按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 读回 | R06-006-R965 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 786 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T086 |
| 保护/恢复与错误项 | 错误示例：gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E008 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | 树莓派 5 → RK3566；保留日志/波形/寄存器读回与版本 | R06-006-C425 |

- 本页核对顺序：调试串口/SSH（监控 CPU/温度/频率） → /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor → gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-rockchip-porting-scheduling）。
- 本页唯一编号：R06-006-rockchip-porting-scheduling-4880；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）（本页 R06-006-rockchip-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-006-rockchip-porting-scheduling-S1-9173 |
| 快照 2（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpiodetect` | R06-006-rockchip-porting-scheduling-S2-0020 |
| 快照 3（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioinfo` | R06-006-rockchip-porting-scheduling-S3-2884 |
| 快照 4（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpioget -c gpiochip0 42` | R06-006-rockchip-porting-scheduling-S4-1179 |
| 快照 5（调度与实时性） | GPIO0_A0–GPIO0_D7（bank0） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpioset -c gpiochip0 42=1` | R06-006-rockchip-porting-scheduling-S5-0537 |
| 快照 6（调度与实时性） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpiomon -c gpiochip0 42` | R06-006-rockchip-porting-scheduling-S6-9604 |
| 快照 7（调度与实时性） | GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-006-rockchip-porting-scheduling-S7-8744 |
| 快照 8（调度与实时性） | GPIO3_A0–GPIO3_D7（bank3） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-006-rockchip-porting-scheduling-S8-7174 |
| 快照 9（调度与实时性） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `ls /sys/class/pwm/` | R06-006-rockchip-porting-scheduling-S9-8686 |
| 快照 10（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-006-rockchip-porting-scheduling-S10-2920 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=47ms JITTER=170us LOAD=48% SWITCH=15us DL=0x2C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V850 |
| V2 | `PERIOD=20ms JITTER=194us LOAD=19% SWITCH=4us DL=0xC8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V935 |
| V3 | `PERIOD=44ms JITTER=155us LOAD=8% SWITCH=17us DL=0x2E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V747 |
| V4 | `PERIOD=5ms JITTER=174us LOAD=81% SWITCH=13us DL=0x9E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V072 |
| V5 | `PERIOD=24ms JITTER=97us LOAD=77% SWITCH=19us DL=0x19` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V376 |
| V6 | `PERIOD=47ms JITTER=103us LOAD=83% SWITCH=21us DL=0x47` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V905 |
| V7 | `PERIOD=3ms JITTER=159us LOAD=25% SWITCH=8us DL=0x0D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V466 |
| V8 | `PERIOD=9ms JITTER=21us LOAD=12% SWITCH=2us DL=0x0E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V019 |
| V9 | `PERIOD=21ms JITTER=178us LOAD=36% SWITCH=18us DL=0xA1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V823 |
| V10 | `PERIOD=28ms JITTER=42us LOAD=22% SWITCH=13us DL=0x8E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V540 |

## 来源与口径

- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Rockchip RK3566 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-006-rockchip-porting-scheduling）：适用 RK3566（Orange Pi 3B / Zero 3），主题「Linux SCHED_DEADLINE」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-rockchip-porting-007.md)
- [上一轮同类速查表 R05](./r05-rockchip-porting-006.md)
