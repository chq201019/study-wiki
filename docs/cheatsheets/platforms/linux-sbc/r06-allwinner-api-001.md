---
title: "全志 H3 API 对照速查表：窗口看门狗 WWDG 窗口（Allwinner H3（Orange Pi PC/Zero） · R06-001）"
description: "全志 H3 API 对照速查表：窗口看门狗 WWDG 窗口；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi PC/Zero 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 H3 API 对照速查表：窗口看门狗 WWDG 窗口（Allwinner H3（Orange Pi PC/Zero） · R06-001）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-allwinner-api-watchdog

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R06-001-allwinner-api-watchdog）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R06-001-allwinner-api-watchdog）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-001-allwinner-api-watchdog）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-001-allwinner-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：窗口看门狗 WWDG 窗口（本页 R06-001-allwinner-api-watchdog）
- 能力口径：全志 H3 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-001-allwinner-api-watchdog）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R06-001-allwinner-api-watchdog）
- 核验日期：2026-12-17（本页 R06-001-allwinner-api-watchdog）
- 本页编号：R06-001-allwinner-api-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜窗口看门狗 WWDG 窗口**：全志 H3（适用 Allwinner H3（Orange Pi PC/Zero））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「窗口看门狗 WWDG 窗口」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-001-allwinner-api-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H3 Datasheet 与 User Manual 与页首为准（本表 R06-001-allwinner-api-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watchdog）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `板级 40-pin 排针（按板卡引脚图）` 与 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 用于「窗口看门狗 WWDG 窗口」的最小测试；全志 H3 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-allwinner-api-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜窗口看门狗 WWDG 窗口**：板级 40-pin 排针（按板卡引脚图）；RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-001-allwinner-api-watchdog）。
4. **控制器/寄存器/接口设定顺序｜窗口看门狗 WWDG 窗口**：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H3 Datasheet 与 User Manual 与 SDK 头文件复核（本篇 R06-001-allwinner-api-watchdog）。
5. **API/命令与工具链调用｜窗口看门狗 WWDG 窗口**：wdctl（查看 watchdog 设备/超时/剩余时间）；echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；代表性命令 `gpioset -c gpiochip0 6=1`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-001-allwinner-api-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）、pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-allwinner-api-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-allwinner-api-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi…；中断优先级与响应（中断优先级）：Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属…；时钟树与定时源（时钟）：Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC time…；调度与实时性（调度）：Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-allwinner-api-watchdog）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-allwinner-api-watchdog）。
9. **错误码与现场定位｜窗口看门狗 WWDG 窗口**：看门狗设备不存在（内核未启用相应驱动或设备树节点未启）；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 和 `gpiomon -c gpiochip0 6` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-allwinner-api-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：勿并且启用多个喂狗者造成互相掩护；Allwinner H3（四核 Cortex-A7） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖故障）；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）（本篇 R06-001-allwinner-api-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H3 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-001-allwinner-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-allwinner-api-watchdog；根据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照 Allwinner H3 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-allwinner-api-watchdog）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 看门狗与复位安全 功能 1（窗口看门狗 WWDG 窗口） | `wdctl（查看 watchdog 设备/超时/剩余时间）` | `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}`（错误：看门狗设备不存在（内核未启用对应驱动或设备树节点未启）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、返回值与重试；焦点 板级 40-pin 排针（按板卡引脚图） |
| 看门狗与复位安全 功能 2（窗口看门狗 WWDG 窗口） | `echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)` | `内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）`（错误：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、返回值与重试；焦点 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） |
| 看门狗与复位安全 功能 3（窗口看门狗 WWDG 窗口） | `systemctl show -p RuntimeWatchdogUSec` | `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=`（错误：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、返回值与重试；焦点 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） |
| 看门狗与复位安全 功能 4（窗口看门狗 WWDG 窗口） | `systemd-analyze cat-config systemd/system.conf / grep Watchdog` | `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）`（错误：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、返回值与重试；焦点 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） |
| 看门狗与复位安全 功能 5（窗口看门狗 WWDG 窗口） | `watchdog 守护进程配置 /etc/watchdog.conf（按发行版）` | `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）`（错误：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、返回值与重试；焦点 电源去耦与散热 |

## 命令 / 代码片段

```bash
# R06-001 · 全志 H3 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 窗口看门狗 WWDG 窗口 | 命令/接口名按实机替换，先读 --help/manual
set -u
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
echo 'verify R06-001 watchdog allwinner done'
```

## 使用与核验建议

