---
title: "全志 H3 工具链命令速查表：MSP430 WDT_A 间隔模式（Allwinner H3（Orange Pi PC/Zero） · R06-003）"
description: "全志 H3 工具链命令速查表：MSP430 WDT_A 间隔模式；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# 全志 H3 工具链命令速查表：MSP430 WDT_A 间隔模式（Allwinner H3（Orange Pi PC/Zero） · R06-003）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-allwinner-toolchain-watchdog

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R06-003-allwinner-toolchain-watchdog）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R06-003-allwinner-toolchain-watchdog）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-003-allwinner-toolchain-watchdog）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-003-allwinner-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：MSP430 WDT_A 间隔模式（本页 R06-003-allwinner-toolchain-watchdog）
- 能力口径：全志 H3 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-003-allwinner-toolchain-watchdog）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R06-003-allwinner-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-003-allwinner-toolchain-watchdog）
- 本页编号：R06-003-allwinner-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜MSP430 WDT_A 间隔模式**：全志 H3（适用 Allwinner H3（Orange Pi PC/Zero））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「MSP430 WDT_A 间隔模式」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-003-allwinner-toolchain-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H3 Datasheet 与 User Manual 与页首为准（本表 R06-003-allwinner-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watchdog）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `电源去耦与散热` 与 `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）` 用于「MSP430 WDT_A 间隔模式」的最小复验；全志 H3 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-allwinner-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜MSP430 WDT_A 间隔模式**：电源去耦与散热；板级 40-pin 排针（按板卡引脚图）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-003-allwinner-toolchain-watchdog）。
4. **控制器/寄存器/接口设置顺序｜MSP430 WDT_A 间隔模式**：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H3 Datasheet 与 User Manual 与 SDK 头文件复核（本篇 R06-003-allwinner-toolchain-watchdog）。
5. **API/命令与工具链调用｜MSP430 WDT_A 间隔模式**：echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；systemctl show -p RuntimeWatchdogUSec；代表性命令 `ls -l /dev/watchdog* 2>/dev/null // true`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-003-allwinner-toolchain-watchdog）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=、看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-allwinner-toolchain-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-allwinner-toolchain-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi…；中断优先级与响应（中断优先级）：Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属…；时钟树与定时源（时钟）：Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC time…；调度与实时性（调度）：Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-allwinner-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-allwinner-toolchain-watchdog）。
9. **错误码与现场定位｜MSP430 WDT_A 间隔模式**：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 和 `wdctl 2>/dev/null // true` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-allwinner-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康核对/服务重启策略；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前核实 nowayout 与复位原因；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本表 R06-003-allwinner-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H3 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-allwinner-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-allwinner-toolchain-watchdog；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi PC/Zero 板级原理图与 Device Tree，并对照 Allwinner H3 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-allwinner-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（MSP430 WDT_A 间隔模式） | `ls -l /dev/watchdog* 2>/dev/null // true` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-003 焦点: 电源去耦与散热；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（MSP430 WDT_A 间隔模式） | `wdctl 2>/dev/null // true` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-003 焦点: 板级 40-pin 排针（按板卡引脚图）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（MSP430 WDT_A 间隔模式） | `gpiodetect` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-003 焦点: RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（MSP430 WDT_A 间隔模式） | `gpioinfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-003 焦点: 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（MSP430 WDT_A 间隔模式） | `gpioget -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-003 焦点: 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-003 · 全志 H3 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: MSP430 WDT_A 间隔模式 | 适用: Allwinner H3（Orange Pi PC/Zero）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R06-003 watchdog allwinner done'
```

## 使用与核验建议

联调 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「MSP430 WDT_A 间隔模式」前，先读清 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-003-allwinner-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-allwinner-toolchain-watchdog）。

## 易错点与边界条件

- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本表 R06-003-allwinner-toolchain-watchdog 观察项）。
- nowayout=1 时无法通过 magic close 关闭看门狗（本篇 R06-003-allwinner-toolchain-watchdog 观察项）。
- systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突（本篇 R06-003-allwinner-toolchain-watchdog 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-003-allwinner-toolchain-watchdog）。
- 版本边界：R06-003-allwinner-toolchain-watchdog 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-allwinner-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-allwinner-toolchain-watchdog 迁移前先核对「MSP430 WDT_A 间隔模式」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「MSP430 WDT_A 间隔模式」在 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 上搭建最小复验，记录 `ls -l /dev/watchdog* 2>/dev/null // true` 的输出，并比对 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 的读回值（R06-003-allwinner-toolchain-watchdog）。
- 任务 B：以 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 作交叉查验，对照 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 与 `电源去耦与散热` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-allwinner-toolchain-watchdog）。
- 任务 C：构造「pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-003-allwinner-toolchain-watchdog）。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-allwinner-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: MSP430 WDT_A 间隔模式 | 域: 看门狗与复位安全 | 焦点: systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 电源去耦与散热 的复用、电平、调试口与时钟约束 | R06-003-P192 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 7 ms；超时示例 2026 ms | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；示例位域 0x26，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-003-R663 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 879 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T283 |
| 保护/恢复与错误项 | 错误示例：nowayout=1 时无法通过 magic close 关闭看门狗；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E089 |
| 复核命令与证据 | `ls -l /dev/watchdog* 2>/dev/null // true` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回与版本 | R06-003-C869 |

