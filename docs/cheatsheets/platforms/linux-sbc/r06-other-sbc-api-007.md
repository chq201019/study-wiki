---
title: "NVIDIA Jetson API 对照速查表：MSP430 WDT_A 间隔模式（NVIDIA Jetson Nano/Orin Nano · R06-007）"
description: "NVIDIA Jetson API 对照速查表：MSP430 WDT_A 间隔模式；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "NVIDIA Jetson Developer Guide 与 Jetson Linux 文档"
  - "NVIDIA Jetson Orin Nano / Nano 模组数据手册"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "JetPack 发行说明（2026-12 核验）"
---

# NVIDIA Jetson API 对照速查表：MSP430 WDT_A 间隔模式（NVIDIA Jetson Nano/Orin Nano · R06-007）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-other-sbc-api-watchdog

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R06-007-other-sbc-api-watchdog）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R06-007-other-sbc-api-watchdog）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R06-007-other-sbc-api-watchdog）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R06-007-other-sbc-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：MSP430 WDT_A 间隔模式（本页 R06-007-other-sbc-api-watchdog）
- 能力口径：NVIDIA Jetson 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）（本页 R06-007-other-sbc-api-watchdog）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R06-007-other-sbc-api-watchdog）
- 核验日期：2026-12-17（本页 R06-007-other-sbc-api-watchdog）
- 本页编号：R06-007-other-sbc-api-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜MSP430 WDT_A 间隔模式**：NVIDIA Jetson（适用 NVIDIA Jetson Nano/Orin Nano）运用 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x，本页聚焦「MSP430 WDT_A 间隔模式」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-007-other-sbc-api-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 NVIDIA Jetson Developer Guide（2026-12 核验） 与页首为准（本表 R06-007-other-sbc-api-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Nano/Orin Nano（Tegra ARM64） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：Tegra watchdog）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）` 与 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 用于「MSP430 WDT_A 间隔模式」的最小复验；NVIDIA Jetson 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-007-other-sbc-api-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜MSP430 WDT_A 间隔模式**：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；Jetson 12-pin/按键排针（按模组载板）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-007-other-sbc-api-watchdog）。
4. **控制器/寄存器/接口设定顺序｜MSP430 WDT_A 间隔模式**：内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 NVIDIA Jetson Developer Guide（2026-12 核验） 与 SDK 头文件复核（本篇 R06-007-other-sbc-api-watchdog）。
5. **API/命令与工具链调用｜MSP430 WDT_A 间隔模式**：watchdog 守护进程设置 /etc/watchdog.conf（按发行版）；echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）；代表性命令 `ls -l /dev/watchdog* 2>/dev/null // true`；以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-007-other-sbc-api-watchdog）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）、systemd-analyze cat-config systemd/system.conf / grep Watchdog 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-other-sbc-api-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-007-other-sbc-api-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：Nano/Orin Nano（Tegra ARM64） 运行 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x：应用调度由 Lin…；中断优先级与响应（中断优先级）：Nano/Orin Nano（Tegra ARM64） 中断体系：Linux GPIO 中断经 Tegra GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事件或设…；时钟树与定时源（时钟）：Nano/Orin Nano（Tegra ARM64） 时钟：1.4–2.0 GHz（按模组/功耗模式），内核时钟源为 ARM arch_timer（或 RISC-V timer/…；调度与实时性（调度）：Nano/Orin Nano（Tegra ARM64） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-other-sbc-api-watchdog）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-007-other-sbc-api-watchdog）。
9. **错误码与现场定位｜MSP430 WDT_A 间隔模式**：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 和 `wdctl 2>/dev/null // true` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-007-other-sbc-api-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康查验/服务重启策略；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前校验 nowayout 与复位原因；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog（本表 R06-007-other-sbc-api-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 NVIDIA Jetson 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-007-other-sbc-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-other-sbc-api-watchdog；根据 NVIDIA Jetson Developer Guide 与 Jetson Linux 文档 与 NVIDIA Jetson Orin Nano / Nano 模组数据手册，并对照 NVIDIA Jetson Developer Guide（2026-12 核验） 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-007-other-sbc-api-watchdog）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 看门狗与复位安全 功能 1（MSP430 WDT_A 间隔模式） | `watchdog 守护进程配置 /etc/watchdog.conf（按发行版）` | `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=`（错误：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意初始化顺序、返回值与重试；焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） |
| 看门狗与复位安全 功能 2（MSP430 WDT_A 间隔模式） | `echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）` | `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）`（错误：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意初始化顺序、返回值与重试；焦点 Jetson 12-pin/按键排针（按模组载板） |
| 看门狗与复位安全 功能 3（MSP430 WDT_A 间隔模式） | `wdctl（查看 watchdog 设备/超时/剩余时间）` | `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）`（错误：nowayout=1 时无法通过 magic close 关闭看门狗） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意初始化顺序、返回值与重试；焦点 板载 LED/按键 GPIO |
| 看门狗与复位安全 功能 4（MSP430 WDT_A 间隔模式） | `echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)` | `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}`（错误：systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意初始化顺序、返回值与重试；焦点 电源 5V/3.3V/GND 排针 |
| 看门狗与复位安全 功能 5（MSP430 WDT_A 间隔模式） | `systemctl show -p RuntimeWatchdogUSec` | `内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）`（错误：看门狗设备不存在（内核未启用对应驱动或设备树节点未启）） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意初始化顺序、返回值与重试；焦点 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） |

