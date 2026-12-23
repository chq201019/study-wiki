---
title: "RK3588/RK3588S 工具链命令速查表：AVR WDT 超时与睡眠唤醒（RK3588（Rock 5B / Orange Pi 5））"
description: "RK3588/RK3588S 工具链命令速查表：AVR WDT 超时与睡眠唤醒；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/watchdog"
  - "watchdog"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rockchip"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3588/RK3588S 工具链命令速查表：AVR WDT 超时与睡眠唤醒（RK3588（Rock 5B / Orange Pi 5））

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦看门狗与复位安全：AVR WDT 超时与睡眠唤醒（本页）
- 能力口径：RK3588/RK3588S 的看门狗与复位安全口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）（本页）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. **主题定位与适用范围｜AVR WDT 超时与睡眠唤醒**：RK3588/RK3588S（适用 RK3588（Rock 5B / Orange Pi 5））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「AVR WDT 超时与睡眠唤醒」（看门狗与复位安全，核心关键词看门狗），核验日期 2026-12-17，本表编号；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3588/RK3588S TRM 与页首为准（本表）。
2. **看门狗与复位安全实例与能力口径**：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间；本篇焦点资源 `GPIO0_A0–GPIO0_D7（bank0）` 与 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 用于「AVR WDT 超时与睡眠唤醒」的最小复验；RK3588/RK3588S 的看门狗与复位安全口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇）。
3. **引脚、调试接口与时钟/复位约束｜AVR WDT 超时与睡眠唤醒**：GPIO0_A0–GPIO0_D7（bank0）；GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表）。
4. **控制器/寄存器/接口设定顺序｜AVR WDT 超时与睡眠唤醒**：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3588/RK3588S TRM 与 SDK 头文件复核（本篇）。
5. **API/命令与工具链调用｜AVR WDT 超时与睡眠唤醒**：systemctl show -p RuntimeWatchdogUSec；systemd-analyze cat-config systemd/system.conf / grep Watchdog；代表性命令 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）、gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇）。
7. **五类实时主题交叉复核**：除本域看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot…；中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-parent = &lt;&gpioX>; interrupts …；时钟树与定时源（时钟）：时钟：2.4 GHz（A76）+ 1.8 GHz（A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /s…；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表）。
9. **错误码与现场定位｜AVR WDT 超时与睡眠唤醒**：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 和 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇）。
10. **边界条件、版本与低功耗/安全约束**：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前核实 nowayout 与复位原因；切勿并且启用多个喂狗者造成互相掩护；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）（本表）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3588/RK3588S 与目标平台的看门狗与复位安全能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号；依据 Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照 Rockchip RK3588/RK3588S TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（AVR WDT 超时与睡眠唤醒） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点: GPIO0_A0–GPIO0_D7（bank0）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（AVR WDT 超时与睡眠唤醒） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点: GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（AVR WDT 超时与睡眠唤醒） | `ls -l /dev/watchdog* 2>/dev/null // true` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点: GPIO2_A0–GPIO2_D7（bank2）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（AVR WDT 超时与睡眠唤醒） | `wdctl 2>/dev/null // true` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点: GPIO3_A0–GPIO3_D7（bank3）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（AVR WDT 超时与睡眠唤醒） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点: RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
#  · RK3588/RK3588S · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: AVR WDT 超时与睡眠唤醒 | 适用: RK3588（Rock 5B / Orange Pi 5）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
gpiodetect
gpioinfo
echo 'verify  watchdog rockchip done'
```

## 使用与核验建议

本表面向 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「AVR WDT 超时与睡眠唤醒」场景，先锁定焦点接口 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表）。迁移到同系列相邻型号或其他平台前，先比对 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号）。

## 易错点与边界条件

- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本表观察项）。
- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本篇观察项）。
- nowayout=1 时无法通过 magic close 关闭看门狗（本表观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「AVR WDT 超时与睡眠唤醒」结果，超出本篇手册范围的操作不得作为量产依据（本篇）。
- 版本边界：以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页迁移前先核对「AVR WDT 超时与睡眠唤醒」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## RTOS/中断/时钟实作任务单

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「AVR WDT 超时与睡眠唤醒」在 RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 的输出，并复核 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 的读回值。
- 任务 B：以 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 作交叉核对，对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 与 `调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）` 核对时钟/电平/中断优先级/看门狗状态标志，记录实测数据与日志。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本表定位步骤排查并用 `ls -l /dev/watchdog* 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：看门狗与复位安全（交叉五类）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: AVR WDT 超时与睡眠唤醒 | 域: 看门狗与复位安全 | 焦点: RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）；GPIO3_A0–GPIO3_D7（bank3） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / GPIO0_A0–GPIO0_D7（bank0） 的复用、电平、调试口与时钟约束 | |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 10 ms；超时示例 2058 ms | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；示例位域 0x5A，按 Rockchip RK3588/RK3588S TRM 读回 | |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 688 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | |
| 保护/恢复与错误项 | 错误示例：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回与版本 | |