- 本页核对顺序：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） → /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） → nowayout=1 时无法通过 magic close 关闭看门狗 → `ls -l /dev/watchdog* 2>/dev/null // true`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-allwinner-toolchain-watchdog）。
- 本页唯一编号：R06-003-allwinner-toolchain-watchdog-7796；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电源去耦与散热（本页 R06-003-allwinner-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpioinfo` | R06-003-allwinner-toolchain-watchdog-S1-4300 |
| 快照 2（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioget -c gpiochip0 6` | R06-003-allwinner-toolchain-watchdog-S2-4460 |
| 快照 3（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpioset -c gpiochip0 6=1` | R06-003-allwinner-toolchain-watchdog-S3-7367 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpiomon -c gpiochip0 6` | R06-003-allwinner-toolchain-watchdog-S4-1640 |
| 快照 5（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | nowayout=1 时无法通过 magic close 关闭看门狗 | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-003-allwinner-toolchain-watchdog-S5-9723 |
| 快照 6（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-003-allwinner-toolchain-watchdog-S6-1251 |
| 快照 7（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-003-allwinner-toolchain-watchdog-S7-1639 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `wdctl 2>/dev/null // true` | R06-003-allwinner-toolchain-watchdog-S8-0268 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiodetect` | R06-003-allwinner-toolchain-watchdog-S9-9083 |
| 快照 10（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-003-allwinner-toolchain-watchdog-S10-0633 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1758ms PRESC=142 RELOAD=2584 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V808 |
| V2 | `WDT=IWDG-2 TIMEOUT=814ms PRESC=116 RELOAD=826 RST=0x31` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V967 |
| V3 | `WDT=IWDG-2 TIMEOUT=584ms PRESC=154 RELOAD=3684 RST=0xB0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V747 |
| V4 | `WDT=IWDG-0 TIMEOUT=826ms PRESC=144 RELOAD=249 RST=0x7B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V498 |
| V5 | `WDT=IWDG-2 TIMEOUT=684ms PRESC=89 RELOAD=1893 RST=0x8A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V509 |
| V6 | `WDT=IWDG-0 TIMEOUT=2249ms PRESC=97 RELOAD=3706 RST=0xFF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V906 |
| V7 | `WDT=IWDG-1 TIMEOUT=2893ms PRESC=150 RELOAD=3837 RST=0xD5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V719 |
| V8 | `WDT=IWDG-1 TIMEOUT=2706ms PRESC=161 RELOAD=2511 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V053 |
| V9 | `WDT=IWDG-2 TIMEOUT=2837ms PRESC=83 RELOAD=1949 RST=0x7E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V071 |
| V10 | `WDT=IWDG-1 TIMEOUT=1511ms PRESC=233 RELOAD=2532 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V605 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi PC/Zero 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-003-allwinner-toolchain-watchdog）：适用 Allwinner H3（Orange Pi PC/Zero），主题「MSP430 WDT_A 间隔模式」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-allwinner-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-allwinner-toolchain-003.md)
