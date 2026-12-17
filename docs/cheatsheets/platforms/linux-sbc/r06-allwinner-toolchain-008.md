---
title: "全志 H3 工具链命令速查表：看门狗与 Bootloader 交接（Allwinner H3（Orange Pi PC/Zero） · R06-008）"
description: "全志 H3 工具链命令速查表：看门狗与 Bootloader 交接；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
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

# 全志 H3 工具链命令速查表：看门狗与 Bootloader 交接（Allwinner H3（Orange Pi PC/Zero） · R06-008）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-allwinner-toolchain-watchdog

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R06-008-allwinner-toolchain-watchdog）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R06-008-allwinner-toolchain-watchdog）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-008-allwinner-toolchain-watchdog）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-008-allwinner-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-008-allwinner-toolchain-watchdog）
- 能力口径：全志 H3 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-008-allwinner-toolchain-watchdog）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R06-008-allwinner-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-008-allwinner-toolchain-watchdog）
- 本页编号：R06-008-allwinner-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与 Bootloader 交接**：全志 H3（适用 Allwinner H3（Orange Pi PC/Zero））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「看门狗与 Bootloader 交接」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-008-allwinner-toolchain-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H3 Datasheet 与 User Manual 与页首为准（本表 R06-008-allwinner-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watchdog）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本篇焦点资源 `电源去耦与散热` 与 `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）` 用于「看门狗与 Bootloader 交接」的最小复验；全志 H3 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-008-allwinner-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与 Bootloader 交接**：电源去耦与散热；板级 40-pin 排针（按板卡引脚图）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-008-allwinner-toolchain-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗与 Bootloader 交接**：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H3 Datasheet 与 User Manual 与 SDK 头文件复核（本表 R06-008-allwinner-toolchain-watchdog）。
5. **API/命令与工具链调用｜看门狗与 Bootloader 交接**：echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；systemctl show -p RuntimeWatchdogUSec；代表性命令 `gpiomon -c gpiochip0 6`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-008-allwinner-toolchain-watchdog）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=、systemctl show -p RuntimeWatchdogUSec 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-allwinner-toolchain-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-008-allwinner-toolchain-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi…；中断优先级与响应（中断优先级）：Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属…；时钟树与定时源（时钟）：Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC time…；调度与实时性（调度）：Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-008-allwinner-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-008-allwinner-toolchain-watchdog）。
9. **错误码与现场定位｜看门狗与 Bootloader 交接**：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 和 `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-allwinner-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：Allwinner H3（四核 Cortex-A7） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖故障）；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康查验/服务重启策略；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 systemctl show -p RuntimeWatchdogUSec（本篇 R06-008-allwinner-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H3 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-008-allwinner-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-allwinner-toolchain-watchdog；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi PC/Zero 板级原理图与 Device Tree，并对照 Allwinner H3 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-allwinner-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（看门狗与 Bootloader 交接） | `gpiomon -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-008 焦点: 电源去耦与散热；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（看门狗与 Bootloader 交接） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-008 焦点: 板级 40-pin 排针（按板卡引脚图）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（看门狗与 Bootloader 交接） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-008 焦点: RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（看门狗与 Bootloader 交接） | `ls -l /dev/watchdog* 2>/dev/null // true` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-008 焦点: 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（看门狗与 Bootloader 交接） | `wdctl 2>/dev/null // true` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-008 焦点: 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-008 · 全志 H3 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 看门狗与 Bootloader 交接 | 适用: Allwinner H3（Orange Pi PC/Zero）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
gpiodetect
echo 'verify R06-008 watchdog allwinner done'
```

## 使用与核验建议

联调 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「看门狗与 Bootloader 交接」前，先读清 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 systemctl show -p RuntimeWatchdogUSec 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-008-allwinner-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-allwinner-toolchain-watchdog）。

## 易错点与边界条件

- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本篇 R06-008-allwinner-toolchain-watchdog 观察项）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本篇 R06-008-allwinner-toolchain-watchdog 观察项）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）（本表 R06-008-allwinner-toolchain-watchdog 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-008-allwinner-toolchain-watchdog）。
- 版本边界：R06-008-allwinner-toolchain-watchdog 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-allwinner-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-allwinner-toolchain-watchdog 迁移前先核对「看门狗与 Bootloader 交接」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 systemctl show -p RuntimeWatchdogUSec），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「看门狗与 Bootloader 交接」在 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 上搭建最小复验，记录 `gpiomon -c gpiochip0 6` 的输出，并查验 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 的读回值（R06-008-allwinner-toolchain-watchdog）。
- 任务 B：以 systemctl show -p RuntimeWatchdogUSec 作交叉排查，对照 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 与 `电源去耦与散热` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-allwinner-toolchain-watchdog）。
- 任务 C：构造「systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图（R06-008-allwinner-toolchain-watchdog）。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-008｜本表 R06-008-allwinner-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-008 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=
wdctl 2>/dev/null // true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 电源去耦与散热 的复用、电平、调试口与时钟约束 | R06-008-P086 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 20 ms；超时示例 526 ms | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；示例位域 0x19，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-008-R527 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1711 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T551 |
| 保护/恢复与错误项 | 错误示例：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E904 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回与版本 | R06-008-C986 |

- 本页核对顺序：RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） → /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） → gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-allwinner-toolchain-watchdog）。
- 本页唯一编号：R06-008-allwinner-toolchain-watchdog-7881；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电源去耦与散热（本页 R06-008-allwinner-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | nowayout=1 时无法通过 magic close 关闭看门狗 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-008-allwinner-toolchain-watchdog-S1-2732 |
| 快照 2（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `wdctl 2>/dev/null // true` | R06-008-allwinner-toolchain-watchdog-S2-2361 |
| 快照 3（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpiodetect` | R06-008-allwinner-toolchain-watchdog-S3-4032 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioinfo` | R06-008-allwinner-toolchain-watchdog-S4-2795 |
| 快照 5（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpioget -c gpiochip0 6` | R06-008-allwinner-toolchain-watchdog-S5-1615 |
| 快照 6（看门狗与复位安全） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioset -c gpiochip0 6=1` | R06-008-allwinner-toolchain-watchdog-S6-0520 |
| 快照 7（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpiomon -c gpiochip0 6` | R06-008-allwinner-toolchain-watchdog-S7-1005 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-008-allwinner-toolchain-watchdog-S8-5396 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-008-allwinner-toolchain-watchdog-S9-8762 |
| 快照 10（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-008-allwinner-toolchain-watchdog-S10-1431 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=2882ms PRESC=34 RELOAD=262 RST=0x03` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V525 |
| V2 | `WDT=IWDG-2 TIMEOUT=1366ms PRESC=250 RELOAD=1598 RST=0x8B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V150 |
| V3 | `WDT=IWDG-2 TIMEOUT=262ms PRESC=234 RELOAD=250 RST=0xB1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V689 |
| V4 | `WDT=IWDG-2 TIMEOUT=2598ms PRESC=110 RELOAD=1403 RST=0xFC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V682 |
| V5 | `WDT=IWDG-2 TIMEOUT=1250ms PRESC=63 RELOAD=3475 RST=0x05` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V573 |
| V6 | `WDT=IWDG-2 TIMEOUT=2403ms PRESC=119 RELOAD=3624 RST=0x93` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V695 |
| V7 | `WDT=IWDG-3 TIMEOUT=1475ms PRESC=80 RELOAD=264 RST=0x79` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V148 |
| V8 | `WDT=IWDG-3 TIMEOUT=2624ms PRESC=204 RELOAD=1386 RST=0xC5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V417 |
| V9 | `WDT=IWDG-0 TIMEOUT=264ms PRESC=178 RELOAD=3171 RST=0x04` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V019 |
| V10 | `WDT=IWDG-0 TIMEOUT=2386ms PRESC=235 RELOAD=2927 RST=0xCB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V002 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi PC/Zero 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-008-allwinner-toolchain-watchdog）：适用 Allwinner H3（Orange Pi PC/Zero），主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-allwinner-toolchain-009.md)
- [上一轮同类速查表 R05](./r05-allwinner-toolchain-008.md)
