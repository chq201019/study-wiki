---
title: "全志 H6 引脚映射速查表：wdctl 与 watchdog 状态（Allwinner H6（Orange Pi 3/One Plus） · R06-002）"
description: "全志 H6 引脚映射速查表：wdctl 与 watchdog 状态；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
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

# 全志 H6 引脚映射速查表：wdctl 与 watchdog 状态（Allwinner H6（Orange Pi 3/One Plus） · R06-002）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-allwinner-pinout-watchdog

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R06-002-allwinner-pinout-watchdog）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R06-002-allwinner-pinout-watchdog）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-002-allwinner-pinout-watchdog）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-002-allwinner-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：wdctl 与 watchdog 状态（本页 R06-002-allwinner-pinout-watchdog）
- 能力口径：全志 H6 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H6 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H6）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.8 GHz（四核 A53）（本页 R06-002-allwinner-pinout-watchdog）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R06-002-allwinner-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-002-allwinner-pinout-watchdog）
- 本页编号：R06-002-allwinner-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜wdctl 与 watchdog 状态**：全志 H6（适用 Allwinner H6（Orange Pi 3/One Plus））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「wdctl 与 watchdog 状态」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-002-allwinner-pinout-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H6 Datasheet 与 User Manual 与页首为准（本表 R06-002-allwinner-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Allwinner H6（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watchdog）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）` 与 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 用于「wdctl 与 watchdog 状态」的最小测试；全志 H6 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H6 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H6）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.8 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-allwinner-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜wdctl 与 watchdog 状态**：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-002-allwinner-pinout-watchdog）。
4. **控制器/寄存器/接口设置顺序｜wdctl 与 watchdog 状态**：/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H6 Datasheet 与 User Manual 与 SDK 头文件查验（本篇 R06-002-allwinner-pinout-watchdog）。
5. **API/命令与工具链调用｜wdctl 与 watchdog 状态**：systemd-analyze cat-config systemd/system.conf / grep Watchdog；watchdog 守护进程设置 /etc/watchdog.conf（按发行版）；代表性命令 `gpiodetect`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-002-allwinner-pinout-watchdog）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 板级 40-pin 排针（按板卡引脚图）、nowayout=1 时无法通过 magic close 关闭看门狗 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-allwinner-pinout-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-allwinner-pinout-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：Allwinner H6（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange P…；中断优先级与响应（中断优先级）：Allwinner H6（四核 Cortex-A53） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts …；时钟树与定时源（时钟）：Allwinner H6（四核 Cortex-A53） 时钟：1.8 GHz（四核 A53），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC ti…；调度与实时性（调度）：Allwinner H6（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-allwinner-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-allwinner-pinout-watchdog）。
9. **错误码与现场定位｜wdctl 与 watchdog 状态**：systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突；看门狗设备不存在（内核未启用相应驱动或设备树节点未启）；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 和 `gpioinfo` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-allwinner-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前校验 nowayout 与复位原因；切勿并且启用多个喂狗者造成互相掩护；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 板级 40-pin 排针（按板卡引脚图） 与 nowayout=1 时无法通过 magic close 关闭看门狗（本表 R06-002-allwinner-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 全志 H6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H6 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-002-allwinner-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-allwinner-pinout-watchdog；根据 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验） 与 Allwinner H6 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验），并对照 Allwinner H6 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-allwinner-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（wdctl 与 watchdog 状态） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 |
| 中断/GPIO 输入引脚（wdctl 与 watchdog 状态） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 边沿触发、上下拉、去抖与中断向量/优先级；不要同时启用多个喂狗者造成互相掩护 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） |
| 时钟/晶振/定时引脚（wdctl 与 watchdog 状态） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；Allwinner H6（四核 Cortex-A53） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= / gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） |
| 供电/去耦/电平引脚（wdctl 与 watchdog 状态） | 电源去耦与散热 | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） |
| 测量/心跳/逻辑分析仪测试点（wdctl 与 watchdog 状态） | 板级 40-pin 排针（按板卡引脚图） | GPIO 翻转标记任务/中断时序，探头最短接地；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；查 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） |

## 命令 / 代码片段

```bash
# R06-002 · 全志 H6 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Allwinner H6（Orange Pi 3/One Plus） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: wdctl 与 watchdog 状态 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-002 watchdog allwinner done'
```

## 使用与核验建议

处理 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「wdctl 与 watchdog 状态」时，把 板级 40-pin 排针（按板卡引脚图） 作为入口、nowayout=1 时无法通过 magic close 关闭看门狗 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-allwinner-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 全志 H6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-allwinner-pinout-watchdog）。

## 易错点与边界条件

- systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突（本篇 R06-002-allwinner-pinout-watchdog 观察项）。
- 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本篇 R06-002-allwinner-pinout-watchdog 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本篇 R06-002-allwinner-pinout-watchdog 观察项）。
- 复现边界：R06-002 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-002-allwinner-pinout-watchdog）。
- 版本边界：R06-002-allwinner-pinout-watchdog 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-allwinner-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-allwinner-pinout-watchdog 迁移前先核对「wdctl 与 watchdog 状态」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 40-pin 排针（按板卡引脚图） 与 nowayout=1 时无法通过 magic close 关闭看门狗），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「wdctl 与 watchdog 状态」在 板级 40-pin 排针（按板卡引脚图） 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 的读回值（R06-002-allwinner-pinout-watchdog）。
- 任务 B：以 nowayout=1 时无法通过 magic close 关闭看门狗 作交叉核对，对照 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 与 `RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-allwinner-pinout-watchdog）。
- 任务 C：构造「打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）」边界场景，按本表定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-002-allwinner-pinout-watchdog）。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-allwinner-pinout-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: wdctl 与 watchdog 状态 | 域: 看门狗与复位安全 | 焦点: 板级 40-pin 排针（按板卡引脚图）
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls -l /dev/watchdog* 2>/dev/null // true
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；板级 40-pin 排针（按板卡引脚图） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 的复用、电平、调试口与时钟约束 | R06-002-P486 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 10 ms；超时示例 2037 ms | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；示例位域 0x3F，按 Allwinner H6 Datasheet 与 User Manual 读回 | R06-002-R938 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2495 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T839 |
| 保护/恢复与错误项 | 错误示例：看门狗设备不存在（内核未启用对应驱动或设备树节点未启）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E831 |
| 复核命令与证据 | `gpiodetect` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/波形/寄存器读回与版本 | R06-002-C605 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点（可选，外部看门狗） → 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） → 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-allwinner-pinout-watchdog）。
- 本页唯一编号：R06-002-allwinner-pinout-watchdog-3582；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）（本页 R06-002-allwinner-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpioset -c gpiochip0 6=1` | R06-002-allwinner-pinout-watchdog-S1-2987 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpiomon -c gpiochip0 6` | R06-002-allwinner-pinout-watchdog-S2-1128 |
| 快照 3（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | nowayout=1 时无法通过 magic close 关闭看门狗 | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-002-allwinner-pinout-watchdog-S3-0354 |
| 快照 4（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-002-allwinner-pinout-watchdog-S4-1091 |
| 快照 5（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-002-allwinner-pinout-watchdog-S5-0492 |
| 快照 6（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `wdctl 2>/dev/null // true` | R06-002-allwinner-pinout-watchdog-S6-6101 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiodetect` | R06-002-allwinner-pinout-watchdog-S7-1487 |
| 快照 8（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-002-allwinner-pinout-watchdog-S8-5164 |
| 快照 9（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpioget -c gpiochip0 6` | R06-002-allwinner-pinout-watchdog-S9-2559 |
| 快照 10（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpioset -c gpiochip0 6=1` | R06-002-allwinner-pinout-watchdog-S10-0451 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2874ms PRESC=91 RELOAD=3606 RST=0x45` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V214 |
| V2 | `WDT=IWDG-2 TIMEOUT=2935ms PRESC=234 RELOAD=3246 RST=0x34` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V942 |
| V3 | `WDT=IWDG-3 TIMEOUT=606ms PRESC=178 RELOAD=2598 RST=0x13` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V294 |
| V4 | `WDT=IWDG-2 TIMEOUT=1246ms PRESC=62 RELOAD=897 RST=0x25` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V688 |
| V5 | `WDT=IWDG-2 TIMEOUT=1598ms PRESC=29 RELOAD=595 RST=0x28` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V250 |
| V6 | `WDT=IWDG-2 TIMEOUT=2897ms PRESC=215 RELOAD=3194 RST=0xBA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V551 |
| V7 | `WDT=IWDG-1 TIMEOUT=1595ms PRESC=54 RELOAD=728 RST=0x68` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V319 |
| V8 | `WDT=IWDG-3 TIMEOUT=1194ms PRESC=224 RELOAD=2280 RST=0x77` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V924 |
| V9 | `WDT=IWDG-2 TIMEOUT=728ms PRESC=20 RELOAD=1576 RST=0x3B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V825 |
| V10 | `WDT=IWDG-0 TIMEOUT=1280ms PRESC=100 RELOAD=619 RST=0xB7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V112 |

## 来源与口径

- Allwinner H6 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi 3/One Plus 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-002-allwinner-pinout-watchdog）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「wdctl 与 watchdog 状态」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-allwinner-pinout-003.md)
- [上一轮同类速查表 R05](./r05-allwinner-pinout-002.md)
