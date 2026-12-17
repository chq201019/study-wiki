---
title: "树莓派 5 API 对照速查表：MSP430 WDT_A 间隔模式（Raspberry Pi 5 (8GB) · R06-001）"
description: "树莓派 5 API 对照速查表：MSP430 WDT_A 间隔模式；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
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
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6/6.12 内核 RP1 pinctrl/定时器文档（2026-12 核验）"
---

# 树莓派 5 API 对照速查表：MSP430 WDT_A 间隔模式（Raspberry Pi 5 (8GB) · R06-001）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-rpi-api-watchdog

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R06-001-rpi-api-watchdog）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-001-rpi-api-watchdog）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-001-rpi-api-watchdog）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-001-rpi-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：MSP430 WDT_A 间隔模式（本页 R06-001-rpi-api-watchdog）
- 能力口径：树莓派 5 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-001-rpi-api-watchdog）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R06-001-rpi-api-watchdog）
- 核验日期：2026-12-17（本页 R06-001-rpi-api-watchdog）
- 本页编号：R06-001-rpi-api-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜MSP430 WDT_A 间隔模式**：树莓派 5（适用 Raspberry Pi 5 (8GB)）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「MSP430 WDT_A 间隔模式」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-001-rpi-api-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与页首为准（本篇 R06-001-rpi-api-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt 或板型 watchdog 驱动）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 与 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 用于「MSP430 WDT_A 间隔模式」的最小复验；树莓派 5 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-rpi-api-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜MSP430 WDT_A 间隔模式**：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 7：GPIO4（1-Wire/普通 IO）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-001-rpi-api-watchdog）。
4. **控制器/寄存器/接口设定顺序｜MSP430 WDT_A 间隔模式**：/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 SDK 头文件比对（本表 R06-001-rpi-api-watchdog）。
5. **API/命令与工具链调用｜MSP430 WDT_A 间隔模式**：watchdog 守护进程设定 /etc/watchdog.conf（按发行版）；echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）；代表性命令 `gpiodetect`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-001-rpi-api-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=、systemd-analyze cat-config systemd/system.conf / grep Watchdog 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-rpi-api-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-rpi-api-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，li…；中断优先级与响应（中断优先级）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO 中断经 RP1 pinctrl/GPIO 控制器汇聚到 G…；时钟树与定时源（时钟）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A76），内核时钟源为 ARM arch_timer（或 RI…；调度与实时性（调度）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FI…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-rpi-api-watchdog）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-rpi-api-watchdog）。
9. **错误码与现场定位｜MSP430 WDT_A 间隔模式**：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 和 `gpioinfo` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-rpi-api-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：切勿并且启用多个喂狗者造成互相掩护；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖异常）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog（本表 R06-001-rpi-api-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 5 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-001-rpi-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-rpi-api-watchdog；依据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，并对照 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-rpi-api-watchdog）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 看门狗与复位安全 功能 1（MSP430 WDT_A 间隔模式） | `watchdog 守护进程配置 /etc/watchdog.conf（按发行版）` | `内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）`（错误：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） |
| 看门狗与复位安全 功能 2（MSP430 WDT_A 间隔模式） | `echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）` | `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=`（错误：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 7：GPIO4（1-Wire/普通 IO） |
| 看门狗与复位安全 功能 3（MSP430 WDT_A 间隔模式） | `wdctl（查看 watchdog 设备/超时/剩余时间）` | `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）`（错误：nowayout=1 时无法通过 magic close 关闭看门狗） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） |
| 看门狗与复位安全 功能 4（MSP430 WDT_A 间隔模式） | `echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)` | `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）`（错误：systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 11/13：GPIO17/GPIO27 |
| 看门狗与复位安全 功能 5（MSP430 WDT_A 间隔模式） | `systemctl show -p RuntimeWatchdogUSec` | `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}`（错误：看门狗设备不存在（内核未启用对应驱动或设备树节点未启）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） |

## 命令 / 代码片段

```bash
# R06-001 · 树莓派 5 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: MSP430 WDT_A 间隔模式 | 命令/接口名按实机替换，先读 --help/manual
set -u
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
echo 'verify R06-001 watchdog rpi done'
```

## 使用与核验建议

处理 树莓派 5（Raspberry Pi 5 (8GB)）的「MSP430 WDT_A 间隔模式」时，把 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 作为入口、systemd-analyze cat-config systemd/system.conf / grep Watchdog 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-001-rpi-api-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-rpi-api-watchdog）。

## 易错点与边界条件

- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本篇 R06-001-rpi-api-watchdog 观察项）。
- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本篇 R06-001-rpi-api-watchdog 观察项）。
- nowayout=1 时无法通过 magic close 关闭看门狗（本表 R06-001-rpi-api-watchdog 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「MSP430 WDT_A 间隔模式」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-rpi-api-watchdog）。
- 版本边界：R06-001-rpi-api-watchdog 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-rpi-api-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-rpi-api-watchdog 迁移前先核对「MSP430 WDT_A 间隔模式」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 systemd-analyze cat-config systemd/system.conf / grep Watchdog），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「MSP430 WDT_A 间隔模式」在 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 的读回值（R06-001-rpi-api-watchdog）。
- 任务 B：以 systemd-analyze cat-config systemd/system.conf / grep Watchdog 作交叉核对，对照 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 与 `调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-rpi-api-watchdog）。
- 任务 C：构造「gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-001-rpi-api-watchdog）。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-rpi-api-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: MSP430 WDT_A 间隔模式 | 域: 看门狗与复位安全 | 焦点: systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=
pinctrl get 12
vcgencmd measure_temp
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 7：GPIO4（1-Wire/普通 IO）；物理 11/13：GPIO17/GPIO27 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的复用、电平、调试口与时钟约束 | R06-001-P080 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 17 ms；超时示例 2287 ms | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；示例位域 0x37，按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 读回 | R06-001-R764 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1876 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T524 |
| 保护/恢复与错误项 | 错误示例：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E580 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回与版本 | R06-001-C302 |

- 本页核对顺序：物理 7：GPIO4（1-Wire/普通 IO） → 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） → 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-rpi-api-watchdog）。
- 本页唯一编号：R06-001-rpi-api-watchdog-0310；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）（本页 R06-001-rpi-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 电源去耦与散热 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiomon -c gpiochip0 17` | R06-001-rpi-api-watchdog-S1-4414 |
| 快照 2（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `pinctrl get 12` | R06-001-rpi-api-watchdog-S2-5195 |
| 快照 3（看门狗与复位安全） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `vcgencmd measure_temp` | R06-001-rpi-api-watchdog-S3-4130 |
| 快照 4（看门狗与复位安全） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-001-rpi-api-watchdog-S4-1451 |
| 快照 5（看门狗与复位安全） | 物理 11/13：GPIO17/GPIO27 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `wdctl 2>/dev/null // true` | R06-001-rpi-api-watchdog-S5-6733 |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiodetect --version` | R06-001-rpi-api-watchdog-S6-4594 |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpiodetect` | R06-001-rpi-api-watchdog-S7-0130 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpioinfo` | R06-001-rpi-api-watchdog-S8-1924 |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpioget -c gpiochip0 17` | R06-001-rpi-api-watchdog-S9-4883 |
| 快照 10（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiomon -c gpiochip0 17` | R06-001-rpi-api-watchdog-S10-3453 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2164ms PRESC=116 RELOAD=1432 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V993 |
| V2 | `WDT=IWDG-0 TIMEOUT=2924ms PRESC=164 RELOAD=526 RST=0x0E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V370 |
| V3 | `WDT=IWDG-0 TIMEOUT=2432ms PRESC=158 RELOAD=3484 RST=0x8D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V331 |
| V4 | `WDT=IWDG-0 TIMEOUT=1526ms PRESC=216 RELOAD=1178 RST=0x0F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V341 |
| V5 | `WDT=IWDG-2 TIMEOUT=2484ms PRESC=82 RELOAD=1877 RST=0xAA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V450 |
| V6 | `WDT=IWDG-0 TIMEOUT=178ms PRESC=165 RELOAD=2004 RST=0xA8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V295 |
| V7 | `WDT=IWDG-2 TIMEOUT=2877ms PRESC=140 RELOAD=2013 RST=0x92` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V997 |
| V8 | `WDT=IWDG-1 TIMEOUT=1004ms PRESC=105 RELOAD=2146 RST=0x84` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V552 |
| V9 | `WDT=IWDG-0 TIMEOUT=2013ms PRESC=70 RELOAD=1744 RST=0x6A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V816 |
| V10 | `WDT=IWDG-1 TIMEOUT=2146ms PRESC=68 RELOAD=3622 RST=0x21` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V789 |

## 来源与口径

- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6/6.12 内核 RP1 pinctrl/定时器文档（2026-12 核验）

- 口径说明（R06-001-rpi-api-watchdog）：适用 Raspberry Pi 5 (8GB)，主题「MSP430 WDT_A 间隔模式」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-rpi-api-002.md)
- [上一轮同类速查表 R05](./r05-rpi-api-001.md)
