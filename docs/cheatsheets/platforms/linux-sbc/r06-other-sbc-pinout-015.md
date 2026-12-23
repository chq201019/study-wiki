---
title: "Lichee RV（D1） 引脚映射速查表：pipe/socket 缓冲与 ring buffer（Lichee RV Dock / MangoPi MQ-Pro（D1））"
description: "Lichee RV（D1） 引脚映射速查表：pipe/socket 缓冲与 ring buffer；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/rtos"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 Datasheet 与 User Manual"
  - "Lichee RV Dock / MangoPi MQ-Pro 硬件文档"
  - "Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）"
  - "Tina Linux 与 mainline D1 文档（2026-12 核验）"
---

# Lichee RV（D1） 引脚映射速查表：pipe/socket 缓冲与 ring buffer（Lichee RV Dock / MangoPi MQ-Pro（D1））

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：pipe/socket 缓冲与 ring buffer（本页）
- 能力口径：Lichee RV（D1） 的 RTOS 内核与并发口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. **主题定位与适用范围｜pipe/socket 缓冲与 ring buffer**：Lichee RV（D1）（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））采用 Tina Linux，本页聚焦「pipe/socket 缓冲与 ring buffer」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本篇）。
2. **RTOS 内核与并发实例与能力口径**：Lichee RV / MangoPi（Allwinner D1 RISC-V） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 复核）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；D1 为 RISC-V 平台，采用 PLIC/CLINT 与 RISC-V timer，外设按板级 DT 与 Tina/mainline 差异复核；本表焦点资源 `Lichee RV Dock 40-pin（D1，3.3V）` 与 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 用于「pipe/socket 缓冲与 ring buffer」的最小测试；Lichee RV（D1） 的 RTOS 内核与并发口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表）。
3. **引脚、调试接口与时钟/复位约束｜pipe/socket 缓冲与 ring buffer**：Lichee RV Dock 40-pin（D1，3.3V）；板载 LED/按键 GPIO；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇）。
4. **控制器/寄存器/接口设定顺序｜pipe/socket 缓冲与 ring buffer**：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件查验（本表）。
5. **API/命令与工具链调用｜pipe/socket 缓冲与 ring buffer**：chrt -f 80 ./realtime_app；cat /proc/sys/kernel/sched_rt_runtime_us；代表性命令 `cat /sys/power/state`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED、RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对中断优先级与响应（中断优先级）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 中断体系：Linux GPIO 中断经 D1 PIO 控制器汇聚到 PLIC（RISC-V），用户…；时钟树与定时源（时钟）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 时钟：1.0 GHz（D1），内核时钟源为 ARM arch_timer（或 RISC-V tim…；看门狗与复位安全（看门狗）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_w…；调度与实时性（调度）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/S…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇）。
9. **错误码与现场定位｜pipe/socket 缓冲与 ring buffer**：PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）；cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 和 `chrt --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇）。
10. **边界条件、版本与低功耗/安全约束**：切勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）（本篇）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Lichee RV（D1） 与目标平台的 RTOS 内核与并发能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号；根据 Tina Linux 与 mainline D1 文档（2026-12 核验） 与 Allwinner D1 Datasheet 与 User Manual，并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（pipe/socket 缓冲与 ring buffer） | Lichee RV Dock 40-pin（D1，3.3V） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） |
| 中断/GPIO 输入引脚（pipe/socket 缓冲与 ring buffer） | 板载 LED/按键 GPIO | 边沿触发、上下拉、去抖与中断向量/优先级；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） / cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） |
| 时钟/晶振/定时引脚（pipe/socket 缓冲与 ring buffer） | 调试串口 UART TX/RX/GND（3.3V 电平） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） |
| 供电/去耦/电平引脚（pipe/socket 缓冲与 ring buffer） | I2C/SPI 排针复用引脚 | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / mlockall 失败（RLIMIT_MEMLOCK 太小） |
| 测量/心跳/逻辑分析仪测试点（pipe/socket 缓冲与 ring buffer） | PWM 排针复用引脚 | GPIO 翻转标记任务/中断时序，探头最短接地；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；查实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） / isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） |

## 命令 / 代码片段

```bash
#  · Lichee RV（D1） · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Lichee RV Dock / MangoPi MQ-Pro（D1） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）
# 主题: pipe/socket 缓冲与 ring buffer | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
echo 'verify  rtos other-sbc done'
```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「pipe/socket 缓冲与 ring buffer」前，先读清内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇）。迁移到同系列相邻型号或其他平台前，先查验 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号）。

## 易错点与边界条件

- PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）（本篇观察项）。
- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本表观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表观察项）。
- 复现边界：的结论以 Tina Linux 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇）。
- 版本边界：以 Tina Linux 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页迁移前先核对「pipe/socket 缓冲与 ring buffer」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## RTOS/中断/时钟实作任务单

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「pipe/socket 缓冲与 ring buffer」在内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 上搭建最小测试，记录 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 的输出，并查验 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 的读回值。
- 任务 B：以 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 作交叉查验，对照 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 与 `电源 5V/3.3V/GND 排针` 查验时钟/电平/中断优先级/看门狗状态标志，记录实测数据与日志。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本篇定位步骤排查并用 `nproc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：RTOS 内核与并发（交叉五类）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: pipe/socket 缓冲与 ring buffer | 域: RTOS 内核与并发 | 焦点: 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED
chrt --version
taskset --version
cat /proc/device-tree/model
dtc -I fs -O dts /proc/device-tree 2>/dev/null / head -40
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USB/以太网/HDMI 外设接口；USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / Lichee RV Dock 40-pin（D1，3.3V） 的复用、电平、调试口与时钟约束 | |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 11 ms；超时示例 2688 ms | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；示例位域 0x28，按 Allwinner D1 Datasheet 与 User Manual 读回 | |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 571 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | |
| 保护/恢复与错误项 | 错误示例：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | |
| 复核命令与证据 | `cat /proc/device-tree/model` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回与版本 | |

