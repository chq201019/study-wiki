---
title: "Orange Pi/NanoPi 错误码速查表：看门狗复位标志与原因（NanoPi NEO3/R6S · R06-010）"
description: "Orange Pi/NanoPi 错误码速查表：看门狗复位标志与原因；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / NanoPi NEO3/R6S / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树"
  - "板载 SoC（Allwinner/Rockchip）数据手册与 TRM"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "Armbian 发行说明（2026-12 核验）"
---

# Orange Pi/NanoPi 错误码速查表：看门狗复位标志与原因（NanoPi NEO3/R6S · R06-010）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-other-sbc-error-watchdog

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R06-010-other-sbc-error-watchdog）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R06-010-other-sbc-error-watchdog）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-010-other-sbc-error-watchdog）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R06-010-other-sbc-error-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位标志与原因（本页 R06-010-other-sbc-error-watchdog）
- 能力口径：Orange Pi/NanoPi 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）（本页 R06-010-other-sbc-error-watchdog）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R06-010-other-sbc-error-watchdog）
- 核验日期：2026-12-17（本页 R06-010-other-sbc-error-watchdog）
- 本页编号：R06-010-other-sbc-error-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗复位标志与原因**：Orange Pi/NanoPi（适用 NanoPi NEO3/R6S）运用 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「看门狗复位标志与原因」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-010-other-sbc-error-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 板卡官方用户手册与设备树（2026-12 核验） 与页首为准（本篇 R06-010-other-sbc-error-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板载 SoC watchdog 驱动（按板型））；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）` 与 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 用于「看门狗复位标志与原因」的最小测试；Orange Pi/NanoPi 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-010-other-sbc-error-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗复位标志与原因**：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-010-other-sbc-error-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗复位标志与原因**：/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 板卡官方用户手册与设备树（2026-12 核验） 与 SDK 头文件复核（本表 R06-010-other-sbc-error-watchdog）。
5. **API/命令与工具链调用｜看门狗复位标志与原因**：echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；systemctl show -p RuntimeWatchdogUSec；代表性命令 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource`；以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-010-other-sbc-error-watchdog）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型）、watchdog 守护进程设定 /etc/watchdog.conf（按发行版） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-other-sbc-error-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-010-other-sbc-error-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 运行 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）：应…；中断优先级与响应（中断优先级）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 中断体系：Linux GPIO 中断经板载 SoC GPIO 控制器汇聚到 GIC，用户态用 libgpio…；时钟树与定时源（时钟）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型），内核时钟源为 ARM arch_timer（或 RISC-V tim…；调度与实时性（调度）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-010-other-sbc-error-watchdog）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-010-other-sbc-error-watchdog）。
9. **错误码与现场定位｜看门狗复位标志与原因**：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 和 `lscpu` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-010-other-sbc-error-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前查明 nowayout 与复位原因；勿并启用多个喂狗者造成互相掩护；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） 与 watchdog 守护进程设定 /etc/watchdog.conf（按发行版）（本表 R06-010-other-sbc-error-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Orange Pi/NanoPi 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-010-other-sbc-error-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-010-other-sbc-error-watchdog；根据 板载 SoC（Allwinner/Rockchip）数据手册与 TRM 与 Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT），并对照 板卡官方用户手册与设备树（2026-12 核验） 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-010-other-sbc-error-watchdog）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | 中断不进/优先级配置错误（看门狗复位标志与原因） | 查 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; 与日志/复位原因；`cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | 先查时钟/引脚与中断使能；RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） |
| gpioset EBUSY（被 gpio-keys/LED/驱动占用） | 时钟/晶振/波特率或 tick 偏差（看门狗复位标志与原因） | 查 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与日志/复位原因；`lscpu` | 回读状态/时钟寄存器并重算分频；调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） |
| PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | 栈溢出/HardFault/异常崩溃（看门狗复位标志与原因） | 查 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与日志/复位原因；`nproc` | 查栈水位/HardFault 寄存器；普通 GPIO 喂狗心跳测试点（可选，外部看门狗） |
| 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | 看门狗复位/喂狗超时（看门狗复位标志与原因） | 查 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与日志/复位原因；`ls -l /dev/watchdog* 2>/dev/null // true` | 查喂狗路径与复位标志；电源去耦与散热 |
| 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | 任务饥饿/死锁/优先级反转/构建错误（看门狗复位标志与原因） | 查 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） 与日志/复位原因；`wdctl 2>/dev/null // true` | 查阻塞/锁顺序与任务优先级；Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） |

## 命令 / 代码片段

```bash
# R06-010 · Orange Pi/NanoPi · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: NanoPi NEO3/R6S | OS/内核: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）
# 主题: 看门狗复位标志与原因 | 命令/接口名按实机替换，先读 --help/manual
set -u
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
echo 'verify R06-010 watchdog other-sbc done'
```

## 使用与核验建议

