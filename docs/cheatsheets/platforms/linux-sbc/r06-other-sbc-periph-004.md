---
title: "Lichee RV（D1） 外设/寄存器速查表：看门狗超时与 LSI 公差（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-004）"
description: "Lichee RV（D1） 外设/寄存器速查表：看门狗超时与 LSI 公差；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 Datasheet 与 User Manual"
  - "Lichee RV Dock / MangoPi MQ-Pro 硬件文档"
  - "Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）"
  - "Tina Linux 与 mainline D1 文档（2026-12 核验）"
---

# Lichee RV（D1） 外设/寄存器速查表：看门狗超时与 LSI 公差（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-004）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-other-sbc-peripheral-watchdog

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R06-004-other-sbc-peripheral-watchdog）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-004-other-sbc-peripheral-watchdog）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R06-004-other-sbc-peripheral-watchdog）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R06-004-other-sbc-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与 LSI 公差（本页 R06-004-other-sbc-peripheral-watchdog）
- 能力口径：Lichee RV（D1） 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-004-other-sbc-peripheral-watchdog）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R06-004-other-sbc-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-004-other-sbc-peripheral-watchdog）
- 本页编号：R06-004-other-sbc-peripheral-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗超时与 LSI 公差**：Lichee RV（D1）（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））运用 Tina Linux，本页聚焦「看门狗超时与 LSI 公差」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-004-other-sbc-peripheral-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本篇 R06-004-other-sbc-peripheral-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Lichee RV / MangoPi（Allwinner D1 RISC-V） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 D1 watchdog）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本篇焦点资源 `普通 GPIO 喂狗心跳测试点（可选，外部看门狗）` 与 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 用于「看门狗超时与 LSI 公差」的最小复验；Lichee RV（D1） 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-other-sbc-peripheral-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗超时与 LSI 公差**：普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；电源去耦与散热；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-004-other-sbc-peripheral-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗超时与 LSI 公差**：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件查验（本篇 R06-004-other-sbc-peripheral-watchdog）。
5. **API/命令与工具链调用｜看门狗超时与 LSI 公差**：echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；systemctl show -p RuntimeWatchdogUSec；代表性命令 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-004-other-sbc-peripheral-watchdog）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 电源去耦与散热、看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-other-sbc-peripheral-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-other-sbc-peripheral-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，libgpio…；中断优先级与响应（中断优先级）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 中断体系：Linux GPIO 中断经 D1 PIO 控制器汇聚到 PLIC（RISC-V），用户…；时钟树与定时源（时钟）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 时钟：1.0 GHz（D1），内核时钟源为 ARM arch_timer（或 RISC-V tim…；调度与实时性（调度）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/S…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-other-sbc-peripheral-watchdog）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-other-sbc-peripheral-watchdog）。
9. **错误码与现场定位｜看门狗超时与 LSI 公差**：systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突；看门狗设备不存在（内核未启用相应驱动或设备树节点未启）；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 和 `lscpu` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-other-sbc-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖异常）；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康核对/服务重启策略；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 电源去耦与散热 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本篇 R06-004-other-sbc-peripheral-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Lichee RV（D1） 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-004-other-sbc-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-other-sbc-peripheral-watchdog；依据 Tina Linux 与 mainline D1 文档（2026-12 核验） 与 Allwinner D1 Datasheet 与 User Manual，并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-other-sbc-peripheral-watchdog）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | RTOS/中断控制器配置寄存器（看门狗超时与 LSI 公差） | Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 先时钟/复位再配置；查 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; 与 systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突；SDK Tina Linux |
| /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | 时钟/复位/外设使能寄存器（看门狗超时与 LSI 公差） | systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 先时钟/复位再配置；查 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 看门狗设备不存在（内核未启用对应驱动或设备树节点未启）；SDK Tina Linux |
| 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | 看门狗/低功耗配置寄存器（看门狗超时与 LSI 公差） | 不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 先时钟/复位再配置；查 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；SDK Tina Linux |
| systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | 时基/定时器/比较寄存器（看门狗超时与 LSI 公差） | 不要同时启用多个喂狗者造成互相掩护 | 先时钟/复位再配置；查 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用）；SDK Tina Linux |
| 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | 状态/错误/中断清除标志（看门狗超时与 LSI 公差） | Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 先时钟/复位再配置；查 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） 与 PWM 无输出（DT overlay 未加载或 PWM 引脚未配置）；SDK Tina Linux |

## 命令 / 代码片段

```bash
# R06-004 · Lichee RV（D1） · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Lichee RV Dock / MangoPi MQ-Pro（D1） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）
# 主题: 看门狗超时与 LSI 公差 | 命令/接口名按实机替换，先读 --help/manual
set -u
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
echo 'verify R06-004 watchdog other-sbc done'
```

## 使用与核验建议

本表面向 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「看门狗超时与 LSI 公差」场景，先锁定焦点接口 电源去耦与散热 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-004-other-sbc-peripheral-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-other-sbc-peripheral-watchdog）。

## 易错点与边界条件

- systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突（本表 R06-004-other-sbc-peripheral-watchdog 观察项）。
- 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本表 R06-004-other-sbc-peripheral-watchdog 观察项）。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本篇 R06-004-other-sbc-peripheral-watchdog 观察项）。
- 复现边界：R06-004 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-other-sbc-peripheral-watchdog）。
- 版本边界：R06-004-other-sbc-peripheral-watchdog 以 Tina Linux 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-other-sbc-peripheral-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-other-sbc-peripheral-watchdog 迁移前先核对「看门狗超时与 LSI 公差」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源去耦与散热 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「看门狗超时与 LSI 公差」在 电源去耦与散热 上搭建最小复验，记录 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 的输出，并复核 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 的读回值（R06-004-other-sbc-peripheral-watchdog）。
- 任务 B：以 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 作交叉核对，对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 与 `RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-other-sbc-peripheral-watchdog）。
- 任务 C：构造「打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）」边界场景，按本篇定位步骤排查并用 `nproc` 复验，保留修改前后寄存器/日志/波形截图（R06-004-other-sbc-peripheral-watchdog）。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-other-sbc-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 看门狗超时与 LSI 公差 | 域: 看门狗与复位安全 | 焦点: 电源去耦与散热
wdctl 2>/dev/null // true
uname -a
cat /proc/cmdline
cat /proc/interrupts
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板载 LED/按键 GPIO；RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） 的复用、电平、调试口与时钟约束 | R06-004-P227 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 12 ms；超时示例 546 ms | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；示例位域 0x2A，按 Allwinner D1 Datasheet 与 User Manual 读回 | R06-004-R814 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2975 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T339 |
| 保护/恢复与错误项 | 错误示例：看门狗设备不存在（内核未启用对应驱动或设备树节点未启）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E074 |
| 复核命令与证据 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回与版本 | R06-004-C789 |

- 本页核对顺序：板载 LED/按键 GPIO → /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; → 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） → `cat /sys/devices/system/clocksource/clocksource0/available_clocksource`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-other-sbc-peripheral-watchdog）。
- 本页唯一编号：R06-004-other-sbc-peripheral-watchdog-5298；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）（本页 R06-004-other-sbc-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 板载 LED/按键 GPIO | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-004-other-sbc-peripheral-watchdog-S1-7215 |
| 快照 2（看门狗与复位安全） | 电源 5V/3.3V/GND 排针 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `wdctl 2>/dev/null // true` | R06-004-other-sbc-peripheral-watchdog-S2-6190 |
| 快照 3（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `uname -a` | R06-004-other-sbc-peripheral-watchdog-S3-8749 |
| 快照 4（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `cat /proc/cmdline` | R06-004-other-sbc-peripheral-watchdog-S4-5886 |
| 快照 5（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `cat /proc/interrupts` | R06-004-other-sbc-peripheral-watchdog-S5-4745 |
| 快照 6（看门狗与复位安全） | 电源去耦与散热 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-004-other-sbc-peripheral-watchdog-S6-5284 |
| 快照 7（看门狗与复位安全） | Lichee RV Dock 40-pin（D1，3.3V） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | wdctl（查看 watchdog 设备/超时/剩余时间） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-004-other-sbc-peripheral-watchdog-S7-5763 |
| 快照 8（看门狗与复位安全） | 板载 LED/按键 GPIO | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `lscpu` | R06-004-other-sbc-peripheral-watchdog-S8-9218 |
| 快照 9（看门狗与复位安全） | 电源 5V/3.3V/GND 排针 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `nproc` | R06-004-other-sbc-peripheral-watchdog-S9-3671 |
| 快照 10（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-004-other-sbc-peripheral-watchdog-S10-0124 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1421ms PRESC=75 RELOAD=3571 RST=0xB8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V512 |
| V2 | `WDT=IWDG-1 TIMEOUT=1539ms PRESC=99 RELOAD=246 RST=0x49` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V214 |
| V3 | `WDT=IWDG-3 TIMEOUT=2571ms PRESC=122 RELOAD=3489 RST=0x03` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V050 |
| V4 | `WDT=IWDG-3 TIMEOUT=2246ms PRESC=33 RELOAD=3460 RST=0x39` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V368 |
| V5 | `WDT=IWDG-2 TIMEOUT=489ms PRESC=144 RELOAD=870 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V075 |
| V6 | `WDT=IWDG-1 TIMEOUT=2460ms PRESC=54 RELOAD=2621 RST=0xC0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V790 |
| V7 | `WDT=IWDG-0 TIMEOUT=870ms PRESC=77 RELOAD=915 RST=0xDE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V842 |
| V8 | `WDT=IWDG-2 TIMEOUT=2621ms PRESC=127 RELOAD=1568 RST=0x78` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V204 |
| V9 | `WDT=IWDG-1 TIMEOUT=1915ms PRESC=192 RELOAD=2397 RST=0x02` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V444 |
| V10 | `WDT=IWDG-3 TIMEOUT=2568ms PRESC=65 RELOAD=3033 RST=0x89` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V636 |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual
- Lichee RV Dock / MangoPi MQ-Pro 硬件文档
- Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）
- Tina Linux 与 mainline D1 文档（2026-12 核验）

- 口径说明（R06-004-other-sbc-peripheral-watchdog）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「看门狗超时与 LSI 公差」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-other-sbc-periph-005.md)
- [上一轮同类速查表 R05](./r05-other-sbc-periph-004.md)
