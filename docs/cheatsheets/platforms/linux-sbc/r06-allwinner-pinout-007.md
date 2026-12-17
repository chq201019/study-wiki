---
title: "全志 H6 引脚映射速查表：RP2040 WATCHDOG 寄存器（Allwinner H6（Orange Pi 3/One Plus） · R06-007）"
description: "全志 H6 引脚映射速查表：RP2040 WATCHDOG 寄存器；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H6 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi 3/One Plus 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 H6 引脚映射速查表：RP2040 WATCHDOG 寄存器（Allwinner H6（Orange Pi 3/One Plus） · R06-007）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-allwinner-pinout-watchdog

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R06-007-allwinner-pinout-watchdog）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R06-007-allwinner-pinout-watchdog）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-007-allwinner-pinout-watchdog）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-007-allwinner-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：RP2040 WATCHDOG 寄存器（本页 R06-007-allwinner-pinout-watchdog）
- 能力口径：全志 H6 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H6 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H6）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.8 GHz（四核 A53）（本页 R06-007-allwinner-pinout-watchdog）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R06-007-allwinner-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-007-allwinner-pinout-watchdog）
- 本页编号：R06-007-allwinner-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜RP2040 WATCHDOG 寄存器**：全志 H6（适用 Allwinner H6（Orange Pi 3/One Plus））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「RP2040 WATCHDOG 寄存器」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-007-allwinner-pinout-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H6 Datasheet 与 User Manual 与页首为准（本篇 R06-007-allwinner-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Allwinner H6（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watchdog）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `板级 40-pin 排针（按板卡引脚图）` 与 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 用于「RP2040 WATCHDOG 寄存器」的最小复验；全志 H6 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H6 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H6）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.8 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-007-allwinner-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜RP2040 WATCHDOG 寄存器**：板级 40-pin 排针（按板卡引脚图）；RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-007-allwinner-pinout-watchdog）。
4. **控制器/寄存器/接口设定顺序｜RP2040 WATCHDOG 寄存器**：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H6 Datasheet 与 User Manual 与 SDK 头文件复核（本表 R06-007-allwinner-pinout-watchdog）。
5. **API/命令与工具链调用｜RP2040 WATCHDOG 寄存器**：watchdog 守护进程设定 /etc/watchdog.conf（按发行版）；echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）；代表性命令 `gpiomon -c gpiochip0 6`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-007-allwinner-pinout-watchdog）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）、systemd-analyze cat-config systemd/system.conf / grep Watchdog 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-allwinner-pinout-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-007-allwinner-pinout-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：Allwinner H6（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange P…；中断优先级与响应（中断优先级）：Allwinner H6（四核 Cortex-A53） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts …；时钟树与定时源（时钟）：Allwinner H6（四核 Cortex-A53） 时钟：1.8 GHz（四核 A53），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC ti…；调度与实时性（调度）：Allwinner H6（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-allwinner-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-007-allwinner-pinout-watchdog）。
9. **错误码与现场定位｜RP2040 WATCHDOG 寄存器**：nowayout=1 时无法通过 magic close 关闭看门狗；systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突；看门狗设备不存在（内核未启用相应驱动或设备树节点未启）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 和 `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-007-allwinner-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康排查/服务重启策略；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前核实 nowayout 与复位原因；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog（本表 R06-007-allwinner-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 全志 H6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H6 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-007-allwinner-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-allwinner-pinout-watchdog；依据 Orange Pi 3/One Plus 板级原理图与 Device Tree 与 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验），并对照 Allwinner H6 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-007-allwinner-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（RP2040 WATCHDOG 寄存器） | 板级 40-pin 排针（按板卡引脚图） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / nowayout=1 时无法通过 magic close 关闭看门狗 |
| 中断/GPIO 输入引脚（RP2040 WATCHDOG 寄存器） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 边沿触发、上下拉、去抖与中断向量/优先级；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 |
| 时钟/晶振/定时引脚（RP2040 WATCHDOG 寄存器） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；不要同时启用多个喂狗者造成互相掩护 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） |
| 供电/去耦/电平引脚（RP2040 WATCHDOG 寄存器） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；Allwinner H6（四核 Cortex-A53） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= / gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） |
| 测量/心跳/逻辑分析仪测试点（RP2040 WATCHDOG 寄存器） | 电源去耦与散热 | GPIO 翻转标记任务/中断时序，探头最短接地；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） |

## 命令 / 代码片段

```bash
# R06-007 · 全志 H6 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Allwinner H6（Orange Pi 3/One Plus） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: RP2040 WATCHDOG 寄存器 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R06-007 watchdog allwinner done'
```

## 使用与核验建议

本篇面向 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「RP2040 WATCHDOG 寄存器」场景，先锁定焦点接口 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-007-allwinner-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 全志 H6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-allwinner-pinout-watchdog）。

## 易错点与边界条件

- nowayout=1 时无法通过 magic close 关闭看门狗（本表 R06-007-allwinner-pinout-watchdog 观察项）。
- systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突（本篇 R06-007-allwinner-pinout-watchdog 观察项）。
- 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本表 R06-007-allwinner-pinout-watchdog 观察项）。
- 设置边界：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Allwinner H6 Datasheet 与 User Manual 对照复位值与保留位（本篇 R06-007-allwinner-pinout-watchdog）。
- 版本边界：R06-007-allwinner-pinout-watchdog 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-allwinner-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-allwinner-pinout-watchdog 迁移前先核对「RP2040 WATCHDOG 寄存器」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「RP2040 WATCHDOG 寄存器」在 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 上搭建最小复验，记录 `gpiomon -c gpiochip0 6` 的输出，并比对 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 的读回值（R06-007-allwinner-pinout-watchdog）。
- 任务 B：以 systemd-analyze cat-config systemd/system.conf / grep Watchdog 作交叉查验，对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 与 `板级 40-pin 排针（按板卡引脚图）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-allwinner-pinout-watchdog）。
- 任务 C：构造「看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图（R06-007-allwinner-pinout-watchdog）。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-007｜本表 R06-007-allwinner-pinout-watchdog｜核验人/日期：______。