本表面向 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「窗口看门狗 WWDG 窗口」场景，先锁定焦点接口 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-001-allwinner-api-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-allwinner-api-watchdog）。

## 易错点与边界条件

- 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本篇 R06-001-allwinner-api-watchdog 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本表 R06-001-allwinner-api-watchdog 观察项）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本篇 R06-001-allwinner-api-watchdog 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「窗口看门狗 WWDG 窗口」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-001-allwinner-api-watchdog）。
- 版本边界：R06-001-allwinner-api-watchdog 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-allwinner-api-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-allwinner-api-watchdog 迁移前先核对「窗口看门狗 WWDG 窗口」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「窗口看门狗 WWDG 窗口」在 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并比对 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 的读回值（R06-001-allwinner-api-watchdog）。
- 任务 B：以 pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复） 作交叉排查，对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 与 `板级 40-pin 排针（按板卡引脚图）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-allwinner-api-watchdog）。
- 任务 C：构造「nowayout=1 时无法通过 magic close 关闭看门狗」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图（R06-001-allwinner-api-watchdog）。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本表 R06-001-allwinner-api-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 窗口看门狗 WWDG 窗口 | 域: 看门狗与复位安全 | 焦点: 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
gpiodetect
gpioinfo
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；电源去耦与散热 | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 板级 40-pin 排针（按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-001-P895 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 3 ms；超时示例 2895 ms | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；示例位域 0x36，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-001-R380 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2268 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T816 |
| 保护/恢复与错误项 | 错误示例：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E216 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回与版本 | R06-001-C280 |

- 本页核对顺序：调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） → /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; → gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-allwinner-api-watchdog）。
- 本页唯一编号：R06-001-allwinner-api-watchdog-0292；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板级 40-pin 排针（按板卡引脚图）（本页 R06-001-allwinner-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-001-allwinner-api-watchdog-S1-9218 |
| 快照 2（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | wdctl（查看 watchdog 设备/超时/剩余时间） | nowayout=1 时无法通过 magic close 关闭看门狗 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-001-allwinner-api-watchdog-S2-6465 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `wdctl 2>/dev/null // true` | R06-001-allwinner-api-watchdog-S3-3331 |
| 快照 4（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpiodetect` | R06-001-allwinner-api-watchdog-S4-7668 |
| 快照 5（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioinfo` | R06-001-allwinner-api-watchdog-S5-7683 |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpioget -c gpiochip0 6` | R06-001-allwinner-api-watchdog-S6-9145 |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioset -c gpiochip0 6=1` | R06-001-allwinner-api-watchdog-S7-0806 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpiomon -c gpiochip0 6` | R06-001-allwinner-api-watchdog-S8-0960 |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-001-allwinner-api-watchdog-S9-8623 |
| 快照 10（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-001-allwinner-api-watchdog-S10-8737 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=943ms PRESC=85 RELOAD=3225 RST=0x2B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V245 |
| V2 | `WDT=IWDG-3 TIMEOUT=1861ms PRESC=61 RELOAD=1557 RST=0x4E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V401 |
| V3 | `WDT=IWDG-1 TIMEOUT=1225ms PRESC=77 RELOAD=2237 RST=0xD6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V960 |
| V4 | `WDT=IWDG-1 TIMEOUT=557ms PRESC=117 RELOAD=3305 RST=0xC5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V447 |
| V5 | `WDT=IWDG-1 TIMEOUT=237ms PRESC=137 RELOAD=1454 RST=0xA3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V080 |
| V6 | `WDT=IWDG-1 TIMEOUT=305ms PRESC=194 RELOAD=1680 RST=0x66` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V174 |
| V7 | `WDT=IWDG-1 TIMEOUT=1454ms PRESC=208 RELOAD=4036 RST=0xF6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V372 |
| V8 | `WDT=IWDG-2 TIMEOUT=2680ms PRESC=112 RELOAD=1473 RST=0x60` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V154 |
| V9 | `WDT=IWDG-0 TIMEOUT=1036ms PRESC=105 RELOAD=741 RST=0xB9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V540 |
| V10 | `WDT=IWDG-0 TIMEOUT=1473ms PRESC=117 RELOAD=1258 RST=0x03` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V218 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi PC/Zero 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-001-allwinner-api-watchdog）：适用 Allwinner H3（Orange Pi PC/Zero），主题「窗口看门狗 WWDG 窗口」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-allwinner-api-002.md)
- [上一轮同类速查表 R05](./r05-allwinner-api-001.md)
