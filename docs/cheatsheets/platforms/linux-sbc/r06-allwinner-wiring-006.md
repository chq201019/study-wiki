---
title: "全志 A64 模块接线速查表：看门狗在 Tickless 下的处理（Allwinner A64（Pine64/Orange Pi Win） · R06-006）"
description: "全志 A64 模块接线速查表：看门狗在 Tickless 下的处理；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Pine64 / Orange Pi Win 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 A64 模块接线速查表：看门狗在 Tickless 下的处理（Allwinner A64（Pine64/Orange Pi Win） · R06-006）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-allwinner-wiring-watchdog

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R06-006-allwinner-wiring-watchdog）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R06-006-allwinner-wiring-watchdog）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R06-006-allwinner-wiring-watchdog）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-006-allwinner-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗在 Tickless 下的处理（本页 R06-006-allwinner-wiring-watchdog）
- 能力口径：全志 A64 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner A64 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（A64）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.15 GHz（四核 A53）（本页 R06-006-allwinner-wiring-watchdog）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R06-006-allwinner-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-006-allwinner-wiring-watchdog）
- 本页编号：R06-006-allwinner-wiring-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗在 Tickless 下的处理**：全志 A64（适用 Allwinner A64（Pine64/Orange Pi Win））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「看门狗在 Tickless 下的处理」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-006-allwinner-wiring-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner A64 Datasheet 与 User Manual 与页首为准（本表 R06-006-allwinner-wiring-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Allwinner A64（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watchdog）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `板级 40-pin 排针（按板卡引脚图）` 与 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 用于「看门狗在 Tickless 下的处理」的最小复验；全志 A64 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner A64 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（A64）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.15 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-006-allwinner-wiring-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗在 Tickless 下的处理**：板级 40-pin 排针（按板卡引脚图）；RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-006-allwinner-wiring-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗在 Tickless 下的处理**：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner A64 Datasheet 与 User Manual 与 SDK 头文件复核（本表 R06-006-allwinner-wiring-watchdog）。
5. **API/命令与工具链调用｜看门狗在 Tickless 下的处理**：systemd-analyze cat-config systemd/system.conf / grep Watchdog；watchdog 守护进程设置 /etc/watchdog.conf（按发行版）；代表性命令 `gpiodetect`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-006-allwinner-wiring-watchdog）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 电源去耦与散热、看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-allwinner-wiring-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-allwinner-wiring-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：Allwinner A64（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 …；中断优先级与响应（中断优先级）：Allwinner A64（四核 Cortex-A53） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts…；时钟树与定时源（时钟）：Allwinner A64（四核 Cortex-A53） 时钟：1.15 GHz（四核 A53），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；调度与实时性（调度）：Allwinner A64（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-006-allwinner-wiring-watchdog）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-allwinner-wiring-watchdog）。
9. **错误码与现场定位｜看门狗在 Tickless 下的处理**：pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 和 `gpioinfo` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-006-allwinner-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前核实 nowayout 与复位原因；切勿并启用多个喂狗者造成互相掩护；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 电源去耦与散热 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本篇 R06-006-allwinner-wiring-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 全志 A64 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 A64 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-006-allwinner-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-allwinner-wiring-watchdog；根据 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验） 与 Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验），并对照 Allwinner A64 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-allwinner-wiring-watchdog）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 调试探针/共地接线：板级 40-pin 排针（按板卡引脚图） | Allwinner A64（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watchdog）；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 先断电量线再上电；pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；适配 Allwinner A64（Pine64/Orange Pi Win） 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 中断按键/GPIO 测试点：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；不要同时启用多个喂狗者造成互相掩护 | 先断电量线再上电；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；适配 Allwinner A64（Pine64/Orange Pi Win） 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 逻辑分析仪/示波器探头：调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间；Allwinner A64（四核 Cortex-A53） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 先断电量线再上电；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；适配 Allwinner A64（Pine64/Orange Pi Win） 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 供电/去耦/电平转换：普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | Allwinner A64（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watchdog）；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 先断电量线再上电；nowayout=1 时无法通过 magic close 关闭看门狗；适配 Allwinner A64（Pine64/Orange Pi Win） 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 看门狗/复位/心跳监测接线：电源去耦与散热 | 应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 先断电量线再上电；systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突；适配 Allwinner A64（Pine64/Orange Pi Win） 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-006 · 全志 A64 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Allwinner A64（Pine64/Orange Pi Win） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x
# 主题: 看门狗在 Tickless 下的处理 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect
gpioinfo
echo 'verify R06-006 watchdog allwinner done'
```

## 使用与核验建议

本表面向 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「看门狗在 Tickless 下的处理」场景，先锁定焦点接口 电源去耦与散热 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-006-allwinner-wiring-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 全志 A64 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-allwinner-wiring-watchdog）。

## 易错点与边界条件

- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）（本篇 R06-006-allwinner-wiring-watchdog 观察项）。
- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本篇 R06-006-allwinner-wiring-watchdog 观察项）。
- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本篇 R06-006-allwinner-wiring-watchdog 观察项）。
- 复现边界：R06-006 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-006-allwinner-wiring-watchdog）。
- 版本边界：R06-006-allwinner-wiring-watchdog 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-allwinner-wiring-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-allwinner-wiring-watchdog 迁移前先核对「看门狗在 Tickless 下的处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源去耦与散热 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「看门狗在 Tickless 下的处理」在 电源去耦与散热 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 的读回值（R06-006-allwinner-wiring-watchdog）。
- 任务 B：以 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 作交叉核对，对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 与 `板级 40-pin 排针（按板卡引脚图）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-allwinner-wiring-watchdog）。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本表定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-006-allwinner-wiring-watchdog）。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-006｜本表 R06-006-allwinner-wiring-watchdog｜核验人/日期：______。

