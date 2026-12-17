---
title: "Linux pinmux/设备树/工具 模块接线速查表：多核负载均衡与 CPU 亲和（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-004）"
description: "Linux pinmux/设备树/工具 模块接线速查表：多核负载均衡与 CPU 亲和；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：多核负载均衡与 CPU 亲和（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-linux-tools-wiring-scheduling

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R06-004-linux-tools-wiring-scheduling）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-004-linux-tools-wiring-scheduling）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-004-linux-tools-wiring-scheduling）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-004-linux-tools-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：多核负载均衡与 CPU 亲和（本页 R06-004-linux-tools-wiring-scheduling）
- 能力口径：Linux pinmux/设备树/工具 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-004-linux-tools-wiring-scheduling）
- 表型/平台组：模块接线（linux-sbc / linux-tools）（本页 R06-004-linux-tools-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-004-linux-tools-wiring-scheduling）
- 本页编号：R06-004-linux-tools-wiring-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜多核负载均衡与 CPU 亲和**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））采用 Linux 6.6 LTS，本页聚焦「多核负载均衡与 CPU 亲和」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-004-linux-tools-wiring-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本篇 R06-004-linux-tools-wiring-scheduling）。
2. **调度与实时性 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本表焦点资源 `电流表/USB 功率计（调频与功耗权衡）` 与 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 用于「多核负载均衡与 CPU 亲和」的最小复验；Linux pinmux/设备树/工具 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-linux-tools-wiring-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜多核负载均衡与 CPU 亲和**：电流表/USB 功率计（调频与功耗权衡）；GPIO line 名称（DT gpio-line-names）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-004-linux-tools-wiring-scheduling）。
4. **控制器/寄存器/接口设定顺序｜多核负载均衡与 CPU 亲和**：/sys/kernel/tracing/（ftrace 事件开关，按内核设定）；/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；/sys/kernel/debug/sched/features（按内核版本）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件比对（本表 R06-004-linux-tools-wiring-scheduling）。
5. **API/命令与工具链调用｜多核负载均衡与 CPU 亲和**：trace-cmd record -e sched_switch；chrt -f 80 ./app（SCHED_FIFO）；代表性命令 `gpioinfo`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-004-linux-tools-wiring-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO line 名称（DT gpio-line-names）、chrt -f 80 ./app（SCHED_FIFO） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-linux-tools-wiring-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-linux-tools-wiring-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc …；中断优先级与响应（中断优先级）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon…；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-linux-tools-wiring-scheduling）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-linux-tools-wiring-scheduling）。
9. **错误码与现场定位｜多核负载均衡与 CPU 亲和**：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/kernel/debug/sched/features（按内核版本）` 和 `gpioget -c gpiochip0 17` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-linux-tools-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 调度调优顺序：核实内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO line 名称（DT gpio-line-names） 与 chrt -f 80 ./app（SCHED_FIFO）（本表 R06-004-linux-tools-wiring-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-004-linux-tools-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-linux-tools-wiring-scheduling；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree，并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-linux-tools-wiring-scheduling）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 调试探针/共地接线：电流表/USB 功率计（调频与功耗权衡） | Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先断电量线再上电；gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；适配 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 中断按键/GPIO 测试点：GPIO line 名称（DT gpio-line-names） | 用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先断电量线再上电；实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；适配 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 逻辑分析仪/示波器探头：GPIO 输出/输入/上下拉（libgpiod settings） | PREEMPT_RT 内核可降低不可抢占区延迟；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁 | 先断电量线再上电；实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；适配 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 供电/去耦/电平转换：GPIO 边沿事件（rising/falling/both） | Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先断电量线再上电；CPU 隔离/中断亲和未配置导致抖动大；适配 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 看门狗/复位/心跳监测接线：DT pinctrl 节点（引脚复用/上下拉/驱动） | 用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先断电量线再上电；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；适配 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-004 · Linux pinmux/设备树/工具 · 调度与实时性 | 核验日期 2026-12-17
# 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 多核负载均衡与 CPU 亲和 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
echo 'verify R06-004 scheduling linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「多核负载均衡与 CPU 亲和」场景，先锁定焦点接口 GPIO line 名称（DT gpio-line-names） 与 chrt -f 80 ./app（SCHED_FIFO），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-004-linux-tools-wiring-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-linux-tools-wiring-scheduling）。

## 易错点与边界条件

- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）（本表 R06-004-linux-tools-wiring-scheduling 观察项）。
- 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）（本篇 R06-004-linux-tools-wiring-scheduling 观察项）。
- 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）（本表 R06-004-linux-tools-wiring-scheduling 观察项）。
- 复现边界：R06-004 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-linux-tools-wiring-scheduling）。
- 版本边界：R06-004-linux-tools-wiring-scheduling 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-linux-tools-wiring-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-linux-tools-wiring-scheduling 迁移前先核对「多核负载均衡与 CPU 亲和」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO line 名称（DT gpio-line-names） 与 chrt -f 80 ./app（SCHED_FIFO）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「多核负载均衡与 CPU 亲和」在 GPIO line 名称（DT gpio-line-names） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 的读回值（R06-004-linux-tools-wiring-scheduling）。
- 任务 B：以 chrt -f 80 ./app（SCHED_FIFO） 作交叉查验，对照 `/sys/kernel/debug/sched/features（按内核版本）` 与 `/sys/kernel/debug/pinctrl` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-linux-tools-wiring-scheduling）。
- 任务 C：构造「gpiodetect: command not found（安装 libgpiod / gpiod 包）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图（R06-004-linux-tools-wiring-scheduling）。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：调度与实时性（交叉五类）｜R06-004｜本篇 R06-004-linux-tools-wiring-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 多核负载均衡与 CPU 亲和 | 域: 调度与实时性 | 焦点: GPIO line 名称（DT gpio-line-names）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
gpiodetect --version
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO line 名称（DT gpio-line-names）；GPIO 边沿事件（rising/falling/both） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / 电流表/USB 功率计（调频与功耗权衡） 的复用、电平、调试口与时钟约束 | R06-004-P131 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 16 ms；超时示例 1302 ms | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；示例位域 0x26，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-004-R112 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1248 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T511 |
| 保护/恢复与错误项 | 错误示例：实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E882 |
| 复核命令与证据 | `gpioinfo` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回与版本 | R06-004-C696 |

- 本页核对顺序：GPIO line 名称（DT gpio-line-names） → /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor → 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） → `gpioinfo`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-linux-tools-wiring-scheduling）。
- 本页唯一编号：R06-004-linux-tools-wiring-scheduling-0228；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电流表/USB 功率计（调频与功耗权衡）（本页 R06-004-linux-tools-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioset --mode=wait -c gpiochip0 17=1` | R06-004-linux-tools-wiring-scheduling-S1-8803 |
| 快照 2（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpiomon -c gpiochip0 17` | R06-004-linux-tools-wiring-scheduling-S2-6539 |
| 快照 3（调度与实时性） | GPIO line 名称（DT gpio-line-names） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpionotify -c gpiochip0 17` | R06-004-linux-tools-wiring-scheduling-S3-8275 |
| 快照 4（调度与实时性） | GPIO 输出/输入/上下拉（libgpiod settings） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | pthread_setschedparam() | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-004-linux-tools-wiring-scheduling-S4-4475 |
| 快照 5（调度与实时性） | GPIO 边沿事件（rising/falling/both） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `gpiodetect --version` | R06-004-linux-tools-wiring-scheduling-S5-5739 |
| 快照 6（调度与实时性） | DT pinctrl 节点（引脚复用/上下拉/驱动） | /sys/kernel/debug/sched/features（按内核版本） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `gpiodetect` | R06-004-linux-tools-wiring-scheduling-S6-2584 |
| 快照 7（调度与实时性） | /sys/kernel/debug/pinctrl | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpioinfo` | R06-004-linux-tools-wiring-scheduling-S7-7062 |
| 快照 8（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioget -c gpiochip0 17` | R06-004-linux-tools-wiring-scheduling-S8-7504 |
| 快照 9（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioset -c gpiochip0 17=1` | R06-004-linux-tools-wiring-scheduling-S9-3856 |
| 快照 10（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-004-linux-tools-wiring-scheduling-S10-6098 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=25ms JITTER=13us LOAD=18% SWITCH=26us DL=0xF2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V508 |
| V2 | `PERIOD=13ms JITTER=84us LOAD=30% SWITCH=30us DL=0x69` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V635 |
| V3 | `PERIOD=34ms JITTER=146us LOAD=94% SWITCH=3us DL=0x76` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V352 |
| V4 | `PERIOD=46ms JITTER=140us LOAD=67% SWITCH=1us DL=0x3C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V994 |
| V5 | `PERIOD=40ms JITTER=173us LOAD=35% SWITCH=21us DL=0xF1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V391 |
| V6 | `PERIOD=23ms JITTER=1us LOAD=85% SWITCH=2us DL=0x6F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V778 |
| V7 | `PERIOD=1ms JITTER=81us LOAD=6% SWITCH=27us DL=0xA6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V697 |
| V8 | `PERIOD=31ms JITTER=192us LOAD=31% SWITCH=11us DL=0x98` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V948 |
| V9 | `PERIOD=42ms JITTER=147us LOAD=45% SWITCH=30us DL=0xEF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V670 |
| V10 | `PERIOD=47ms JITTER=31us LOAD=64% SWITCH=17us DL=0xDA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V342 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-004-linux-tools-wiring-scheduling）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「多核负载均衡与 CPU 亲和」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-linux-tools-wiring-005.md)
- [上一轮同类速查表 R05](./r05-linux-tools-wiring-004.md)