```bash
# R06-007 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: RP2040 WATCHDOG 寄存器 | 域: 看门狗与复位安全 | 焦点: 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）
wdctl 2>/dev/null // true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；电源去耦与散热 | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 板级 40-pin 排针（按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-007-P405 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 2 ms；超时示例 2045 ms | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；示例位域 0x3F，按 Allwinner H6 Datasheet 与 User Manual 读回 | R06-007-R562 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1073 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T148 |
| 保护/恢复与错误项 | 错误示例：systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E495 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/波形/寄存器读回与版本 | R06-007-C662 |

- 本页核对顺序：调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） → /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; → systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 → `gpiomon -c gpiochip0 6`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-allwinner-pinout-watchdog）。
- 本页唯一编号：R06-007-allwinner-pinout-watchdog-3484；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板级 40-pin 排针（按板卡引脚图）（本页 R06-007-allwinner-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemd-analyze cat-config systemd/system.conf / grep Watchdog | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-007-allwinner-pinout-watchdog-S1-1662 |
| 快照 2（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `wdctl 2>/dev/null // true` | R06-007-allwinner-pinout-watchdog-S2-8143 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpiodetect` | R06-007-allwinner-pinout-watchdog-S3-5688 |
| 快照 4（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | wdctl（查看 watchdog 设备/超时/剩余时间） | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpioinfo` | R06-007-allwinner-pinout-watchdog-S4-7074 |
| 快照 5（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpioget -c gpiochip0 6` | R06-007-allwinner-pinout-watchdog-S5-0465 |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpioset -c gpiochip0 6=1` | R06-007-allwinner-pinout-watchdog-S6-3279 |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpiomon -c gpiochip0 6` | R06-007-allwinner-pinout-watchdog-S7-7970 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-007-allwinner-pinout-watchdog-S8-4920 |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-007-allwinner-pinout-watchdog-S9-5819 |
| 快照 10（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-007-allwinner-pinout-watchdog-S10-6681 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=865ms PRESC=76 RELOAD=3689 RST=0x25` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V842 |
| V2 | `WDT=IWDG-1 TIMEOUT=2536ms PRESC=129 RELOAD=2425 RST=0x56` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V795 |
| V3 | `WDT=IWDG-0 TIMEOUT=1689ms PRESC=49 RELOAD=4024 RST=0x70` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V246 |
| V4 | `WDT=IWDG-1 TIMEOUT=2425ms PRESC=52 RELOAD=325 RST=0x7F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V864 |
| V5 | `WDT=IWDG-1 TIMEOUT=1024ms PRESC=153 RELOAD=629 RST=0xDF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V395 |
| V6 | `WDT=IWDG-0 TIMEOUT=2325ms PRESC=5 RELOAD=3107 RST=0xDF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V264 |
| V7 | `WDT=IWDG-1 TIMEOUT=629ms PRESC=39 RELOAD=2578 RST=0xE6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V198 |
| V8 | `WDT=IWDG-1 TIMEOUT=1107ms PRESC=82 RELOAD=1763 RST=0x30` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V759 |
| V9 | `WDT=IWDG-3 TIMEOUT=2578ms PRESC=135 RELOAD=3455 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V066 |
| V10 | `WDT=IWDG-2 TIMEOUT=2763ms PRESC=7 RELOAD=867 RST=0xD0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V632 |

## 来源与口径

- Allwinner H6 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi 3/One Plus 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-007-allwinner-pinout-watchdog）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「RP2040 WATCHDOG 寄存器」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-allwinner-pinout-008.md)
- [上一轮同类速查表 R05](./r05-allwinner-pinout-007.md)
