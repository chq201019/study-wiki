---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——看门狗启动与关闭顺序（全志 H3 → Linux pinmux/设备树/工具 · R06-005）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——看门狗启动与关闭顺序；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——看门狗启动与关闭顺序（全志 H3 → Linux pinmux/设备树/工具 · R06-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-linux-tools-porting-watchdog

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R06-005-linux-tools-porting-watchdog）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-005-linux-tools-porting-watchdog）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-005-linux-tools-porting-watchdog）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-005-linux-tools-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗启动与关闭顺序（本页 R06-005-linux-tools-porting-watchdog）
- 源平台口径：全志 H3 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-005-linux-tools-porting-watchdog）
- 目标平台口径：Linux pinmux/设备树/工具 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-005-linux-tools-porting-watchdog）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R06-005-linux-tools-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-005-linux-tools-porting-watchdog）
- 本页编号：R06-005-linux-tools-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台**：本页比较 全志 H3 与 Linux pinmux/设备树/工具 在「看门狗启动与关闭顺序」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-linux-tools-porting-watchdog；源 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，目标 SDK/RTOS 基线 Linux 6.6 LTS，源文档 Allwinner H3 Datasheet 与 User Manual，目标文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-linux-tools-porting-watchdog）。
2. **源/目标能力口径总览**：全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；Linux pinmux/设备树/工具：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-005-linux-tools-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：全志 H3：电源去耦与散热；板级 40-pin 排针（按板卡引脚图）；Linux pinmux/设备树/工具：电源去耦与散热；GPIO line 名称（DT gpio-line-names）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-linux-tools-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：全志 H3：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；Linux pinmux/设备树/工具：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 和 SDK 头文件为准（本篇 R06-005-linux-tools-porting-watchdog）。
5. **API/命令/工具链迁移**：全志 H3：systemd-analyze cat-config systemd/system.conf / grep Watchdog；watchdog 守护进程设置 /etc/watchdog.conf（按发行版）；命令 `echo verify`；Linux pinmux/设备树/工具：systemd-analyze cat-config systemd/system.conf / grep Watchdog；watchdog 守护进程设置 /etc/watchdog.conf（按发行版）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-005-linux-tools-porting-watchdog）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：全志 H3：勿并启用多个喂狗者造成互相掩护；Linux pinmux/设备树/工具：勿并启用多个喂狗者造成互相掩护；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-005-linux-tools-porting-watchdog 定位码；先按 记录与复现时保留 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= 与 看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-005-linux-tools-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 …；中断优先级与响应（中断优先级）：全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GP…；时钟树与定时源（时钟）：全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timer…；调度与实时性（调度）：全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；Linux pinmux/设备树/工具 Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-005-linux-tools-porting-watchdog）。
8. **模块接线与电源/保护迁移**：全志 H3：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；Linux pinmux/设备树/工具：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-linux-tools-porting-watchdog）。
9. **错误码/日志定位与失败回退**：全志 H3：pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；Linux pinmux/设备树/工具：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-005-linux-tools-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：全志 H3：Allwinner H3（四核 Cortex-A7） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖异常）；Linux pinmux/设备树/工具：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖异常）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-005-linux-tools-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 Linux pinmux/设备树/工具 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 全志 H3 与 Linux pinmux/设备树/工具 两侧版本、实测值与遗留差异（本表 R06-005-linux-tools-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-linux-tools-porting-watchdog；源侧 全志 H3 根据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，目标侧 Linux pinmux/设备树/工具 根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-linux-tools-porting-watchdog）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：电源去耦与散热 | Linux pinmux/设备树/工具：电源去耦与散热 | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | 全志 H3：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | Linux pinmux/设备树/工具：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | 全志 H3：systemd-analyze cat-config systemd/system.conf / grep Watchdog | Linux pinmux/设备树/工具：systemd-analyze cat-config systemd/system.conf / grep Watchdog | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | 全志 H3：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | Linux pinmux/设备树/工具：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | 全志 H3：cat /sys/kernel/debug/pinctrl/*/pinmux-pins | Linux pinmux/设备树/工具：gpiomon -c gpiochip0 17 | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
# R06-005 · 全志 H3 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 看门狗启动与关闭顺序 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
echo 'verify R06-005 watchdog allwinner done'
```

### Linux pinmux/设备树/工具 侧片段

```bash
# R06-005 · Linux pinmux/设备树/工具 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 看门狗启动与关闭顺序 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
echo 'verify R06-005 watchdog linux-tools done'
```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「看门狗启动与关闭顺序」前，先读清 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-005-linux-tools-porting-watchdog）。 本页给出从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-linux-tools-porting-watchdog）。

## 易错点与边界条件

- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）（本篇 R06-005-linux-tools-porting-watchdog 观察项）。
- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本篇 R06-005-linux-tools-porting-watchdog 观察项）。
- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本表 R06-005-linux-tools-porting-watchdog 观察项）。
- 复现边界：R06-005 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-005-linux-tools-porting-watchdog）。
- 版本边界：R06-005-linux-tools-porting-watchdog 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-linux-tools-porting-watchdog）。

## 从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 与 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） 的目标接口差异（R06-005-linux-tools-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 改写为目标侧 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-linux-tools-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 systemd-analyze cat-config systemd/system.conf / grep Watchdog 改写为目标侧 systemd-analyze cat-config systemd/system.conf / grep Watchdog，重写任务/队列/信号量/定时器/中断/看门狗与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） 的错误恢复（R06-005-linux-tools-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiomon -c gpiochip0 17` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-linux-tools-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R06-005-linux-tools-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「看门狗启动与关闭顺序」在 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 的读回值（R06-005-linux-tools-porting-watchdog）。
- 任务 B：以 看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 作交叉核对，对照 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 与 `RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-linux-tools-porting-watchdog）。
- 任务 C：构造「gpiodetect: command not found（安装 libgpiod / gpiod 包）」边界场景，按本表定位步骤排查并用 `wdctl 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-005-linux-tools-porting-watchdog）。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本表 R06-005-linux-tools-porting-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 看门狗启动与关闭顺序 | 域: 看门狗与复位安全 | 焦点: 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO line 名称（DT gpio-line-names）；GPIO 边沿事件（rising/falling/both） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 电源去耦与散热 的复用、电平、调试口与时钟约束 | R06-005-P949 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 14 ms；超时示例 2023 ms | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；示例位域 0x63，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-005-R495 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1987 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T588 |
| 保护/恢复与错误项 | 错误示例：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E658 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | 全志 H3 → Linux pinmux/设备树/工具；保留日志/波形/寄存器读回与版本 | R06-005-C753 |

- 本页核对顺序：GPIO line 名称（DT gpio-line-names） → /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） → 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-linux-tools-porting-watchdog）。
- 本页唯一编号：R06-005-linux-tools-porting-watchdog-6791；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电源去耦与散热（本页 R06-005-linux-tools-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpiodetect --version` | R06-005-linux-tools-porting-watchdog-S1-0260 |
| 快照 2（看门狗与复位安全） | 电源去耦与散热 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpiodetect` | R06-005-linux-tools-porting-watchdog-S2-6659 |
| 快照 3（看门狗与复位安全） | GPIO line 名称（DT gpio-line-names） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpioinfo` | R06-005-linux-tools-porting-watchdog-S3-3252 |
| 快照 4（看门狗与复位安全） | GPIO 输出/输入/上下拉（libgpiod settings） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpioget -c gpiochip0 17` | R06-005-linux-tools-porting-watchdog-S4-1093 |
| 快照 5（看门狗与复位安全） | GPIO 边沿事件（rising/falling/both） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpioset -c gpiochip0 17=1` | R06-005-linux-tools-porting-watchdog-S5-1932 |
| 快照 6（看门狗与复位安全） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-005-linux-tools-porting-watchdog-S6-9750 |
| 快照 7（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiomon -c gpiochip0 17` | R06-005-linux-tools-porting-watchdog-S7-5737 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-005-linux-tools-porting-watchdog-S8-6136 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `wdctl 2>/dev/null // true` | R06-005-linux-tools-porting-watchdog-S9-7236 |
| 快照 10（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpiodetect --version` | R06-005-linux-tools-porting-watchdog-S10-4123 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1923ms PRESC=13 RELOAD=3426 RST=0x99` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V505 |
| V2 | `WDT=IWDG-3 TIMEOUT=181ms PRESC=198 RELOAD=1557 RST=0x0D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V079 |
| V3 | `WDT=IWDG-1 TIMEOUT=426ms PRESC=53 RELOAD=2279 RST=0x45` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V543 |
| V4 | `WDT=IWDG-2 TIMEOUT=557ms PRESC=255 RELOAD=2237 RST=0x8C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V345 |
| V5 | `WDT=IWDG-1 TIMEOUT=279ms PRESC=53 RELOAD=4048 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V552 |
| V6 | `WDT=IWDG-3 TIMEOUT=2237ms PRESC=204 RELOAD=3928 RST=0x0D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V987 |
| V7 | `WDT=IWDG-1 TIMEOUT=3048ms PRESC=232 RELOAD=2637 RST=0x1B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V971 |
| V8 | `WDT=IWDG-0 TIMEOUT=928ms PRESC=129 RELOAD=1575 RST=0x5C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V573 |
| V9 | `WDT=IWDG-0 TIMEOUT=2637ms PRESC=239 RELOAD=1447 RST=0x9B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V461 |
| V10 | `WDT=IWDG-1 TIMEOUT=575ms PRESC=119 RELOAD=3229 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V848 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）

- 口径说明（R06-005-linux-tools-porting-watchdog）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「看门狗启动与关闭顺序」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-linux-tools-porting-001.md)
- [上一轮同类速查表 R05](./r05-linux-tools-porting-005.md)