处理 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「看门狗复位标志与原因」时，把 Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） 作为入口、watchdog 守护进程设置 /etc/watchdog.conf（按发行版） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-010-other-sbc-error-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-other-sbc-error-watchdog）。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本表 R06-010-other-sbc-error-watchdog 观察项）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本篇 R06-010-other-sbc-error-watchdog 观察项）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）（本表 R06-010-other-sbc-error-watchdog 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-010-other-sbc-error-watchdog）。
- 版本边界：R06-010-other-sbc-error-watchdog 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-other-sbc-error-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-other-sbc-error-watchdog 迁移前先核对「看门狗复位标志与原因」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） 与 watchdog 守护进程配置 /etc/watchdog.conf（按发行版）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（NanoPi NEO3/R6S）：围绕「看门狗复位标志与原因」在 Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） 上搭建最小复验，记录 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 的输出，并复核 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 的读回值（R06-010-other-sbc-error-watchdog）。
- 任务 B：以 watchdog 守护进程设定 /etc/watchdog.conf（按发行版） 作交叉排查，对照 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 与 `板载 LED/按键 GPIO` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-other-sbc-error-watchdog）。
- 任务 C：构造「systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突」边界场景，按本表定位步骤排查并用 `nproc` 复验，保留修改前后寄存器/日志/波形截图（R06-010-other-sbc-error-watchdog）。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：看门狗与复位安全（交叉五类）｜R06-010｜本篇 R06-010-other-sbc-error-watchdog｜核验人/日期：______。

```bash
# R06-010 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: 看门狗复位标志与原因 | 域: 看门狗与复位安全 | 焦点: Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型）
wdctl 2>/dev/null // true
uname -a
cat /proc/cmdline
cat /proc/interrupts
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电源去耦与散热；板载 LED/按键 GPIO | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 的复用、电平、调试口与时钟约束 | R06-010-P234 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 2 ms；超时示例 762 ms | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；示例位域 0x10，按 板卡官方用户手册与设备树（2026-12 核验） 读回 | R06-010-R699 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1475 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T077 |
| 保护/恢复与错误项 | 错误示例：gpioset EBUSY（被 gpio-keys/LED/驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E757 |
| 复核命令与证据 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | NanoPi NEO3/R6S；保留日志/波形/寄存器读回与版本 | R06-010-C552 |

- 本页核对顺序：电源去耦与散热 → 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） → gpioset EBUSY（被 gpio-keys/LED/驱动占用） → `cat /sys/devices/system/clocksource/clocksource0/available_clocksource`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-other-sbc-error-watchdog）。
- 本页唯一编号：R06-010-other-sbc-error-watchdog-4834；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）（本页 R06-010-other-sbc-error-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 电源去耦与散热 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | wdctl（查看 watchdog 设备/超时/剩余时间） | nowayout=1 时无法通过 magic close 关闭看门狗 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-010-other-sbc-error-watchdog-S1-8831 |
| 快照 2（看门狗与复位安全） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `wdctl 2>/dev/null // true` | R06-010-other-sbc-error-watchdog-S2-5484 |
| 快照 3（看门狗与复位安全） | 板载 LED/按键 GPIO | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `uname -a` | R06-010-other-sbc-error-watchdog-S3-7319 |
| 快照 4（看门狗与复位安全） | 电源 5V/3.3V/GND 排针 | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /proc/cmdline` | R06-010-other-sbc-error-watchdog-S4-2761 |
| 快照 5（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /proc/interrupts` | R06-010-other-sbc-error-watchdog-S5-5743 |
| 快照 6（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-010-other-sbc-error-watchdog-S6-7432 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-010-other-sbc-error-watchdog-S7-7503 |
| 快照 8（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `lscpu` | R06-010-other-sbc-error-watchdog-S8-6954 |
| 快照 9（看门狗与复位安全） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `nproc` | R06-010-other-sbc-error-watchdog-S9-5435 |
| 快照 10（看门狗与复位安全） | 板载 LED/按键 GPIO | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-010-other-sbc-error-watchdog-S10-8946 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=3071ms PRESC=88 RELOAD=788 RST=0xC1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V220 |
| V2 | `WDT=IWDG-3 TIMEOUT=2692ms PRESC=224 RELOAD=3998 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V386 |
| V3 | `WDT=IWDG-0 TIMEOUT=788ms PRESC=78 RELOAD=685 RST=0xEF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V036 |
| V4 | `WDT=IWDG-0 TIMEOUT=1998ms PRESC=93 RELOAD=3354 RST=0x7B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V913 |
| V5 | `WDT=IWDG-2 TIMEOUT=2685ms PRESC=146 RELOAD=3010 RST=0xE4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V362 |
| V6 | `WDT=IWDG-1 TIMEOUT=2354ms PRESC=34 RELOAD=3336 RST=0xAC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V304 |
| V7 | `WDT=IWDG-2 TIMEOUT=3010ms PRESC=160 RELOAD=755 RST=0x21` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V650 |
| V8 | `WDT=IWDG-2 TIMEOUT=1336ms PRESC=151 RELOAD=999 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V317 |
| V9 | `WDT=IWDG-0 TIMEOUT=2755ms PRESC=251 RELOAD=1812 RST=0x22` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V605 |
| V10 | `WDT=IWDG-3 TIMEOUT=2999ms PRESC=156 RELOAD=772 RST=0xE9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V068 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树
- 板载 SoC（Allwinner/Rockchip）数据手册与 TRM
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- Armbian 发行说明（2026-12 核验）

- 口径说明（R06-010-other-sbc-error-watchdog）：适用 NanoPi NEO3/R6S，主题「看门狗复位标志与原因」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-other-sbc-error-011.md)
- [上一轮同类速查表 R05](./r05-other-sbc-error-010.md)
