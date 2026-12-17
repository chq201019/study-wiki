---
title: "RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——systemd 运行时看门狗（树莓派 5 → RK3568 · R06-005）"
description: "RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——systemd 运行时看门狗；适用 RK3568（Rock 3A / 泰山派） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → RK3568 / RK3568（Rock 3A / 泰山派） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——systemd 运行时看门狗（树莓派 5 → RK3568 · R06-005）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-rockchip-porting-watchdog

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R06-005-rockchip-porting-watchdog）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-005-rockchip-porting-watchdog）
- 存储与 SDK：1–8 GB LPDDR4/4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-005-rockchip-porting-watchdog）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-005-rockchip-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：systemd 运行时看门狗（本页 R06-005-rockchip-porting-watchdog）
- 源平台口径：树莓派 5 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-005-rockchip-porting-watchdog）
- 目标平台口径：RK3568 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-005-rockchip-porting-watchdog）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R06-005-rockchip-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-005-rockchip-porting-watchdog）
- 本页编号：R06-005-rockchip-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 5 平台迁到 RK3568 平台**：本页比较 树莓派 5 与 RK3568 在「systemd 运行时看门狗」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-005-rockchip-porting-watchdog；源 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt），目标文档 Rockchip RK3568 TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-005-rockchip-porting-watchdog）。
2. **源/目标能力口径总览**：树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 分别来自源/目标，逐项校验后再动手改写（本表 R06-005-rockchip-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：树莓派 5：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；RK3568：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-rockchip-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：树莓派 5：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；RK3568：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3568 TRM 和 SDK 头文件为准（本表 R06-005-rockchip-porting-watchdog）。
5. **API/命令/工具链迁移**：树莓派 5：systemctl show -p RuntimeWatchdogUSec；systemd-analyze cat-config systemd/system.conf / grep Watchdog；命令 `echo verify`；RK3568：systemctl show -p RuntimeWatchdogUSec；systemd-analyze cat-config systemd/system.conf / grep Watchdog；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-005-rockchip-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：树莓派 5：勿并且启用多个喂狗者造成互相掩护；RK3568：勿并且启用多个喂狗者造成互相掩护；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-005-rockchip-porting-watchdog 定位码；先按 评审与测试时重点看 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-005-rockchip-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；中断优先级与响应（中断优先级）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-…；时钟树与定时源（时钟）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；RK3568 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；调度与实时性（调度）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-005-rockchip-porting-watchdog）。
8. **模块接线与电源/保护迁移**：树莓派 5：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；RK3568：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-rockchip-porting-watchdog）。
9. **错误码/日志定位与失败回退**：树莓派 5：看门狗设备不存在（内核未启用相应驱动或设备树节点未启）；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；RK3568：看门狗设备不存在（内核未启用相应驱动或设备树节点未启）；gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）；gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-005-rockchip-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 5：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖故障）；RK3568：RK3568（四核 Cortex-A55） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖故障）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3568 TRM 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-005-rockchip-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3568 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 树莓派 5 与 RK3568 两侧版本、实测值与遗留差异（本篇 R06-005-rockchip-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-rockchip-porting-watchdog；源侧 树莓派 5 依据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，目标侧 RK3568 依据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-rockchip-porting-watchdog）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | RK3568：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 按「systemd 运行时看门狗」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | 树莓派 5：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | RK3568：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | 按「systemd 运行时看门狗」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | 树莓派 5：systemctl show -p RuntimeWatchdogUSec | RK3568：systemctl show -p RuntimeWatchdogUSec | 按「systemd 运行时看门狗」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | 树莓派 5：看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | RK3568：看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | 按「systemd 运行时看门狗」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | 树莓派 5：pinctrl get 12 | RK3568：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts | 按「systemd 运行时看门狗」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
# R06-005 · 树莓派 5 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: systemd 运行时看门狗 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /boot/firmware/config.txt | tail -30
dtoverlay -l
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect --version
gpiodetect
echo 'verify R06-005 watchdog rpi done'
```

### RK3568 侧片段

```bash
# R06-005 · RK3568 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: systemd 运行时看门狗 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
echo 'verify R06-005 watchdog rockchip done'
```

## 使用与核验建议

本表面向 RK3568（RK3568（Rock 3A / 泰山派））的「systemd 运行时看门狗」场景，先锁定焦点接口 GPIO0_A0–GPIO0_D7（bank0） 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-005-rockchip-porting-watchdog）。 本页给出从 树莓派 5 平台迁到 RK3568 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-rockchip-porting-watchdog）。

## 易错点与边界条件

- 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本表 R06-005-rockchip-porting-watchdog 观察项）。
- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）（本表 R06-005-rockchip-porting-watchdog 观察项）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）（本篇 R06-005-rockchip-porting-watchdog 观察项）。
- 电气与实时边界：树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「systemd 运行时看门狗」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-005-rockchip-porting-watchdog）。
- 版本边界：R06-005-rockchip-porting-watchdog 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-rockchip-porting-watchdog）。

## 从 树莓派 5 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 RK3568 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO0_A0–GPIO0_D7（bank0） 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 的目标接口差异（R06-005-rockchip-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） 改写为目标侧 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-rockchip-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 systemctl show -p RuntimeWatchdogUSec 改写为目标侧 systemctl show -p RuntimeWatchdogUSec，重写任务/队列/信号量/定时器/中断/看门狗与 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） 的错误恢复（R06-005-rockchip-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-rockchip-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3568 版本、实测数据与遗留差异（R06-005-rockchip-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「systemd 运行时看门狗」在 GPIO0_A0–GPIO0_D7（bank0） 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 的输出，并查验 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 的读回值（R06-005-rockchip-porting-watchdog）。
- 任务 B：以 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 作交叉查验，对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 与 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-rockchip-porting-watchdog）。
- 任务 C：构造「nowayout=1 时无法通过 magic close 关闭看门狗」边界场景，按本篇定位步骤排查并用 `ls -l /dev/watchdog* 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-005-rockchip-porting-watchdog）。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本篇 R06-005-rockchip-porting-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: systemd 运行时看门狗 | 域: 看门狗与复位安全 | 焦点: GPIO0_A0–GPIO0_D7（bank0）
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；电源去耦与散热 | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 的复用、电平、调试口与时钟约束 | R06-005-P129 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 19 ms；超时示例 1418 ms | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；示例位域 0x5D，按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 读回 | R06-005-R431 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1236 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T219 |
| 保护/恢复与错误项 | 错误示例：gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E896 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | 树莓派 5 → RK3568；保留日志/波形/寄存器读回与版本 | R06-005-C394 |