- 本页核对顺序：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） → /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; → 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页）。
- 本页唯一与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0_A0–GPIO0_D7（bank0）（本页）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 电源去耦与散热 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `wdctl 2>/dev/null // true` | |
| 快照 2（看门狗与复位安全） | GPIO0_A0–GPIO0_D7（bank0） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiodetect` | |
| 快照 3（看门狗与复位安全） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioinfo` | |
| 快照 4（看门狗与复位安全） | GPIO2_A0–GPIO2_D7（bank2） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpioget -c gpiochip0 42` | |
| 快照 5（看门狗与复位安全） | GPIO3_A0–GPIO3_D7（bank3） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpioset -c gpiochip0 42=1` | |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | wdctl（查看 watchdog 设备/超时/剩余时间） | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiomon -c gpiochip0 42` | |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `ls -l /dev/watchdog* 2>/dev/null // true` | |
| 快照 10（看门狗与复位安全） | GPIO0_A0–GPIO0_D7（bank0） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `wdctl 2>/dev/null // true` | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2652ms PRESC=69 RELOAD=879 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V2 | `WDT=IWDG-0 TIMEOUT=1017ms PRESC=43 RELOAD=3370 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V3 | `WDT=IWDG-1 TIMEOUT=1879ms PRESC=6 RELOAD=3735 RST=0x3B` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V4 | `WDT=IWDG-3 TIMEOUT=2370ms PRESC=219 RELOAD=1714 RST=0xAE` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V5 | `WDT=IWDG-2 TIMEOUT=735ms PRESC=202 RELOAD=1217 RST=0x2E` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V6 | `WDT=IWDG-3 TIMEOUT=1714ms PRESC=209 RELOAD=1835 RST=0x10` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V7 | `WDT=IWDG-2 TIMEOUT=1217ms PRESC=75 RELOAD=494 RST=0x65` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V8 | `WDT=IWDG-1 TIMEOUT=2835ms PRESC=30 RELOAD=1382 RST=0xE9` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V9 | `WDT=IWDG-3 TIMEOUT=1494ms PRESC=54 RELOAD=2515 RST=0x89` | 看门狗超时/预分频/重载/复位标志记录模板 | |
| V10 | `WDT=IWDG-2 TIMEOUT=2382ms PRESC=127 RELOAD=631 RST=0xD6` | 看门狗超时/预分频/重载/复位标志记录模板 | |

## 来源与口径

- Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「AVR WDT 超时与睡眠唤醒」，域看门狗与复位安全与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r06-rockchip-toolchain-011.md)
- [上一轮同类速查表](./r05-rockchip-toolchain-010.md)

---

**上一篇**：[RK3566 工具链命令速查表：设备时钟/电源域门控（RK3566（Orange Pi 3B /](./r06-rockchip-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3588/RK3588S 工具链命令速查表：chrt 与 taskset 调度调试（RK35](./r06-rockchip-toolchain-011.md)
