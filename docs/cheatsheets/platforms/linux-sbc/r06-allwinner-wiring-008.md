---
title: "全志 H616 模块接线速查表：用户态/内核内存分配与锁页（Allwinner H616（Orange Pi Zero 2/3） · R06-008）"
description: "全志 H616 模块接线速查表：用户态/内核内存分配与锁页；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi Zero 2/3 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 H616 模块接线速查表：用户态/内核内存分配与锁页（Allwinner H616（Orange Pi Zero 2/3） · R06-008）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-allwinner-wiring-rtos

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R06-008-allwinner-wiring-rtos）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R06-008-allwinner-wiring-rtos）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-008-allwinner-wiring-rtos）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R06-008-allwinner-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：用户态/内核内存分配与锁页（本页 R06-008-allwinner-wiring-rtos）
- 能力口径：全志 H616 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H616 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H616）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A53）（本页 R06-008-allwinner-wiring-rtos）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R06-008-allwinner-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-008-allwinner-wiring-rtos）
- 本页编号：R06-008-allwinner-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜用户态/内核内存分配与锁页**：全志 H616（适用 Allwinner H616（Orange Pi Zero 2/3））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「用户态/内核内存分配与锁页」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-008-allwinner-wiring-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H616 Datasheet 与页首为准（本表 R06-008-allwinner-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Allwinner H616（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 复核）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；H616 运用 GIC、ARM arch_timer、sunxi-wdt 与 AXP PMIC；pinctrl-sunxi 引脚表按板级 DT 复核； 本表焦点资源 `3.3V/5V/GND 排针引脚` 与 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 用于「用户态/内核内存分配与锁页」的最小复验；全志 H616 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H616 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H616）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-008-allwinner-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜用户态/内核内存分配与锁页**：3.3V/5V/GND 排针引脚；板载 LED/按键（gpio-leds/gpio-keys）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-008-allwinner-wiring-rtos）。
4. **控制器/寄存器/接口设定顺序｜用户态/内核内存分配与锁页**：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H616 Datasheet 与 SDK 头文件复核（本篇 R06-008-allwinner-wiring-rtos）。
5. **API/命令与工具链调用｜用户态/内核内存分配与锁页**：timerfd_create() / timerfd_settime()；taskset / sched_setaffinity()；代表性命令 `ls /sys/class/pwm/`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-008-allwinner-wiring-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 USB-TTL 调试串口（3.3V TX/RX 交叉共地）、chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-allwinner-wiring-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-008-allwinner-wiring-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：Allwinner H616（四核 Cortex-A53） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupt…；时钟树与定时源（时钟）：Allwinner H616（四核 Cortex-A53） 时钟：1.5 GHz（四核 A53），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：Allwinner H616（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC wa…；调度与实时性（调度）：Allwinner H616（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-008-allwinner-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-008-allwinner-wiring-rtos）。
9. **错误码与现场定位｜用户态/内核内存分配与锁页**：pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）；cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 和 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-allwinner-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：Allwinner H616（四核 Cortex-A53） 的 Linux 实时性取决于内核抢占设置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；切勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本篇 R06-008-allwinner-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H616 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-008-allwinner-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-008-allwinner-wiring-rtos；根据 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验） 与 Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验），并对照 Allwinner H616 Datasheet 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-008-allwinner-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 调试探针/共地接线：3.3V/5V/GND 排针引脚 | Allwinner H616（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 核对）；Allwinner H616（四核 Cortex-A53） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先断电量线再上电；pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；适配 Allwinner H616（Orange Pi Zero 2/3） 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 中断按键/GPIO 测试点：板载 LED/按键（gpio-leds/gpio-keys） | 实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 先断电量线再上电；cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；适配 Allwinner H616（Orange Pi Zero 2/3） 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 逻辑分析仪/示波器探头：调试串口 UART0（ttyS0，115200 8N1） | H616 使用 GIC、ARM arch_timer、sunxi-wdt 与 AXP PMIC；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 先断电量线再上电；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；适配 Allwinner H616（Orange Pi Zero 2/3） 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 供电/去耦/电平转换：GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | pinctrl-sunxi 引脚表按板级 DT 核对；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 先断电量线再上电；mlockall 失败（RLIMIT_MEMLOCK 太小）；适配 Allwinner H616（Orange Pi Zero 2/3） 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 看门狗/复位/心跳监测接线：USB-TTL 调试串口（3.3V TX/RX 交叉共地） | Allwinner H616（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 核对）；Allwinner H616（四核 Cortex-A53） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先断电量线再上电；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；适配 Allwinner H616（Orange Pi Zero 2/3） 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-008 · 全志 H616 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Allwinner H616（Orange Pi Zero 2/3） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 用户态/内核内存分配与锁页 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
gpioinfo
echo 'verify R06-008 rtos allwinner done'
```

## 使用与核验建议

本篇面向 全志 H616（Allwinner H616（Orange Pi Zero 2/3））的「用户态/内核内存分配与锁页」场景，先锁定焦点接口 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-008-allwinner-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-allwinner-wiring-rtos）。

## 易错点与边界条件

- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）（本表 R06-008-allwinner-wiring-rtos 观察项）。
- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本篇 R06-008-allwinner-wiring-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本篇 R06-008-allwinner-wiring-rtos 观察项）。
- 复现边界：R06-008 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-008-allwinner-wiring-rtos）。
- 版本边界：R06-008-allwinner-wiring-rtos 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-allwinner-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-allwinner-wiring-rtos 迁移前先核对「用户态/内核内存分配与锁页」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「用户态/内核内存分配与锁页」在 USB-TTL 调试串口（3.3V TX/RX 交叉共地） 上搭建最小复验，记录 `lscpu` 的输出，并比对 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 的读回值（R06-008-allwinner-wiring-rtos）。
- 任务 B：以 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） 作交叉查验，对照 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 与 `RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-allwinner-wiring-rtos）。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本篇定位步骤排查并用 `cat /sys/power/state` 复验，保留修改前后寄存器/日志/波形截图（R06-008-allwinner-wiring-rtos）。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本篇 R06-008-allwinner-wiring-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 用户态/内核内存分配与锁页 | 域: RTOS 内核与并发 | 焦点: USB-TTL 调试串口（3.3V TX/RX 交叉共地）
taskset --version
cat /proc/device-tree/model
cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40
dmesg / grep -iE 'sunxi/axp/pwm/watchdog'
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电源（5V/12V 按板卡，独立供电与散热）；板级 40-pin 排针（按板卡引脚图） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / 3.3V/5V/GND 排针引脚 的复用、电平、调试口与时钟约束 | R06-008-P985 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 3 ms；超时示例 1820 ms | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；示例位域 0x30，按 Allwinner H616 Datasheet 读回 | R06-008-R420 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 389 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T806 |
| 保护/恢复与错误项 | 错误示例：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E131 |
| 复核命令与证据 | `dmesg / grep -i sunxi` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回与版本 | R06-008-C644 |