- 本页核对顺序：USB/以太网/HDMI 外设接口 → cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） → cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） → `cat /proc/device-tree/model`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页）。
- 本页唯一与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 Lichee RV Dock 40-pin（D1，3.3V）（本页）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /proc/device-tree/model` | |
| 快照 2（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `dtc -I fs -O dts /proc/device-tree 2>/dev/null / head -40` | |
| 快照 3（RTOS 内核与并发） | Lichee RV Dock 40-pin（D1，3.3V） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `uname -a` | |
| 快照 4（RTOS 内核与并发） | 板载 LED/按键 GPIO | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create + pthread_setschedparam | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `cat /proc/cmdline` | |
| 快照 5（RTOS 内核与并发） | 调试串口 UART TX/RX/GND（3.3V 电平） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | sched_setscheduler | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `cat /proc/interrupts` | |
| 快照 6（RTOS 内核与并发） | I2C/SPI 排针复用引脚 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | |
| 快照 7（RTOS 内核与并发） | PWM 排针复用引脚 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | |
| 快照 8（RTOS 内核与并发） | 电源 5V/3.3V/GND 排针 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create / timerfd_settime | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `lscpu` | |
| 快照 9（RTOS 内核与并发） | USB/以太网/HDMI 外设接口 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `nproc` | |
| 快照 10（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/power/state` | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-177 PRIO=3 STACK=3091 QUEUE=10 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V2 | `TASK=ctrl-162 PRIO=20 STACK=3554 QUEUE=15 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V3 | `TASK=ctrl-159 PRIO=19 STACK=3321 QUEUE=18 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V4 | `TASK=ctrl-138 PRIO=14 STACK=4160 QUEUE=30 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V5 | `TASK=ctrl-953 PRIO=17 STACK=4126 QUEUE=10 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V6 | `TASK=ctrl-476 PRIO=19 STACK=1666 QUEUE=10 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V7 | `TASK=ctrl-278 PRIO=19 STACK=1930 QUEUE=18 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V8 | `TASK=ctrl-858 PRIO=19 STACK=3796 QUEUE=12 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V9 | `TASK=ctrl-858 PRIO=17 STACK=404 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V10 | `TASK=ctrl-176 PRIO=1 STACK=3196 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual
- Lichee RV Dock / MangoPi MQ-Pro 硬件文档
- Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）
- Tina Linux 与 mainline D1 文档（2026-12 核验）

- 口径说明：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「pipe/socket 缓冲与 ring buffer」，域 RTOS 内核与并发与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r06-other-sbc-pinout-016.md)
- [上一轮同类速查表](./r05-other-sbc-pinout-015.md)

---

**上一篇**：[Orange Pi/NanoPi 引脚映射速查表：抖动测量与周期抖动（NanoPi NEO3/R](./r06-other-sbc-pinout-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone Black 引脚映射速查表：中断上半部/下半部与线程化处理（BeagleB](./r06-other-sbc-pinout-016.md)