## 命令 / 代码片段

```bash
# R06-007 · NVIDIA Jetson · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: NVIDIA Jetson Nano/Orin Nano | OS/内核: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x
# 主题: MSP430 WDT_A 间隔模式 | 命令/接口名按实机替换，先读 --help/manual
set -u
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
echo 'verify R06-007 watchdog other-sbc done'
```

## 使用与核验建议

阅读本表后可按 NVIDIA Jetson Nano/Orin Nano 的「MSP430 WDT_A 间隔模式」排查清单复核 内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-007-other-sbc-api-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-other-sbc-api-watchdog）。

## 易错点与边界条件

- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本表 R06-007-other-sbc-api-watchdog 观察项）。
- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本表 R06-007-other-sbc-api-watchdog 观察项）。
- nowayout=1 时无法通过 magic close 关闭看门狗（本表 R06-007-other-sbc-api-watchdog 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「MSP430 WDT_A 间隔模式」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-007-other-sbc-api-watchdog）。
- 版本边界：R06-007-other-sbc-api-watchdog 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-007-other-sbc-api-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-other-sbc-api-watchdog 迁移前先核对「MSP430 WDT_A 间隔模式」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「MSP430 WDT_A 间隔模式」在 内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 上搭建最小测试，记录 `ls -l /dev/watchdog* 2>/dev/null // true` 的输出，并比对 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 的读回值（R06-007-other-sbc-api-watchdog）。
- 任务 B：以 systemd-analyze cat-config systemd/system.conf / grep Watchdog 作交叉查验，对照 `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）` 与 `调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-other-sbc-api-watchdog）。
- 任务 C：构造「gpioset EBUSY（被 gpio-keys/LED/驱动占用）」边界场景，按本表定位步骤排查并用 `uname -a` 复验，保留修改前后寄存器/日志/波形截图（R06-007-other-sbc-api-watchdog）。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：看门狗与复位安全（交叉五类）｜R06-007｜本表 R06-007-other-sbc-api-watchdog｜核验人/日期：______。

```bash
# R06-007 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: MSP430 WDT_A 间隔模式 | 域: 看门狗与复位安全 | 焦点: 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Jetson 12-pin/按键排针（按模组载板）；电源 5V/3.3V/GND 排针 | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 的复用、电平、调试口与时钟约束 | R06-007-P489 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 9 ms；超时示例 2773 ms | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= / /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；示例位域 0x41，按 NVIDIA Jetson Developer Guide（2026-12 核验） 读回 | R06-007-R201 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 629 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T063 |
| 保护/恢复与错误项 | 错误示例：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E622 |
| 复核命令与证据 | `ls -l /dev/watchdog* 2>/dev/null // true` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回与版本 | R06-007-C440 |