```bash
# R06-006 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 看门狗在 Tickless 下的处理 | 域: 看门狗与复位安全 | 焦点: 电源去耦与散热
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls -l /dev/watchdog* 2>/dev/null // true
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；电源去耦与散热 | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 板级 40-pin 排针（按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-006-P814 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 13 ms；超时示例 2522 ms | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；示例位域 0x6C，按 Allwinner A64 Datasheet 与 User Manual 读回 | R06-006-R403 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1872 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T807 |
| 保护/恢复与错误项 | 错误示例：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E155 |
| 复核命令与证据 | `gpiodetect` | Allwinner A64（Pine64/Orange Pi Win）；保留日志/波形/寄存器读回与版本 | R06-006-C672 |

- 本页核对顺序：调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） → /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; → 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-allwinner-wiring-watchdog）。
- 本页唯一编号：R06-006-allwinner-wiring-watchdog-1044；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板级 40-pin 排针（按板卡引脚图）（本页 R06-006-allwinner-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpioset -c gpiochip0 6=1` | R06-006-allwinner-wiring-watchdog-S1-4650 |
| 快照 2（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpiomon -c gpiochip0 6` | R06-006-allwinner-wiring-watchdog-S2-3521 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-006-allwinner-wiring-watchdog-S3-0655 |
| 快照 4（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-006-allwinner-wiring-watchdog-S4-8977 |
| 快照 5（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-006-allwinner-wiring-watchdog-S5-7767 |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `wdctl 2>/dev/null // true` | R06-006-allwinner-wiring-watchdog-S6-3522 |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiodetect` | R06-006-allwinner-wiring-watchdog-S7-1717 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpioinfo` | R06-006-allwinner-wiring-watchdog-S8-4661 |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpioget -c gpiochip0 6` | R06-006-allwinner-wiring-watchdog-S9-8912 |
| 快照 10（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioset -c gpiochip0 6=1` | R06-006-allwinner-wiring-watchdog-S10-7405 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=234ms PRESC=187 RELOAD=2767 RST=0x5A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V279 |
| V2 | `WDT=IWDG-2 TIMEOUT=2947ms PRESC=59 RELOAD=1722 RST=0xD7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V630 |
| V3 | `WDT=IWDG-3 TIMEOUT=767ms PRESC=198 RELOAD=2314 RST=0x99` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V964 |
| V4 | `WDT=IWDG-3 TIMEOUT=1722ms PRESC=130 RELOAD=473 RST=0x34` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V642 |
| V5 | `WDT=IWDG-2 TIMEOUT=2314ms PRESC=177 RELOAD=507 RST=0x7C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V778 |
| V6 | `WDT=IWDG-2 TIMEOUT=1473ms PRESC=131 RELOAD=476 RST=0x4B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V325 |
| V7 | `WDT=IWDG-1 TIMEOUT=2507ms PRESC=20 RELOAD=2096 RST=0xDF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V612 |
| V8 | `WDT=IWDG-3 TIMEOUT=476ms PRESC=248 RELOAD=255 RST=0xC1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V206 |
| V9 | `WDT=IWDG-0 TIMEOUT=2096ms PRESC=211 RELOAD=4041 RST=0x94` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V957 |
| V10 | `WDT=IWDG-0 TIMEOUT=1255ms PRESC=229 RELOAD=171 RST=0xD9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V670 |

## 来源与口径

- Allwinner A64 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Pine64 / Orange Pi Win 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-006-allwinner-wiring-watchdog）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「看门狗在 Tickless 下的处理」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-allwinner-wiring-007.md)
- [上一轮同类速查表 R05](./r05-allwinner-wiring-006.md)
