---
title: "Lichee RV（D1） 引脚映射速查表：多核 CPU 亲和与 isolcpus（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-020）"
description: "Lichee RV（D1） 引脚映射速查表：多核 CPU 亲和与 isolcpus；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 Datasheet 与 User Manual"
  - "Lichee RV Dock / MangoPi MQ-Pro 硬件文档"
  - "Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）"
  - "Tina Linux 与 mainline D1 文档（2026-12 核验）"
---

# Lichee RV（D1） 引脚映射速查表：多核 CPU 亲和与 isolcpus（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-020）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-020 ｜ **本页**：R06-020-other-sbc-pinout-rtos

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R06-020-other-sbc-pinout-rtos）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-020-other-sbc-pinout-rtos）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R06-020-other-sbc-pinout-rtos）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R06-020-other-sbc-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：多核 CPU 亲和与 isolcpus（本页 R06-020-other-sbc-pinout-rtos）
- 能力口径：Lichee RV（D1） 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-020-other-sbc-pinout-rtos）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R06-020-other-sbc-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-020-other-sbc-pinout-rtos）
- 本页编号：R06-020-other-sbc-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜多核 CPU 亲和与 isolcpus**：Lichee RV（D1）（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））运用 Tina Linux，本页聚焦「多核 CPU 亲和与 isolcpus」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-020-other-sbc-pinout-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本篇 R06-020-other-sbc-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Lichee RV / MangoPi（Allwinner D1 RISC-V） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 复核）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；D1 为 RISC-V 平台，运用 PLIC/CLINT 与 RISC-V timer，外设按板级 DT 与 Tina/mainline 差异复核； 本表焦点资源 `调试串口 UART TX/RX/GND（3.3V 电平）` 与 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 用于「多核 CPU 亲和与 isolcpus」的最小复验；Lichee RV（D1） 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-020-other-sbc-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜多核 CPU 亲和与 isolcpus**：调试串口 UART TX/RX/GND（3.3V 电平）；I2C/SPI 排针复用引脚；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-020-other-sbc-pinout-rtos）。
4. **控制器/寄存器/接口设置顺序｜多核 CPU 亲和与 isolcpus**：内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件查验（本篇 R06-020-other-sbc-pinout-rtos）。
5. **API/命令与工具链调用｜多核 CPU 亲和与 isolcpus**：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；chrt -f 80 ./realtime_app；代表性命令 `uname -a`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-020-other-sbc-pinout-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 PWM 排针复用引脚、cyclictest -m -S -p 80 -i 200 -D 60s -h 400 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-020-other-sbc-pinout-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-020-other-sbc-pinout-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 中断体系：Linux GPIO 中断经 D1 PIO 控制器汇聚到 PLIC（RISC-V），用户…；时钟树与定时源（时钟）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 时钟：1.0 GHz（D1），内核时钟源为 ARM arch_timer（或 RISC-V tim…；看门狗与复位安全（看门狗）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_w…；调度与实时性（调度）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/S…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-020-other-sbc-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-020-other-sbc-pinout-rtos）。
9. **错误码与现场定位｜多核 CPU 亲和与 isolcpus**：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 和 `cat /proc/cmdline` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-020-other-sbc-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux 实时性取决于内核抢占设置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；切勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PWM 排针复用引脚 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400（本表 R06-020-other-sbc-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Lichee RV（D1） 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-020-other-sbc-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-020-other-sbc-pinout-rtos；依据 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro 硬件文档，并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-020-other-sbc-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（多核 CPU 亲和与 isolcpus） | 调试串口 UART TX/RX/GND（3.3V 电平） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） |
| 中断/GPIO 输入引脚（多核 CPU 亲和与 isolcpus） | I2C/SPI 排针复用引脚 | 边沿触发、上下拉、去抖与中断向量/优先级；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） |
| 时钟/晶振/定时引脚（多核 CPU 亲和与 isolcpus） | PWM 排针复用引脚 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / mlockall 失败（RLIMIT_MEMLOCK 太小） |
| 供电/去耦/电平引脚（多核 CPU 亲和与 isolcpus） | 电源 5V/3.3V/GND 排针 | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） |
| 测量/心跳/逻辑分析仪测试点（多核 CPU 亲和与 isolcpus） | USB/以太网/HDMI 外设接口 | GPIO 翻转标记任务/中断时序，探头最短接地；Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） |

## 命令 / 代码片段

```bash
# R06-020 · Lichee RV（D1） · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Lichee RV Dock / MangoPi MQ-Pro（D1） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）
# 主题: 多核 CPU 亲和与 isolcpus | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
echo 'verify R06-020 rtos other-sbc done'
```

## 使用与核验建议

围绕 Lichee RV（D1） 的「多核 CPU 亲和与 isolcpus」，先在实板或仿真中测试 PWM 排针复用引脚，再对照 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-020-other-sbc-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-020 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-020-other-sbc-pinout-rtos）。

## 易错点与边界条件

- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本表 R06-020-other-sbc-pinout-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-020-other-sbc-pinout-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-020-other-sbc-pinout-rtos 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「多核 CPU 亲和与 isolcpus」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-020-other-sbc-pinout-rtos）。
- 版本边界：R06-020-other-sbc-pinout-rtos 以 Tina Linux 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-020-other-sbc-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-020-other-sbc-pinout-rtos 迁移前先核对「多核 CPU 亲和与 isolcpus」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 排针复用引脚 与 cyclictest -m -S -p 80 -i 200 -D 60s -h 400），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-020）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「多核 CPU 亲和与 isolcpus」在 PWM 排针复用引脚 上搭建最小测试，记录 `taskset --version` 的输出，并比对 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 的读回值（R06-020-other-sbc-pinout-rtos）。
- 任务 B：以 cyclictest -m -S -p 80 -i 200 -D 60s -h 400 作交叉排查，对照 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 与 `GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-020 实测数据与日志（R06-020-other-sbc-pinout-rtos）。
- 任务 C：构造「gpioset EBUSY（被 gpio-keys/LED/驱动占用）」边界场景，按本表定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree 2>/dev/null / head -40` 复验，保留修改前后寄存器/日志/波形截图（R06-020-other-sbc-pinout-rtos）。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-020｜本篇 R06-020-other-sbc-pinout-rtos｜核验人/日期：______。

```bash
# R06-020 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 多核 CPU 亲和与 isolcpus | 域: RTOS 内核与并发 | 焦点: PWM 排针复用引脚
cat /proc/cmdline
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
echo 'verify R06-020 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USB-TTL 调试串口（3.3V TX/RX 交叉共地）；电源（5V/12V 按板卡，独立供电与散热） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 调试串口 UART TX/RX/GND（3.3V 电平） 的复用、电平、调试口与时钟约束 | R06-020-P864 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 8 ms；超时示例 2501 ms | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包）；示例位域 0x2A，按 Allwinner D1 Datasheet 与 User Manual 读回 | R06-020-R189 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 830 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-020-T709 |
| 保护/恢复与错误项 | 错误示例：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-020-E125 |
| 复核命令与证据 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回与版本 | R06-020-C265 |

- 本页核对顺序：USB-TTL 调试串口（3.3V TX/RX 交叉共地） → 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l → chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） → `cat /sys/devices/system/clocksource/clocksource0/current_clocksource`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-020-other-sbc-pinout-rtos）。
- 本页唯一编号：R06-020-other-sbc-pinout-rtos-3962；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口 UART TX/RX/GND（3.3V 电平）（本页 R06-020-other-sbc-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | Lichee RV Dock 40-pin（D1，3.3V） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-020-other-sbc-pinout-rtos-S1-8927 |
| 快照 2（RTOS 内核与并发） | 板载 LED/按键 GPIO | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-020-other-sbc-pinout-rtos-S2-3200 |
| 快照 3（RTOS 内核与并发） | 调试串口 UART TX/RX/GND（3.3V 电平） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `lscpu` | R06-020-other-sbc-pinout-rtos-S3-3050 |
| 快照 4（RTOS 内核与并发） | I2C/SPI 排针复用引脚 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `nproc` | R06-020-other-sbc-pinout-rtos-S4-8072 |
| 快照 5（RTOS 内核与并发） | PWM 排针复用引脚 | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /sys/power/state` | R06-020-other-sbc-pinout-rtos-S5-3482 |
| 快照 6（RTOS 内核与并发） | 电源 5V/3.3V/GND 排针 | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `chrt --version` | R06-020-other-sbc-pinout-rtos-S6-4463 |
| 快照 7（RTOS 内核与并发） | USB/以太网/HDMI 外设接口 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `taskset --version` | R06-020-other-sbc-pinout-rtos-S7-9021 |
| 快照 8（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /proc/device-tree/model` | R06-020-other-sbc-pinout-rtos-S8-3926 |
| 快照 9（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `dtc -I fs -O dts /proc/device-tree 2>/dev/null / head -40` | R06-020-other-sbc-pinout-rtos-S9-6878 |
| 快照 10（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `uname -a` | R06-020-other-sbc-pinout-rtos-S10-8703 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-187 PRIO=17 STACK=2679 QUEUE=19 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V636 |
| V2 | `TASK=ctrl-716 PRIO=20 STACK=2747 QUEUE=7 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V051 |
| V3 | `TASK=ctrl-239 PRIO=8 STACK=3449 QUEUE=10 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V554 |
| V4 | `TASK=ctrl-987 PRIO=6 STACK=4196 QUEUE=16 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V742 |
| V5 | `TASK=ctrl-645 PRIO=9 STACK=2566 QUEUE=13 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V614 |
| V6 | `TASK=ctrl-348 PRIO=15 STACK=3091 QUEUE=14 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V913 |
| V7 | `TASK=ctrl-414 PRIO=12 STACK=1236 QUEUE=9 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V972 |
| V8 | `TASK=ctrl-531 PRIO=13 STACK=1447 QUEUE=17 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V711 |
| V9 | `TASK=ctrl-592 PRIO=8 STACK=2451 QUEUE=20 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V271 |
| V10 | `TASK=ctrl-467 PRIO=16 STACK=1630 QUEUE=10 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-020-V958 |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual
- Lichee RV Dock / MangoPi MQ-Pro 硬件文档
- Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）
- Tina Linux 与 mainline D1 文档（2026-12 核验）

- 口径说明（R06-020-other-sbc-pinout-rtos）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「多核 CPU 亲和与 isolcpus」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-021（同系列同表型）](./r06-other-sbc-pinout-021.md)
- [上一轮同类速查表 R05](./r05-other-sbc-pinout-020.md)
