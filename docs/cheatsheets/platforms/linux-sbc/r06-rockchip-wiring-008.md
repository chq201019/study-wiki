---
title: "RK3568 模块接线速查表：perf/ftrace 调度追踪（RK3568 EVB · R06-008）"
description: "RK3568 模块接线速查表：perf/ftrace 调度追踪；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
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
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568 模块接线速查表：perf/ftrace 调度追踪（RK3568 EVB · R06-008）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-rockchip-wiring-rtos

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R06-008-rockchip-wiring-rtos）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-008-rockchip-wiring-rtos）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-008-rockchip-wiring-rtos）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-008-rockchip-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：perf/ftrace 调度追踪（本页 R06-008-rockchip-wiring-rtos）
- 能力口径：RK3568 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-008-rockchip-wiring-rtos）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R06-008-rockchip-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-008-rockchip-wiring-rtos）
- 本页编号：R06-008-rockchip-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜perf/ftrace 调度追踪**：RK3568（适用 RK3568 EVB）采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「perf/ftrace 调度追踪」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-008-rockchip-wiring-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3568 TRM 与页首为准（本表 R06-008-rockchip-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 查验）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；RK3568 为四核 A55；GPIO 编号 bank×32+port×8+pin，pinctrl/pwm-rockchip/dw_wdt 按板级 DT 查验； 本篇焦点资源 `GPIO3_A0–GPIO3_D7（bank3）` 与 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 用于「perf/ftrace 调度追踪」的最小复验；RK3568 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-008-rockchip-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜perf/ftrace 调度追踪**：GPIO3_A0–GPIO3_D7（bank3）；GPIO4_A0–GPIO4_D7（bank4，按封装可用）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-008-rockchip-wiring-rtos）。
4. **控制器/寄存器/接口设置顺序｜perf/ftrace 调度追踪**：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3568 TRM 与 SDK 头文件查验（本表 R06-008-rockchip-wiring-rtos）。
5. **API/命令与工具链调用｜perf/ftrace 调度追踪**：pthread_create() + pthread_setschedparam()；sched_setscheduler()；代表性命令 `cat /sys/class/gpio/gpiochip0/label`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-008-rockchip-wiring-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）、timerfd_create() / timerfd_settime() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-rockchip-wiring-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-008-rockchip-wiring-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-parent = &lt;&gpioX>; interrupts …；时钟树与定时源（时钟）：时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/…；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 wr…；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-008-rockchip-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-008-rockchip-wiring-rtos）。
9. **错误码与现场定位｜perf/ftrace 调度追踪**：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）` 和 `dmesg / grep -i pinctrl` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-rockchip-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：RK3568（四核 Cortex-A55） 的 Linux 实时性取决于内核抢占设定（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 与 timerfd_create() / timerfd_settime()（本表 R06-008-rockchip-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3568 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-008-rockchip-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-008-rockchip-wiring-rtos；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A 等板级 Device Tree 与引脚图，并对照 Rockchip RK3568 TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-008-rockchip-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 调试探针/共地接线：GPIO3_A0–GPIO3_D7（bank3） | RK3568（四核 Cortex-A55） 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 核对）；RK3568（四核 Cortex-A55） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先断电量线再上电；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；适配 RK3568 EVB 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 中断按键/GPIO 测试点：GPIO4_A0–GPIO4_D7（bank4，按封装可用） | 实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 先断电量线再上电；mlockall 失败（RLIMIT_MEMLOCK 太小）；适配 RK3568 EVB 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 逻辑分析仪/示波器探头：板级 40-pin 排针（按各板引脚图） | RK3568 为四核 A55；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 先断电量线再上电；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；适配 RK3568 EVB 电平与调试接口 |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 供电/去耦/电平转换：I2C 引脚（i2cX_SDA/SCL 复用） | GPIO 编号 bank×32+port×8+pin，pinctrl/pwm-rockchip/dw_wdt 按板级 DT 核对；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 先断电量线再上电；RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；适配 RK3568 EVB 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 看门狗/复位/心跳监测接线：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | RK3568（四核 Cortex-A55） 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 核对）；RK3568（四核 Cortex-A55） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先断电量线再上电；gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失）；适配 RK3568 EVB 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-008 · RK3568 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: RK3568 EVB | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: perf/ftrace 调度追踪 | 命令/接口名按实机替换，先读 --help/manual
set -u
dmesg | grep -i pinctrl
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
echo 'verify R06-008 rtos rockchip done'
```

## 使用与核验建议

阅读本表后可按 RK3568 EVB 的「perf/ftrace 调度追踪」排查清单查验 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 与 timerfd_create() / timerfd_settime()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-008-rockchip-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-rockchip-wiring-rtos）。

## 易错点与边界条件

- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本篇 R06-008-rockchip-wiring-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-008-rockchip-wiring-rtos 观察项）。
- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本表 R06-008-rockchip-wiring-rtos 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-008-rockchip-wiring-rtos）。
- 版本边界：R06-008-rockchip-wiring-rtos 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-rockchip-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-rockchip-wiring-rtos 迁移前先核对「perf/ftrace 调度追踪」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 与 timerfd_create() / timerfd_settime()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（RK3568 EVB）：围绕「perf/ftrace 调度追踪」在 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 上搭建最小复验，记录 `cat /sys/power/state` 的输出，并复核 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 的读回值（R06-008-rockchip-wiring-rtos）。
- 任务 B：以 timerfd_create() / timerfd_settime() 作交叉查验，对照 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 与 `UART 引脚（uartX_TX/RX 复用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-rockchip-wiring-rtos）。
- 任务 C：构造「pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本篇定位步骤排查并用 `taskset --version` 复验，保留修改前后寄存器/日志/波形截图（R06-008-rockchip-wiring-rtos）。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本表 R06-008-rockchip-wiring-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | RK3568 | RK3568 EVB
# 主题: perf/ftrace 调度追踪 | 域: RTOS 内核与并发 | 焦点: cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40
dmesg / grep -iE 'dw_wdt/rockchip/pwm'
gpiodetect
gpioinfo
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / GPIO3_A0–GPIO3_D7（bank3） 的复用、电平、调试口与时钟约束 | R06-008-P821 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 15 ms；超时示例 1630 ms | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；示例位域 0x13，按 Rockchip RK3568 TRM 读回 | R06-008-R815 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 819 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T245 |
| 保护/恢复与错误项 | 错误示例：mlockall 失败（RLIMIT_MEMLOCK 太小）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E162 |
| 复核命令与证据 | `cat /proc/cmdline` | RK3568 EVB；保留日志/波形/寄存器读回与版本 | R06-008-C132 |

- 本页核对顺序：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） → 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED → mlockall 失败（RLIMIT_MEMLOCK 太小） → `cat /proc/cmdline`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-rockchip-wiring-rtos）。
- 本页唯一编号：R06-008-rockchip-wiring-rtos-1115；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO3_A0–GPIO3_D7（bank3）（本页 R06-008-rockchip-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | UART 引脚（uartX_TX/RX 复用） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiodetect` | R06-008-rockchip-wiring-rtos-S1-5930 |
| 快照 2（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioinfo` | R06-008-rockchip-wiring-rtos-S2-8152 |
| 快照 3（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `gpioget -c gpiochip0 42` | R06-008-rockchip-wiring-rtos-S3-8408 |
| 快照 4（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `gpioset -c gpiochip0 42=1` | R06-008-rockchip-wiring-rtos-S4-1951 |
| 快照 5（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiomon -c gpiochip0 42` | R06-008-rockchip-wiring-rtos-S5-7425 |
| 快照 6（RTOS 内核与并发） | GPIO0_A0–GPIO0_D7（bank0） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-008-rockchip-wiring-rtos-S6-6702 |
| 快照 7（RTOS 内核与并发） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-008-rockchip-wiring-rtos-S7-5250 |
| 快照 8（RTOS 内核与并发） | GPIO2_A0–GPIO2_D7（bank2） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `ls /sys/class/pwm/` | R06-008-rockchip-wiring-rtos-S8-4060 |
| 快照 9（RTOS 内核与并发） | GPIO3_A0–GPIO3_D7（bank3） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-008-rockchip-wiring-rtos-S9-0120 |
| 快照 10（RTOS 内核与并发） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `cat /sys/class/gpio/gpiochip0/label` | R06-008-rockchip-wiring-rtos-S10-4809 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-258 PRIO=19 STACK=601 QUEUE=16 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V123 |
| V2 | `TASK=ctrl-938 PRIO=18 STACK=928 QUEUE=30 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V984 |
| V3 | `TASK=ctrl-557 PRIO=5 STACK=3442 QUEUE=18 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V354 |
| V4 | `TASK=ctrl-684 PRIO=19 STACK=3618 QUEUE=10 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V346 |
| V5 | `TASK=ctrl-818 PRIO=7 STACK=3780 QUEUE=14 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V664 |
| V6 | `TASK=ctrl-206 PRIO=9 STACK=2200 QUEUE=26 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V489 |
| V7 | `TASK=ctrl-888 PRIO=13 STACK=2404 QUEUE=10 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V519 |
| V8 | `TASK=ctrl-952 PRIO=5 STACK=1544 QUEUE=14 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V810 |
| V9 | `TASK=ctrl-544 PRIO=9 STACK=1136 QUEUE=29 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V934 |
| V10 | `TASK=ctrl-888 PRIO=13 STACK=2899 QUEUE=29 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V463 |

## 来源与口径

- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R06-008-rockchip-wiring-rtos）：适用 RK3568 EVB，主题「perf/ftrace 调度追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-rockchip-wiring-009.md)
- [上一轮同类速查表 R05](./r05-rockchip-wiring-008.md)
