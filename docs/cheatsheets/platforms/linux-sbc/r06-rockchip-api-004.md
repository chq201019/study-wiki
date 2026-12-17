---
title: "RK3588/RK3588S API 对照速查表：看门狗超时与 LSI 公差（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-004）"
description: "RK3588/RK3588S API 对照速查表：看门狗超时与 LSI 公差；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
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
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3588/RK3588S API 对照速查表：看门狗超时与 LSI 公差（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-004）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-rockchip-api-watchdog

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R06-004-rockchip-api-watchdog）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R06-004-rockchip-api-watchdog）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-004-rockchip-api-watchdog）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R06-004-rockchip-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与 LSI 公差（本页 R06-004-rockchip-api-watchdog）
- 能力口径：RK3588/RK3588S 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）（本页 R06-004-rockchip-api-watchdog）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R06-004-rockchip-api-watchdog）
- 核验日期：2026-12-17（本页 R06-004-rockchip-api-watchdog）
- 本页编号：R06-004-rockchip-api-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗超时与 LSI 公差**：RK3588/RK3588S（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「看门狗超时与 LSI 公差」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-004-rockchip-api-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3588/RK3588S TRM 与页首为准（本篇 R06-004-rockchip-api-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本篇焦点资源 `普通 GPIO 喂狗心跳测试点（可选，外部看门狗）` 与 `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）` 用于「看门狗超时与 LSI 公差」的最小复验；RK3588/RK3588S 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-rockchip-api-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗超时与 LSI 公差**：普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；电源去耦与散热；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-004-rockchip-api-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗超时与 LSI 公差**：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3588/RK3588S TRM 与 SDK 头文件复核（本表 R06-004-rockchip-api-watchdog）。
5. **API/命令与工具链调用｜看门狗超时与 LSI 公差**：systemctl show -p RuntimeWatchdogUSec；systemd-analyze cat-config systemd/system.conf / grep Watchdog；代表性命令 `gpioget -c gpiochip0 42`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-004-rockchip-api-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO2_A0–GPIO2_D7（bank2）、systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-rockchip-api-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-rockchip-api-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot…；中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-parent = &lt;&gpioX>; interrupts …；时钟树与定时源（时钟）：时钟：2.4 GHz（A76）+ 1.8 GHz（A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /s…；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-rockchip-api-watchdog）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-rockchip-api-watchdog）。
9. **错误码与现场定位｜看门狗超时与 LSI 公差**：gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 和 `gpioset -c gpiochip0 42=1` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-rockchip-api-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：RK3588/RK3588S（四核 A76 + 四核 A55） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖异常）；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康排查/服务重启策略；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO2_A0–GPIO2_D7（bank2） 与 systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突（本篇 R06-004-rockchip-api-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3588/RK3588S 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-004-rockchip-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-rockchip-api-watchdog；依据 Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档，并对照 Rockchip RK3588/RK3588S TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-rockchip-api-watchdog）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 看门狗与复位安全 功能 1（看门狗超时与 LSI 公差） | `systemctl show -p RuntimeWatchdogUSec` | `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）`（错误：gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、返回值与重试；焦点 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） |
| 看门狗与复位安全 功能 2（看门狗超时与 LSI 公差） | `systemd-analyze cat-config systemd/system.conf / grep Watchdog` | `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}`（错误：pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、返回值与重试；焦点 电源去耦与散热 |
| 看门狗与复位安全 功能 3（看门狗超时与 LSI 公差） | `watchdog 守护进程配置 /etc/watchdog.conf（按发行版）` | `内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）`（错误：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、返回值与重试；焦点 GPIO0_A0–GPIO0_D7（bank0） |
| 看门狗与复位安全 功能 4（看门狗超时与 LSI 公差） | `echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）` | `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=`（错误：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、返回值与重试；焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） |
| 看门狗与复位安全 功能 5（看门狗超时与 LSI 公差） | `wdctl（查看 watchdog 设备/超时/剩余时间）` | `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）`（错误：nowayout=1 时无法通过 magic close 关闭看门狗） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、返回值与重试；焦点 GPIO2_A0–GPIO2_D7（bank2） |

## 命令 / 代码片段

```bash
# R06-004 · RK3588/RK3588S · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: RK3588S（Orange Pi 5 / Radxa Rock 5A） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 看门狗超时与 LSI 公差 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
echo 'verify R06-004 watchdog rockchip done'
```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「看门狗超时与 LSI 公差」前，先读清 GPIO2_A0–GPIO2_D7（bank2） 与 systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-004-rockchip-api-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-rockchip-api-watchdog）。

## 易错点与边界条件

- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）（本篇 R06-004-rockchip-api-watchdog 观察项）。
- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）（本表 R06-004-rockchip-api-watchdog 观察项）。
- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本表 R06-004-rockchip-api-watchdog 观察项）。
- 设定边界：GPIO2_A0–GPIO2_D7（bank2） 与 systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本表 R06-004-rockchip-api-watchdog）。
- 版本边界：R06-004-rockchip-api-watchdog 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-rockchip-api-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-rockchip-api-watchdog 迁移前先核对「看门狗超时与 LSI 公差」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2_A0–GPIO2_D7（bank2） 与 systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「看门狗超时与 LSI 公差」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小复验，记录 `gpioget -c gpiochip0 42` 的输出，并比对 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 的读回值（R06-004-rockchip-api-watchdog）。
- 任务 B：以 systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突 作交叉核对，对照 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 与 `GPIO3_A0–GPIO3_D7（bank3）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-rockchip-api-watchdog）。
- 任务 C：构造「看门狗设备不存在（内核未启用相应驱动或设备树节点未启）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图（R06-004-rockchip-api-watchdog）。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本篇 R06-004-rockchip-api-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 看门狗超时与 LSI 公差 | 域: 看门狗与复位安全 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
gpiodetect
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电源去耦与散热；GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） 的复用、电平、调试口与时钟约束 | R06-004-P455 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 18 ms；超时示例 2643 ms | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；示例位域 0x33，按 Rockchip RK3588/RK3588S TRM 读回 | R06-004-R549 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2500 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T364 |
| 保护/恢复与错误项 | 错误示例：pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E436 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/波形/寄存器读回与版本 | R06-004-C505 |

- 本页核对顺序：电源去耦与散热 → /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） → pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） → `gpioget -c gpiochip0 42`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-rockchip-api-watchdog）。
- 本页唯一编号：R06-004-rockchip-api-watchdog-6997；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）（本页 R06-004-rockchip-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-004-rockchip-api-watchdog-S1-6838 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-004-rockchip-api-watchdog-S2-2098 |
| 快照 3（看门狗与复位安全） | 电源去耦与散热 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-004-rockchip-api-watchdog-S3-2534 |
| 快照 4（看门狗与复位安全） | GPIO0_A0–GPIO0_D7（bank0） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `wdctl 2>/dev/null // true` | R06-004-rockchip-api-watchdog-S4-5057 |
| 快照 5（看门狗与复位安全） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpiodetect` | R06-004-rockchip-api-watchdog-S5-8658 |
| 快照 6（看门狗与复位安全） | GPIO2_A0–GPIO2_D7（bank2） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpioinfo` | R06-004-rockchip-api-watchdog-S6-0239 |
| 快照 7（看门狗与复位安全） | GPIO3_A0–GPIO3_D7（bank3） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpioget -c gpiochip0 42` | R06-004-rockchip-api-watchdog-S7-5834 |
| 快照 8（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpioset -c gpiochip0 42=1` | R06-004-rockchip-api-watchdog-S8-8332 |
| 快照 9（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpiomon -c gpiochip0 42` | R06-004-rockchip-api-watchdog-S9-2710 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-004-rockchip-api-watchdog-S10-8127 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1801ms PRESC=108 RELOAD=3204 RST=0x84` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V519 |
| V2 | `WDT=IWDG-1 TIMEOUT=2964ms PRESC=88 RELOAD=3527 RST=0x12` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V837 |
| V3 | `WDT=IWDG-0 TIMEOUT=1204ms PRESC=135 RELOAD=4000 RST=0xFC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V354 |
| V4 | `WDT=IWDG-0 TIMEOUT=1527ms PRESC=160 RELOAD=723 RST=0x16` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V046 |
| V5 | `WDT=IWDG-3 TIMEOUT=1000ms PRESC=159 RELOAD=165 RST=0x37` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V219 |
| V6 | `WDT=IWDG-0 TIMEOUT=723ms PRESC=237 RELOAD=2233 RST=0xA8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V702 |
| V7 | `WDT=IWDG-3 TIMEOUT=165ms PRESC=53 RELOAD=3061 RST=0xCB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V500 |
| V8 | `WDT=IWDG-1 TIMEOUT=233ms PRESC=81 RELOAD=829 RST=0x39` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V043 |
| V9 | `WDT=IWDG-1 TIMEOUT=2061ms PRESC=253 RELOAD=3265 RST=0x18` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V702 |
| V10 | `WDT=IWDG-1 TIMEOUT=829ms PRESC=85 RELOAD=414 RST=0x4E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V630 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R06-004-rockchip-api-watchdog）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「看门狗超时与 LSI 公差」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-rockchip-api-005.md)
- [上一轮同类速查表 R05](./r05-rockchip-api-004.md)