- 本页核对顺序：调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） → /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; → gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-rockchip-porting-watchdog）。
- 本页唯一编号：R06-005-rockchip-porting-watchdog-6442；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）（本页 R06-005-rockchip-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | GPIO3_A0–GPIO3_D7（bank3） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `wdctl 2>/dev/null // true` | R06-005-rockchip-porting-watchdog-S1-6638 |
| 快照 2（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiodetect` | R06-005-rockchip-porting-watchdog-S2-8137 |
| 快照 3（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpioinfo` | R06-005-rockchip-porting-watchdog-S3-6173 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpioget -c gpiochip0 42` | R06-005-rockchip-porting-watchdog-S4-3348 |
| 快照 5（看门狗与复位安全） | 电源去耦与散热 | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpioset -c gpiochip0 42=1` | R06-005-rockchip-porting-watchdog-S5-5138 |
| 快照 6（看门狗与复位安全） | GPIO0_A0–GPIO0_D7（bank0） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiomon -c gpiochip0 42` | R06-005-rockchip-porting-watchdog-S6-2878 |
| 快照 7（看门狗与复位安全） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-005-rockchip-porting-watchdog-S7-6393 |
| 快照 8（看门狗与复位安全） | GPIO2_A0–GPIO2_D7（bank2） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-005-rockchip-porting-watchdog-S8-9042 |
| 快照 9（看门狗与复位安全） | GPIO3_A0–GPIO3_D7（bank3） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-005-rockchip-porting-watchdog-S9-4425 |
| 快照 10（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | nowayout=1 时无法通过 magic close 关闭看门狗 | `wdctl 2>/dev/null // true` | R06-005-rockchip-porting-watchdog-S10-2458 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2694ms PRESC=113 RELOAD=3446 RST=0x1E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V752 |
| V2 | `WDT=IWDG-2 TIMEOUT=1061ms PRESC=222 RELOAD=3885 RST=0xCB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V572 |
| V3 | `WDT=IWDG-1 TIMEOUT=1446ms PRESC=161 RELOAD=2963 RST=0x08` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V960 |
| V4 | `WDT=IWDG-2 TIMEOUT=2885ms PRESC=199 RELOAD=3119 RST=0x2A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V484 |
| V5 | `WDT=IWDG-1 TIMEOUT=1963ms PRESC=35 RELOAD=2040 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V218 |
| V6 | `WDT=IWDG-3 TIMEOUT=119ms PRESC=44 RELOAD=2714 RST=0xAE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V692 |
| V7 | `WDT=IWDG-3 TIMEOUT=1040ms PRESC=222 RELOAD=1064 RST=0xDC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V447 |
| V8 | `WDT=IWDG-0 TIMEOUT=714ms PRESC=240 RELOAD=2440 RST=0x9E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V499 |
| V9 | `WDT=IWDG-2 TIMEOUT=2064ms PRESC=36 RELOAD=2682 RST=0x69` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V046 |
| V10 | `WDT=IWDG-0 TIMEOUT=1440ms PRESC=54 RELOAD=659 RST=0x22` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V539 |

## 来源与口径

- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-005-rockchip-porting-watchdog）：适用 RK3568（Rock 3A / 泰山派），主题「systemd 运行时看门狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-rockchip-porting-006.md)
- [上一轮同类速查表 R05](./r05-rockchip-porting-005.md)