- 本页核对顺序：Jetson 12-pin/按键排针（按模组载板） → systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= → 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） → `ls -l /dev/watchdog* 2>/dev/null // true`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-other-sbc-api-watchdog）。
- 本页唯一编号：R06-007-other-sbc-api-watchdog-1266；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）（本页 R06-007-other-sbc-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 电源去耦与散热 | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /proc/cmdline` | R06-007-other-sbc-api-watchdog-S1-1215 |
| 快照 2（看门狗与复位安全） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /proc/interrupts` | R06-007-other-sbc-api-watchdog-S2-7457 |
| 快照 3（看门狗与复位安全） | Jetson 12-pin/按键排针（按模组载板） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-007-other-sbc-api-watchdog-S3-5662 |
| 快照 4（看门狗与复位安全） | 板载 LED/按键 GPIO | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-007-other-sbc-api-watchdog-S4-6198 |
| 快照 5（看门狗与复位安全） | 电源 5V/3.3V/GND 排针 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `lscpu` | R06-007-other-sbc-api-watchdog-S5-2979 |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `nproc` | R06-007-other-sbc-api-watchdog-S6-2722 |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-007-other-sbc-api-watchdog-S7-5612 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `wdctl 2>/dev/null // true` | R06-007-other-sbc-api-watchdog-S8-3292 |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `uname -a` | R06-007-other-sbc-api-watchdog-S9-1849 |
| 快照 10（看门狗与复位安全） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | wdctl（查看 watchdog 设备/超时/剩余时间） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /proc/cmdline` | R06-007-other-sbc-api-watchdog-S10-9745 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1657ms PRESC=214 RELOAD=3307 RST=0x22` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V591 |
| V2 | `WDT=IWDG-1 TIMEOUT=2338ms PRESC=235 RELOAD=820 RST=0x86` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V423 |
| V3 | `WDT=IWDG-2 TIMEOUT=307ms PRESC=72 RELOAD=3388 RST=0x63` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V017 |
| V4 | `WDT=IWDG-3 TIMEOUT=2820ms PRESC=8 RELOAD=2411 RST=0xBA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V254 |
| V5 | `WDT=IWDG-0 TIMEOUT=1388ms PRESC=219 RELOAD=2097 RST=0xB8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V863 |
| V6 | `WDT=IWDG-0 TIMEOUT=411ms PRESC=53 RELOAD=2177 RST=0x26` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V358 |
| V7 | `WDT=IWDG-3 TIMEOUT=1097ms PRESC=225 RELOAD=947 RST=0x7B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V268 |
| V8 | `WDT=IWDG-1 TIMEOUT=177ms PRESC=191 RELOAD=3693 RST=0x9F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V799 |
| V9 | `WDT=IWDG-1 TIMEOUT=947ms PRESC=253 RELOAD=1059 RST=0x5E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V225 |
| V10 | `WDT=IWDG-3 TIMEOUT=1693ms PRESC=175 RELOAD=760 RST=0x05` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V214 |

## 来源与口径

- NVIDIA Jetson Developer Guide 与 Jetson Linux 文档
- NVIDIA Jetson Orin Nano / Nano 模组数据手册
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- JetPack 发行说明（2026-12 核验）

- 口径说明（R06-007-other-sbc-api-watchdog）：适用 NVIDIA Jetson Nano/Orin Nano，主题「MSP430 WDT_A 间隔模式」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-other-sbc-api-008.md)
- [上一轮同类速查表 R05](./r05-other-sbc-api-007.md)
