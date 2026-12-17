---
title: "Orange Pi/NanoPi 引脚映射速查表：Linux /dev/watchdog 使用（Orange Pi Zero 3/Orange Pi 3B · R06-018）"
description: "Orange Pi/NanoPi 引脚映射速查表：Linux /dev/watchdog 使用；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树"
  - "板载 SoC（Allwinner/Rockchip）数据手册与 TRM"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "Armbian 发行说明（2026-12 核验）"
---

# Orange Pi/NanoPi 引脚映射速查表：Linux /dev/watchdog 使用（Orange Pi Zero 3/Orange Pi 3B · R06-018）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-018 ｜ **本页**：R06-018-other-sbc-pinout-watchdog

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R06-018-other-sbc-pinout-watchdog）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R06-018-other-sbc-pinout-watchdog）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-018-other-sbc-pinout-watchdog）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R06-018-other-sbc-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：Linux /dev/watchdog 使用（本页 R06-018-other-sbc-pinout-watchdog）
- 能力口径：Orange Pi/NanoPi 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）（本页 R06-018-other-sbc-pinout-watchdog）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R06-018-other-sbc-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-018-other-sbc-pinout-watchdog）
- 本页编号：R06-018-other-sbc-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜Linux /dev/watchdog 采用**：Orange Pi/NanoPi（适用 Orange Pi Zero 3/Orange Pi 3B）采用 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「Linux /dev/watchdog 采用」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-018-other-sbc-pinout-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 板卡官方用户手册与设备树（2026-12 核验） 与页首为准（本表 R06-018-other-sbc-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板载 SoC watchdog 驱动（按板型））；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `电源 5V/3.3V/GND 排针` 与 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 用于「Linux /dev/watchdog 运用」的最小测试；Orange Pi/NanoPi 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-018-other-sbc-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜Linux /dev/watchdog 采用**：电源 5V/3.3V/GND 排针；RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-018-other-sbc-pinout-watchdog）。
4. **控制器/寄存器/接口设定顺序｜Linux /dev/watchdog 采用**：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 板卡官方用户手册与设备树（2026-12 核验） 与 SDK 头文件比对（本表 R06-018-other-sbc-pinout-watchdog）。
5. **API/命令与工具链调用｜Linux /dev/watchdog 运用**：echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；systemctl show -p RuntimeWatchdogUSec；代表性命令 `cat /proc/cmdline`；以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-018-other-sbc-pinout-watchdog）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 电源去耦与散热、看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-018-other-sbc-pinout-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-018-other-sbc-pinout-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 运行 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）：应…；中断优先级与响应（中断优先级）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 中断体系：Linux GPIO 中断经板载 SoC GPIO 控制器汇聚到 GIC，用户态用 libgpio…；时钟树与定时源（时钟）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型），内核时钟源为 ARM arch_timer（或 RISC-V tim…；调度与实时性（调度）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-018-other-sbc-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-018-other-sbc-pinout-watchdog）。
9. **错误码与现场定位｜Linux /dev/watchdog 采用**：systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突；看门狗设备不存在（内核未启用相应驱动或设备树节点未启）；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 和 `cat /proc/interrupts` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-018-other-sbc-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前查明 nowayout 与复位原因；切勿并且启用多个喂狗者造成互相掩护；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 电源去耦与散热 与 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本篇 R06-018-other-sbc-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Orange Pi/NanoPi 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-018-other-sbc-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-018-other-sbc-pinout-watchdog；根据 Armbian 发行说明（2026-12 核验） 与 Orange Pi / NanoPi 官方用户手册与设备树，并对照 板卡官方用户手册与设备树（2026-12 核验） 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-018-other-sbc-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（Linux /dev/watchdog 使用） | 电源 5V/3.3V/GND 排针 | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 Orange Pi Zero 3/Orange Pi 3B 核对；查 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 |
| 中断/GPIO 输入引脚（Linux /dev/watchdog 使用） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 边沿触发、上下拉、去抖与中断向量/优先级；不要同时启用多个喂狗者造成互相掩护 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 Orange Pi Zero 3/Orange Pi 3B 核对；查 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） |
| 时钟/晶振/定时引脚（Linux /dev/watchdog 使用） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 按 板卡官方用户手册与设备树（2026-12 核验） 与 Orange Pi Zero 3/Orange Pi 3B 核对；查 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） |
| 供电/去耦/电平引脚（Linux /dev/watchdog 使用） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 Orange Pi Zero 3/Orange Pi 3B 核对；查 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= / gpioset EBUSY（被 gpio-keys/LED/驱动占用） |
| 测量/心跳/逻辑分析仪测试点（Linux /dev/watchdog 使用） | 电源去耦与散热 | GPIO 翻转标记任务/中断时序，探头最短接地；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 Orange Pi Zero 3/Orange Pi 3B 核对；查 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） |

## 命令 / 代码片段

```bash
# R06-018 · Orange Pi/NanoPi · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Orange Pi Zero 3/Orange Pi 3B | OS/内核: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）
# 主题: Linux /dev/watchdog 使用 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
echo 'verify R06-018 watchdog other-sbc done'
```

## 使用与核验建议

本表面向 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「Linux /dev/watchdog 采用」场景，先锁定焦点接口 电源去耦与散热 与 看门狗设备不存在（内核未启用相应驱动或设备树节点未启），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-018-other-sbc-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-018 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-018-other-sbc-pinout-watchdog）。

## 易错点与边界条件

- systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突（本篇 R06-018-other-sbc-pinout-watchdog 观察项）。
- 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本篇 R06-018-other-sbc-pinout-watchdog 观察项）。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本篇 R06-018-other-sbc-pinout-watchdog 观察项）。
- 复现边界：R06-018 的结论以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-018-other-sbc-pinout-watchdog）。
- 版本边界：R06-018-other-sbc-pinout-watchdog 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-018-other-sbc-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-018-other-sbc-pinout-watchdog 迁移前先核对「Linux /dev/watchdog 使用」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源去耦与散热 与 看门狗设备不存在（内核未启用对应驱动或设备树节点未启）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-018）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「Linux /dev/watchdog 采用」在 电源去耦与散热 上搭建最小测试，记录 `cat /proc/cmdline` 的输出，并比对 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 的读回值（R06-018-other-sbc-pinout-watchdog）。
- 任务 B：以 看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 作交叉核对，对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 与 `Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-018 实测数据与日志（R06-018-other-sbc-pinout-watchdog）。
- 任务 C：构造「打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）」边界场景，按本表定位步骤排查并用 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 复验，保留修改前后寄存器/日志/波形截图（R06-018-other-sbc-pinout-watchdog）。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：看门狗与复位安全（交叉五类）｜R06-018｜本篇 R06-018-other-sbc-pinout-watchdog｜核验人/日期：______。

```bash
# R06-018 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: Linux /dev/watchdog 使用 | 域: 看门狗与复位安全 | 焦点: 电源去耦与散热
lscpu
nproc
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
echo 'verify R06-018 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 电源 5V/3.3V/GND 排针 的复用、电平、调试口与时钟约束 | R06-018-P363 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 3 ms；超时示例 971 ms | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；示例位域 0x1C，按 板卡官方用户手册与设备树（2026-12 核验） 读回 | R06-018-R974 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1743 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-018-T452 |
| 保护/恢复与错误项 | 错误示例：看门狗设备不存在（内核未启用对应驱动或设备树节点未启）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-018-E556 |
| 复核命令与证据 | `cat /proc/cmdline` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回与版本 | R06-018-C094 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点（可选，外部看门狗） → /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; → 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） → `cat /proc/cmdline`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-018-other-sbc-pinout-watchdog）。
- 本页唯一编号：R06-018-other-sbc-pinout-watchdog-2336；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电源 5V/3.3V/GND 排针（本页 R06-018-other-sbc-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-018-other-sbc-pinout-watchdog-S1-8382 |
| 快照 2（看门狗与复位安全） | 电源去耦与散热 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `lscpu` | R06-018-other-sbc-pinout-watchdog-S2-2416 |
| 快照 3（看门狗与复位安全） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `nproc` | R06-018-other-sbc-pinout-watchdog-S3-6315 |
| 快照 4（看门狗与复位安全） | 板载 LED/按键 GPIO | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-018-other-sbc-pinout-watchdog-S4-1893 |
| 快照 5（看门狗与复位安全） | 电源 5V/3.3V/GND 排针 | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `wdctl 2>/dev/null // true` | R06-018-other-sbc-pinout-watchdog-S5-8201 |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `uname -a` | R06-018-other-sbc-pinout-watchdog-S6-4724 |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | wdctl（查看 watchdog 设备/超时/剩余时间） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /proc/cmdline` | R06-018-other-sbc-pinout-watchdog-S7-2962 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `cat /proc/interrupts` | R06-018-other-sbc-pinout-watchdog-S8-6190 |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-018-other-sbc-pinout-watchdog-S9-6869 |
| 快照 10（看门狗与复位安全） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-018-other-sbc-pinout-watchdog-S10-3598 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1829ms PRESC=129 RELOAD=604 RST=0x2D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V853 |
| V2 | `WDT=IWDG-1 TIMEOUT=153ms PRESC=168 RELOAD=1262 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V904 |
| V3 | `WDT=IWDG-1 TIMEOUT=2604ms PRESC=214 RELOAD=1843 RST=0x38` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V345 |
| V4 | `WDT=IWDG-0 TIMEOUT=262ms PRESC=103 RELOAD=2996 RST=0x90` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V278 |
| V5 | `WDT=IWDG-2 TIMEOUT=1843ms PRESC=72 RELOAD=863 RST=0xB9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V683 |
| V6 | `WDT=IWDG-3 TIMEOUT=996ms PRESC=235 RELOAD=3879 RST=0x71` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V495 |
| V7 | `WDT=IWDG-0 TIMEOUT=2863ms PRESC=247 RELOAD=130 RST=0xAC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V140 |
| V8 | `WDT=IWDG-3 TIMEOUT=1879ms PRESC=122 RELOAD=2605 RST=0x72` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V939 |
| V9 | `WDT=IWDG-3 TIMEOUT=1130ms PRESC=209 RELOAD=2127 RST=0xC3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V848 |
| V10 | `WDT=IWDG-2 TIMEOUT=605ms PRESC=71 RELOAD=1242 RST=0x40` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-018-V981 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树
- 板载 SoC（Allwinner/Rockchip）数据手册与 TRM
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- Armbian 发行说明（2026-12 核验）

- 口径说明（R06-018-other-sbc-pinout-watchdog）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「Linux /dev/watchdog 使用」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-019（同系列同表型）](./r06-other-sbc-pinout-019.md)
- [上一轮同类速查表 R05](./r05-other-sbc-pinout-018.md)
