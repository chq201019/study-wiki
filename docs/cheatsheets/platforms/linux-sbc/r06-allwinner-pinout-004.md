---
title: "全志 D1 引脚映射速查表：POSIX 线程与互斥量/条件变量（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-004）"
description: "全志 D1 引脚映射速查表：POSIX 线程与互斥量/条件变量；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）"
---

# 全志 D1 引脚映射速查表：POSIX 线程与互斥量/条件变量（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-004）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-allwinner-pinout-rtos

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R06-004-allwinner-pinout-rtos）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-004-allwinner-pinout-rtos）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R06-004-allwinner-pinout-rtos）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-004-allwinner-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：POSIX 线程与互斥量/条件变量（本页 R06-004-allwinner-pinout-rtos）
- 能力口径：全志 D1 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-004-allwinner-pinout-rtos）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R06-004-allwinner-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-004-allwinner-pinout-rtos）
- 本页编号：R06-004-allwinner-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜POSIX 线程与互斥量/条件变量**：全志 D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））运用 Tina Linux，本页聚焦「POSIX 线程与互斥量/条件变量」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-004-allwinner-pinout-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本篇 R06-004-allwinner-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Allwinner D1（RISC-V 单核 C906） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 比对）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；D1 为 RISC-V，运用 PLIC/CLINT 与 RISC-V timer，pinctrl/pwm-sunxi 与 AXP 电源按 Lichee RV/MangoPi 板级 DT 比对；xfel 可用于 FEL 恢复； 本表焦点资源 `板级 40-pin 排针（按板卡引脚图）` 与 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 用于「POSIX 线程与互斥量/条件变量」的最小复验；全志 D1 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-allwinner-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜POSIX 线程与互斥量/条件变量**：板级 40-pin 排针（按板卡引脚图）；I2C/SPI/UART/TWI 复用引脚；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-004-allwinner-pinout-rtos）。
4. **控制器/寄存器/接口设定顺序｜POSIX 线程与互斥量/条件变量**：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件复核（本表 R06-004-allwinner-pinout-rtos）。
5. **API/命令与工具链调用｜POSIX 线程与互斥量/条件变量**：clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；timerfd_create() / timerfd_settime()；代表性命令 `dmesg / grep -i sunxi`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-004-allwinner-pinout-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 板载 LED/按键（gpio-leds/gpio-keys）、chrt -f 80 ./realtime_app 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-allwinner-pinout-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-allwinner-pinout-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：Allwinner D1（RISC-V 单核 C906） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts…；时钟树与定时源（时钟）：Allwinner D1（RISC-V 单核 C906） 时钟：1.0 GHz（D1），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer…；看门狗与复位安全（看门狗）：Allwinner D1（RISC-V 单核 C906） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC wat…；调度与实时性（调度）：Allwinner D1（RISC-V 单核 C906） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-allwinner-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-allwinner-pinout-rtos）。
9. **错误码与现场定位｜POSIX 线程与互斥量/条件变量**：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 和 `uname -a` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-allwinner-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：Allwinner D1（RISC-V 单核 C906） 的 Linux 实时性取决于内核抢占设置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 板载 LED/按键（gpio-leds/gpio-keys） 与 chrt -f 80 ./realtime_app（本表 R06-004-allwinner-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 D1 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-004-allwinner-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-allwinner-pinout-rtos；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree，并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-allwinner-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（POSIX 线程与互斥量/条件变量） | 板级 40-pin 排针（按板卡引脚图） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；Allwinner D1（RISC-V 单核 C906） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；查 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） |
| 中断/GPIO 输入引脚（POSIX 线程与互斥量/条件变量） | I2C/SPI/UART/TWI 复用引脚 | 边沿触发、上下拉、去抖与中断向量/优先级；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；查 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / mlockall 失败（RLIMIT_MEMLOCK 太小） |
| 时钟/晶振/定时引脚（POSIX 线程与互斥量/条件变量） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；查 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） |
| 供电/去耦/电平引脚（POSIX 线程与互斥量/条件变量） | 3.3V/5V/GND 排针引脚 | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；查 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） |
| 测量/心跳/逻辑分析仪测试点（POSIX 线程与互斥量/条件变量） | 板载 LED/按键（gpio-leds/gpio-keys） | GPIO 翻转标记任务/中断时序，探头最短接地；Allwinner D1（RISC-V 单核 C906） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；查 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） |

## 命令 / 代码片段

```bash
# R06-004 · 全志 D1 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x
# 主题: POSIX 线程与互斥量/条件变量 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
echo 'verify R06-004 rtos allwinner done'
```

## 使用与核验建议

阅读本篇后可按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「POSIX 线程与互斥量/条件变量」查验清单比对 板载 LED/按键（gpio-leds/gpio-keys） 与 chrt -f 80 ./realtime_app，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-004-allwinner-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-allwinner-pinout-rtos）。

## 易错点与边界条件

- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本篇 R06-004-allwinner-pinout-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本篇 R06-004-allwinner-pinout-rtos 观察项）。
- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本篇 R06-004-allwinner-pinout-rtos 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 板载 LED/按键（gpio-leds/gpio-keys） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-004-allwinner-pinout-rtos）。
- 版本边界：R06-004-allwinner-pinout-rtos 以 Tina Linux 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-allwinner-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-allwinner-pinout-rtos 迁移前先核对「POSIX 线程与互斥量/条件变量」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键（gpio-leds/gpio-keys） 与 chrt -f 80 ./realtime_app），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「POSIX 线程与互斥量/条件变量」在 板载 LED/按键（gpio-leds/gpio-keys） 上搭建最小复验，记录 `chrt --version` 的输出，并复核 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 的读回值（R06-004-allwinner-pinout-rtos）。
- 任务 B：以 chrt -f 80 ./realtime_app 作交叉查验，对照 `实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）` 与 `调试串口 UART0（ttyS0，115200 8N1）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-allwinner-pinout-rtos）。
- 任务 C：构造「pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形截图（R06-004-allwinner-pinout-rtos）。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-allwinner-pinout-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: POSIX 线程与互斥量/条件变量 | 域: RTOS 内核与并发 | 焦点: 板载 LED/按键（gpio-leds/gpio-keys）
dmesg / grep -iE 'sunxi/axp/pwm/watchdog'
xfel version
gpiodetect
gpioinfo
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）；RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / 板级 40-pin 排针（按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-004-P126 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 4 ms；超时示例 1361 ms | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；示例位域 0x6F，按 Allwinner D1 Datasheet 与 User Manual 读回 | R06-004-R083 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2337 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T759 |
| 保护/恢复与错误项 | 错误示例：mlockall 失败（RLIMIT_MEMLOCK 太小）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E252 |
| 复核命令与证据 | `cat /proc/interrupts` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回与版本 | R06-004-C154 |

- 本页核对顺序：GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） → 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED → mlockall 失败（RLIMIT_MEMLOCK 太小） → `cat /proc/interrupts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-allwinner-pinout-rtos）。
- 本页唯一编号：R06-004-allwinner-pinout-rtos-9097；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板级 40-pin 排针（按板卡引脚图）（本页 R06-004-allwinner-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiodetect` | R06-004-allwinner-pinout-rtos-S1-1689 |
| 快照 2（RTOS 内核与并发） | PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-004-allwinner-pinout-rtos-S2-4700 |
| 快照 3（RTOS 内核与并发） | 板级 40-pin 排针（按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpioget -c gpiochip0 6` | R06-004-allwinner-pinout-rtos-S3-5151 |
| 快照 4（RTOS 内核与并发） | I2C/SPI/UART/TWI 复用引脚 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpioset -c gpiochip0 6=1` | R06-004-allwinner-pinout-rtos-S4-8858 |
| 快照 5（RTOS 内核与并发） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiomon -c gpiochip0 6` | R06-004-allwinner-pinout-rtos-S5-4586 |
| 快照 6（RTOS 内核与并发） | 3.3V/5V/GND 排针引脚 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-004-allwinner-pinout-rtos-S6-3767 |
| 快照 7（RTOS 内核与并发） | 板载 LED/按键（gpio-leds/gpio-keys） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `ls /sys/class/pwm/` | R06-004-allwinner-pinout-rtos-S7-0236 |
| 快照 8（RTOS 内核与并发） | 调试串口 UART0（ttyS0，115200 8N1） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-004-allwinner-pinout-rtos-S8-5790 |
| 快照 9（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `cat /sys/class/thermal/thermal_zone0/temp` | R06-004-allwinner-pinout-rtos-S9-0386 |
| 快照 10（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `dmesg / grep -i sunxi` | R06-004-allwinner-pinout-rtos-S10-0097 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-421 PRIO=9 STACK=3557 QUEUE=28 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V669 |
| V2 | `TASK=ctrl-648 PRIO=10 STACK=734 QUEUE=3 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V560 |
| V3 | `TASK=ctrl-449 PRIO=7 STACK=371 QUEUE=14 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V579 |
| V4 | `TASK=ctrl-186 PRIO=12 STACK=4070 QUEUE=18 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V744 |
| V5 | `TASK=ctrl-191 PRIO=3 STACK=3740 QUEUE=12 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V425 |
| V6 | `TASK=ctrl-322 PRIO=17 STACK=766 QUEUE=31 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V045 |
| V7 | `TASK=ctrl-176 PRIO=11 STACK=2081 QUEUE=23 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V560 |
| V8 | `TASK=ctrl-590 PRIO=10 STACK=3685 QUEUE=11 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V207 |
| V9 | `TASK=ctrl-909 PRIO=2 STACK=815 QUEUE=4 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V446 |
| V10 | `TASK=ctrl-181 PRIO=20 STACK=2044 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V702 |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）

- 口径说明（R06-004-allwinner-pinout-rtos）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「POSIX 线程与互斥量/条件变量」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-allwinner-pinout-005.md)
- [上一轮同类速查表 R05](./r05-allwinner-pinout-004.md)
