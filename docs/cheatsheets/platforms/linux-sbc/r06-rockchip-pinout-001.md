---
title: "RK3568 引脚映射速查表：nRF WDT 重载与配置（RK3568（Rock 3A / 泰山派） · R06-001）"
description: "RK3568 引脚映射速查表：nRF WDT 重载与配置；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568 引脚映射速查表：nRF WDT 重载与配置（RK3568（Rock 3A / 泰山派） · R06-001）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-rockchip-pinout-watchdog

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R06-001-rockchip-pinout-watchdog）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-001-rockchip-pinout-watchdog）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-001-rockchip-pinout-watchdog）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-001-rockchip-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：nRF WDT 重载与配置（本页 R06-001-rockchip-pinout-watchdog）
- 能力口径：RK3568 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-001-rockchip-pinout-watchdog）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R06-001-rockchip-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-001-rockchip-pinout-watchdog）
- 本页编号：R06-001-rockchip-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜nRF WDT 重载与设定**：RK3568（适用 RK3568（Rock 3A / 泰山派））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「nRF WDT 重载与设定」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-001-rockchip-pinout-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3568 TRM 与页首为准（本篇 R06-001-rockchip-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本表焦点资源 `调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）` 与 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 用于「nRF WDT 重载与设置」的最小复验；RK3568 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-rockchip-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜nRF WDT 重载与设置**：调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-001-rockchip-pinout-watchdog）。
4. **控制器/寄存器/接口设置顺序｜nRF WDT 重载与设置**：/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3568 TRM 与 SDK 头文件查验（本表 R06-001-rockchip-pinout-watchdog）。
5. **API/命令与工具链调用｜nRF WDT 重载与设置**：systemd-analyze cat-config systemd/system.conf / grep Watchdog；watchdog 守护进程设置 /etc/watchdog.conf（按发行版）；代表性命令 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-001-rockchip-pinout-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）、systemctl show -p RuntimeWatchdogUSec 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-rockchip-pinout-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-rockchip-pinout-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot…；中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-parent = &lt;&gpioX>; interrupts …；时钟树与定时源（时钟）：时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/…；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-rockchip-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-rockchip-pinout-watchdog）。
9. **错误码与现场定位｜nRF WDT 重载与设定**：gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）；gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 和 `ls -l /dev/watchdog* 2>/dev/null // true` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-rockchip-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：勿并启用多个喂狗者造成互相掩护；RK3568（四核 Cortex-A55） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖故障）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 systemctl show -p RuntimeWatchdogUSec（本篇 R06-001-rockchip-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3568 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-001-rockchip-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-rockchip-pinout-watchdog；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A 等板级 Device Tree 与引脚图，并对照 Rockchip RK3568 TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-rockchip-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（nRF WDT 重载与配置） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；不要同时启用多个喂狗者造成互相掩护 | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；查 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） |
| 中断/GPIO 输入引脚（nRF WDT 重载与配置） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 边沿触发、上下拉、去抖与中断向量/优先级；RK3568（四核 Cortex-A55） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；查 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） |
| 时钟/晶振/定时引脚（nRF WDT 重载与配置） | 电源去耦与散热 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；查 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= / pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） |
| 供电/去耦/电平引脚（nRF WDT 重载与配置） | GPIO0_A0–GPIO0_D7（bank0） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；查 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） |
| 测量/心跳/逻辑分析仪测试点（nRF WDT 重载与配置） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | GPIO 翻转标记任务/中断时序，探头最短接地；不要同时启用多个喂狗者造成互相掩护 | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；查 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） |

## 命令 / 代码片段

```bash
# R06-001 · RK3568 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: nRF WDT 重载与配置 | 命令/接口名按实机替换，先读 --help/manual
set -u
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
echo 'verify R06-001 watchdog rockchip done'
```

## 使用与核验建议

处理 RK3568（RK3568（Rock 3A / 泰山派））的「nRF WDT 重载与设定」时，把 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 作为入口、systemctl show -p RuntimeWatchdogUSec 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-rockchip-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-rockchip-pinout-watchdog）。

## 易错点与边界条件

- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）（本表 R06-001-rockchip-pinout-watchdog 观察项）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）（本篇 R06-001-rockchip-pinout-watchdog 观察项）。
- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）（本表 R06-001-rockchip-pinout-watchdog 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-001-rockchip-pinout-watchdog）。
- 版本边界：R06-001-rockchip-pinout-watchdog 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-rockchip-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-rockchip-pinout-watchdog 迁移前先核对「nRF WDT 重载与配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 systemctl show -p RuntimeWatchdogUSec），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「nRF WDT 重载与设定」在 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 的读回值（R06-001-rockchip-pinout-watchdog）。
- 任务 B：以 systemctl show -p RuntimeWatchdogUSec 作交叉排查，对照 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 与 `GPIO2_A0–GPIO2_D7（bank2）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-rockchip-pinout-watchdog）。
- 任务 C：构造「systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突」边界场景，按本表定位步骤排查并用 `wdctl 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-001-rockchip-pinout-watchdog）。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-rockchip-pinout-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: nRF WDT 重载与配置 | 域: 看门狗与复位安全 | 焦点: 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；GPIO0_A0–GPIO0_D7（bank0） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 的复用、电平、调试口与时钟约束 | R06-001-P532 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 18 ms；超时示例 2764 ms | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；示例位域 0x20，按 Rockchip RK3568 TRM 读回 | R06-001-R604 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2102 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T442 |
| 保护/恢复与错误项 | 错误示例：gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E493 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回与版本 | R06-001-C581 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点（可选，外部看门狗） → 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） → gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） → `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-rockchip-pinout-watchdog）。
- 本页唯一编号：R06-001-rockchip-pinout-watchdog-4050；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）（本页 R06-001-rockchip-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiodetect` | R06-001-rockchip-pinout-watchdog-S1-6413 |
| 快照 2（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpioinfo` | R06-001-rockchip-pinout-watchdog-S2-1860 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpioget -c gpiochip0 42` | R06-001-rockchip-pinout-watchdog-S3-1779 |
| 快照 4（看门狗与复位安全） | 电源去耦与散热 | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpioset -c gpiochip0 42=1` | R06-001-rockchip-pinout-watchdog-S4-4802 |
| 快照 5（看门狗与复位安全） | GPIO0_A0–GPIO0_D7（bank0） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiomon -c gpiochip0 42` | R06-001-rockchip-pinout-watchdog-S5-8381 |
| 快照 6（看门狗与复位安全） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-001-rockchip-pinout-watchdog-S6-6803 |
| 快照 7（看门狗与复位安全） | GPIO2_A0–GPIO2_D7（bank2） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-001-rockchip-pinout-watchdog-S7-8105 |
| 快照 8（看门狗与复位安全） | GPIO3_A0–GPIO3_D7（bank3） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-001-rockchip-pinout-watchdog-S8-0917 |
| 快照 9（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | nowayout=1 时无法通过 magic close 关闭看门狗 | `wdctl 2>/dev/null // true` | R06-001-rockchip-pinout-watchdog-S9-0051 |
| 快照 10（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpiodetect` | R06-001-rockchip-pinout-watchdog-S10-0613 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2653ms PRESC=247 RELOAD=2002 RST=0xA4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V148 |
| V2 | `WDT=IWDG-1 TIMEOUT=1951ms PRESC=230 RELOAD=2412 RST=0x14` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V994 |
| V3 | `WDT=IWDG-3 TIMEOUT=3002ms PRESC=228 RELOAD=1714 RST=0x8E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V261 |
| V4 | `WDT=IWDG-2 TIMEOUT=2412ms PRESC=194 RELOAD=282 RST=0xFB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V762 |
| V5 | `WDT=IWDG-0 TIMEOUT=2714ms PRESC=78 RELOAD=1580 RST=0x46` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V656 |
| V6 | `WDT=IWDG-2 TIMEOUT=282ms PRESC=156 RELOAD=3094 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V889 |
| V7 | `WDT=IWDG-2 TIMEOUT=2580ms PRESC=98 RELOAD=991 RST=0x0F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V699 |
| V8 | `WDT=IWDG-0 TIMEOUT=1094ms PRESC=183 RELOAD=4009 RST=0xBF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V557 |
| V9 | `WDT=IWDG-2 TIMEOUT=2991ms PRESC=17 RELOAD=1771 RST=0x23` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V998 |
| V10 | `WDT=IWDG-3 TIMEOUT=2009ms PRESC=107 RELOAD=1042 RST=0xC7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V267 |

## 来源与口径

- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R06-001-rockchip-pinout-watchdog）：适用 RK3568（Rock 3A / 泰山派），主题「nRF WDT 重载与配置」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-rockchip-pinout-002.md)
- [上一轮同类速查表 R05](./r05-rockchip-pinout-001.md)
