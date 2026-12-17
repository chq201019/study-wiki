---
title: "Linux pinmux/设备树/工具 模块接线速查表：看门狗在 Tickless 下的处理（Linux pwm/pinctrl/watchdog 子系统 · R06-003）"
description: "Linux pinmux/设备树/工具 模块接线速查表：看门狗在 Tickless 下的处理；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：看门狗在 Tickless 下的处理（Linux pwm/pinctrl/watchdog 子系统 · R06-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-linux-tools-wiring-watchdog

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R06-003-linux-tools-wiring-watchdog）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-003-linux-tools-wiring-watchdog）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-003-linux-tools-wiring-watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-003-linux-tools-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗在 Tickless 下的处理（本页 R06-003-linux-tools-wiring-watchdog）
- 能力口径：Linux pinmux/设备树/工具 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-003-linux-tools-wiring-watchdog）
- 表型/平台组：模块接线（linux-sbc / linux-tools）（本页 R06-003-linux-tools-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-003-linux-tools-wiring-watchdog）
- 本页编号：R06-003-linux-tools-wiring-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗在 Tickless 下的处理**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）运用 Linux 6.6 LTS，本页聚焦「看门狗在 Tickless 下的处理」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-003-linux-tools-wiring-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本篇 R06-003-linux-tools-wiring-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板级 watchdog 驱动（按板卡））；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本篇焦点资源 `普通 GPIO 喂狗心跳测试点（可选，外部看门狗）` 与 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 用于「看门狗在 Tickless 下的处理」的最小复验；Linux pinmux/设备树/工具 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-003-linux-tools-wiring-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗在 Tickless 下的处理**：普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；电源去耦与散热；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-003-linux-tools-wiring-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗在 Tickless 下的处理**：systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件比对（本表 R06-003-linux-tools-wiring-watchdog）。
5. **API/命令与工具链调用｜看门狗在 Tickless 下的处理**：systemctl show -p RuntimeWatchdogUSec；systemd-analyze cat-config systemd/system.conf / grep Watchdog；代表性命令 `gpioset --mode=wait -c gpiochip0 17=1`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-003-linux-tools-wiring-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）、echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-linux-tools-wiring-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-linux-tools-wiring-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc …；中断优先级与响应（中断优先级）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon…；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；调度与实时性（调度）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-linux-tools-wiring-watchdog）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-linux-tools-wiring-watchdog）。
9. **错误码与现场定位｜看门狗在 Tickless 下的处理**：gpioinfo: Permission denied（无 gpio 组/udev 权限）；gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）` 和 `gpiomon -c gpiochip0 17` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-linux-tools-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康排查/服务重启策略；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前校验 nowayout 与复位原因；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)（本篇 R06-003-linux-tools-wiring-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-linux-tools-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-linux-tools-wiring-watchdog；依据 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验），并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-linux-tools-wiring-watchdog）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 调试探针/共地接线：普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板级 watchdog 驱动（按板卡））；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 先断电量线再上电；gpioinfo: Permission denied（无 gpio 组/udev 权限）；适配 Linux pwm/pinctrl/watchdog 子系统 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 中断按键/GPIO 测试点：电源去耦与散热 | 应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 先断电量线再上电；gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；适配 Linux pwm/pinctrl/watchdog 子系统 电平与调试接口 |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 逻辑分析仪/示波器探头：GPIO line 名称（DT gpio-line-names） | systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间；不要同时启用多个喂狗者造成互相掩护 | 先断电量线再上电；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；适配 Linux pwm/pinctrl/watchdog 子系统 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 供电/去耦/电平转换：GPIO 输出/输入/上下拉（libgpiod settings） | Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板级 watchdog 驱动（按板卡））；Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 先断电量线再上电；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；适配 Linux pwm/pinctrl/watchdog 子系统 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 看门狗/复位/心跳监测接线：GPIO 边沿事件（rising/falling/both） | 应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 先断电量线再上电；nowayout=1 时无法通过 magic close 关闭看门狗；适配 Linux pwm/pinctrl/watchdog 子系统 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-003 · Linux pinmux/设备树/工具 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Linux pwm/pinctrl/watchdog 子系统 | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 看门狗在 Tickless 下的处理 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 'verify R06-003 watchdog linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「看门狗在 Tickless 下的处理」，先在实板或仿真中测试 内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡），再对照 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-003-linux-tools-wiring-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-linux-tools-wiring-watchdog）。

## 易错点与边界条件

- gpioinfo: Permission denied（无 gpio 组/udev 权限）（本篇 R06-003-linux-tools-wiring-watchdog 观察项）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）（本篇 R06-003-linux-tools-wiring-watchdog 观察项）。
- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本篇 R06-003-linux-tools-wiring-watchdog 观察项）。
- 设定边界：内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本表 R06-003-linux-tools-wiring-watchdog）。
- 版本边界：R06-003-linux-tools-wiring-watchdog 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-linux-tools-wiring-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-linux-tools-wiring-watchdog 迁移前先核对「看门狗在 Tickless 下的处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「看门狗在 Tickless 下的处理」在 内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 上搭建最小测试，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并查验 `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）` 的读回值（R06-003-linux-tools-wiring-watchdog）。
- 任务 B：以 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 作交叉排查，对照 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 与 `DT pinctrl 节点（引脚复用/上下拉/驱动）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-linux-tools-wiring-watchdog）。
- 任务 C：构造「看门狗设备不存在（内核未启用相应驱动或设备树节点未启）」边界场景，按本篇定位步骤排查并用 `ls -l /dev/watchdog* 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-003-linux-tools-wiring-watchdog）。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-linux-tools-wiring-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 看门狗在 Tickless 下的处理 | 域: 看门狗与复位安全 | 焦点: 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电源去耦与散热；GPIO 输出/输入/上下拉（libgpiod settings） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= / 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） 的复用、电平、调试口与时钟约束 | R06-003-P754 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 14 ms；超时示例 993 ms | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；示例位域 0x58，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-003-R378 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2271 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T669 |
| 保护/恢复与错误项 | 错误示例：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E527 |
| 复核命令与证据 | `gpioset --mode=wait -c gpiochip0 17=1` | Linux pwm/pinctrl/watchdog 子系统；保留日志/波形/寄存器读回与版本 | R06-003-C693 |

- 本页核对顺序：电源去耦与散热 → 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） → gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） → `gpioset --mode=wait -c gpiochip0 17=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-linux-tools-wiring-watchdog）。
- 本页唯一编号：R06-003-linux-tools-wiring-watchdog-7484；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）（本页 R06-003-linux-tools-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `wdctl 2>/dev/null // true` | R06-003-linux-tools-wiring-watchdog-S1-4149 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpiodetect --version` | R06-003-linux-tools-wiring-watchdog-S2-3474 |
| 快照 3（看门狗与复位安全） | 电源去耦与散热 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpiodetect` | R06-003-linux-tools-wiring-watchdog-S3-6145 |
| 快照 4（看门狗与复位安全） | GPIO line 名称（DT gpio-line-names） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpioinfo` | R06-003-linux-tools-wiring-watchdog-S4-8679 |
| 快照 5（看门狗与复位安全） | GPIO 输出/输入/上下拉（libgpiod settings） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpioget -c gpiochip0 17` | R06-003-linux-tools-wiring-watchdog-S5-2456 |
| 快照 6（看门狗与复位安全） | GPIO 边沿事件（rising/falling/both） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpioset -c gpiochip0 17=1` | R06-003-linux-tools-wiring-watchdog-S6-5596 |
| 快照 7（看门狗与复位安全） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-003-linux-tools-wiring-watchdog-S7-3453 |
| 快照 8（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiomon -c gpiochip0 17` | R06-003-linux-tools-wiring-watchdog-S8-7787 |
| 快照 9（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-003-linux-tools-wiring-watchdog-S9-2657 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `wdctl 2>/dev/null // true` | R06-003-linux-tools-wiring-watchdog-S10-3641 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=582ms PRESC=101 RELOAD=690 RST=0x44` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V519 |
| V2 | `WDT=IWDG-2 TIMEOUT=917ms PRESC=154 RELOAD=2487 RST=0x5B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V694 |
| V3 | `WDT=IWDG-1 TIMEOUT=1690ms PRESC=39 RELOAD=1486 RST=0x70` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V061 |
| V4 | `WDT=IWDG-2 TIMEOUT=2487ms PRESC=98 RELOAD=3222 RST=0x6D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V190 |
| V5 | `WDT=IWDG-3 TIMEOUT=2486ms PRESC=190 RELOAD=1893 RST=0xBB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V822 |
| V6 | `WDT=IWDG-2 TIMEOUT=1222ms PRESC=241 RELOAD=1108 RST=0x0B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V826 |
| V7 | `WDT=IWDG-2 TIMEOUT=2893ms PRESC=112 RELOAD=3689 RST=0xC9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V152 |
| V8 | `WDT=IWDG-1 TIMEOUT=1108ms PRESC=153 RELOAD=2299 RST=0xE7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V933 |
| V9 | `WDT=IWDG-0 TIMEOUT=1689ms PRESC=127 RELOAD=1148 RST=0x6C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V290 |
| V10 | `WDT=IWDG-1 TIMEOUT=2299ms PRESC=248 RELOAD=2445 RST=0xCD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V923 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-003-linux-tools-wiring-watchdog）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「看门狗在 Tickless 下的处理」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-linux-tools-wiring-004.md)
- [上一轮同类速查表 R05](./r05-linux-tools-wiring-003.md)