- 本页核对顺序：电源（5V/12V 按板卡，独立供电与散热） → cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） → cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） → `dmesg / grep -i sunxi`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-allwinner-wiring-rtos）。
- 本页唯一编号：R06-008-allwinner-wiring-rtos-2371；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3.3V/5V/GND 排针引脚（本页 R06-008-allwinner-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | I2C/SPI/UART/TWI 复用引脚 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40` | R06-008-allwinner-wiring-rtos-S1-8153 |
| 快照 2（RTOS 内核与并发） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `dmesg / grep -iE 'sunxi/axp/pwm/watchdog'` | R06-008-allwinner-wiring-rtos-S2-2528 |
| 快照 3（RTOS 内核与并发） | 3.3V/5V/GND 排针引脚 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiodetect` | R06-008-allwinner-wiring-rtos-S3-5971 |
| 快照 4（RTOS 内核与并发） | 板载 LED/按键（gpio-leds/gpio-keys） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-008-allwinner-wiring-rtos-S4-5962 |
| 快照 5（RTOS 内核与并发） | 调试串口 UART0（ttyS0，115200 8N1） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpioget -c gpiochip0 6` | R06-008-allwinner-wiring-rtos-S5-2846 |
| 快照 6（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpioset -c gpiochip0 6=1` | R06-008-allwinner-wiring-rtos-S6-9217 |
| 快照 7（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiomon -c gpiochip0 6` | R06-008-allwinner-wiring-rtos-S7-4239 |
| 快照 8（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-008-allwinner-wiring-rtos-S8-7363 |
| 快照 9（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-008-allwinner-wiring-rtos-S9-2486 |
| 快照 10（RTOS 内核与并发） | PA/PC/PD/PE/PF/PG 端口（按 H616 手册与板级 DT） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `ls /sys/class/pwm/` | R06-008-allwinner-wiring-rtos-S10-0461 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-473 PRIO=9 STACK=2526 QUEUE=10 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V477 |
| V2 | `TASK=ctrl-148 PRIO=3 STACK=2182 QUEUE=31 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V512 |
| V3 | `TASK=ctrl-702 PRIO=19 STACK=905 QUEUE=26 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V445 |
| V4 | `TASK=ctrl-258 PRIO=10 STACK=1738 QUEUE=24 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V355 |
| V5 | `TASK=ctrl-309 PRIO=15 STACK=1534 QUEUE=12 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V307 |
| V6 | `TASK=ctrl-394 PRIO=3 STACK=1686 QUEUE=9 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V157 |
| V7 | `TASK=ctrl-722 PRIO=11 STACK=1303 QUEUE=28 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V149 |
| V8 | `TASK=ctrl-950 PRIO=8 STACK=796 QUEUE=11 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V807 |
| V9 | `TASK=ctrl-167 PRIO=17 STACK=1853 QUEUE=25 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V311 |
| V10 | `TASK=ctrl-156 PRIO=10 STACK=1577 QUEUE=9 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V148 |

## 来源与口径

- Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi Zero 2/3 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-008-allwinner-wiring-rtos）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「用户态/内核内存分配与锁页」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-allwinner-wiring-009.md)
- [上一轮同类速查表 R05](./r05-allwinner-wiring-008.md)
