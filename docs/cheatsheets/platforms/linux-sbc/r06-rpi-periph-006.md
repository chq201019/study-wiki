---
title: "树莓派 4B/CM4 外设/寄存器速查表：实时线程启动顺序与优先级设置（Raspberry Pi 4B · R06-006）"
description: "树莓派 4B/CM4 外设/寄存器速查表：实时线程启动顺序与优先级设置；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 4B/CM4 外设/寄存器速查表：实时线程启动顺序与优先级设置（Raspberry Pi 4B · R06-006）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-rpi-peripheral-rtos

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R06-006-rpi-peripheral-rtos）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-006-rpi-peripheral-rtos）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-006-rpi-peripheral-rtos）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-006-rpi-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：实时线程启动顺序与优先级设置（本页 R06-006-rpi-peripheral-rtos）
- 能力口径：树莓派 4B/CM4 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-006-rpi-peripheral-rtos）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R06-006-rpi-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-006-rpi-peripheral-rtos）
- 本页编号：R06-006-rpi-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜实时线程启动顺序与优先级设置**：树莓派 4B/CM4（适用 Raspberry Pi 4B）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「实时线程启动顺序与优先级设置」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-006-rpi-peripheral-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-006-rpi-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR/SCHED_DEADLINE），PREEMPT_RT 自 Linux 6.12 主线合入（旧内核需 RT 补丁/厂商 RT 内核，需用 uname/内核 config 复核）；实时用户任务用 chrt/sched_setscheduler 设 SCHED_FIFO 优先级 1–99、mlockall 锁内存、CPU 隔离 isolcpus/nohz_full；Pi 4/CM4 采用 BCM2711，GPIO 经 pinctrl-bcm2835，硬件 PWM 需 dtoverlay=pwm/pwm-2chan； 本表焦点资源 `物理 12：GPIO18（PWM0/时钟）` 与 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 用于「实时线程启动顺序与优先级设置」的最小复验；树莓派 4B/CM4 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-006-rpi-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜实时线程启动顺序与优先级设置**：物理 12：GPIO18（PWM0/时钟）；物理 15：GPIO22；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-006-rpi-peripheral-rtos）。
4. **控制器/寄存器/接口设定顺序｜实时线程启动顺序与优先级设置**：资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l；cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）；实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件查验（本篇 R06-006-rpi-peripheral-rtos）。
5. **API/命令与工具链调用｜实时线程启动顺序与优先级设置**：cyclictest -m -S -p 80 -i 200 -D 60s -h 400；chrt -f 80 ./realtime_app；代表性命令 `lscpu`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-006-rpi-peripheral-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包）、gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-rpi-peripheral-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-rpi-peripheral-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC，用户态用 li…；时钟树与定时源（时钟）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 时钟：1.5 GHz（四核 A72），内核时钟源为 ARM arch_timer（或 RISC-V time…；看门狗与复位安全（看门狗）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt …；调度与实时性（调度）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-006-rpi-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-006-rpi-peripheral-rtos）。
9. **错误码与现场定位｜实时线程启动顺序与优先级设置**：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 和 `nproc` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-006-rpi-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力查验）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包） 与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本篇 R06-006-rpi-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 4B/CM4 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-006-rpi-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-rpi-peripheral-rtos；依据 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档，并对照 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-rpi-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | RTOS/中断控制器配置寄存器（实时线程启动顺序与优先级设置） | 普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 先时钟/复位再配置；查 cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） 与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | 时钟/复位/外设使能寄存器（实时线程启动顺序与优先级设置） | MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对） | 先时钟/复位再配置；查 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） 与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | 看门狗/低功耗配置寄存器（实时线程启动顺序与优先级设置） | Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理 | 先时钟/复位再配置；查 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | 时基/定时器/比较寄存器（实时线程启动顺序与优先级设置） | 不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本 | 先时钟/复位再配置；查 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | 状态/错误/中断清除标志（实时线程启动顺序与优先级设置） | 普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级 | 先时钟/复位再配置；查 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） 与 chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |

## 命令 / 代码片段

```bash
# R06-006 · 树莓派 4B/CM4 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Raspberry Pi 4B | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 实时线程启动顺序与优先级设置 | 命令/接口名按实机替换，先读 --help/manual
set -u
vcgencmd measure_temp
dtoverlay -l
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
echo 'verify R06-006 rtos rpi done'
```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「实时线程启动顺序与优先级设置」，先在实板或仿真中测试 实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包），再对照 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-006-rpi-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-rpi-peripheral-rtos）。

## 易错点与边界条件

- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本表 R06-006-rpi-peripheral-rtos 观察项）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本表 R06-006-rpi-peripheral-rtos 观察项）。
- gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，切勿假设固定编号（本表 R06-006-rpi-peripheral-rtos 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 实时性测试：cyclictest / rtla / hwlatdetect（rt-tests 包） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-006-rpi-peripheral-rtos）。
- 版本边界：R06-006-rpi-peripheral-rtos 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-rpi-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-rpi-peripheral-rtos 迁移前先核对「实时线程启动顺序与优先级设置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） 与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Raspberry Pi 4B）：围绕「实时线程启动顺序与优先级设置」在 实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用）` 的读回值（R06-006-rpi-peripheral-rtos）。
- 任务 B：以 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 作交叉核对，对照 `实时性复验：cyclictest / rtla / hwlatdetect（rt-tests 包）` 与 `RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-rpi-peripheral-rtos）。
- 任务 C：构造「isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）」边界场景，按本表定位步骤排查并用 `pinctrl get 12` 复验，保留修改前后寄存器/日志/波形截图（R06-006-rpi-peripheral-rtos）。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-rpi-peripheral-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 实时线程启动顺序与优先级设置 | 域: RTOS 内核与并发 | 焦点: 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包）
vcgencmd measure_temp
dtoverlay -l
uname -a
cat /proc/cmdline
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USB-TTL 调试串口（3.3V TX/RX 交叉共地）；电源（5V/12V 按板卡，独立供电与散热） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / 物理 12：GPIO18（PWM0/时钟） 的复用、电平、调试口与时钟约束 | R06-006-P437 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 10 ms；超时示例 2201 ms | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；示例位域 0x12，按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 读回 | R06-006-R035 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1697 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T974 |
| 保护/恢复与错误项 | 错误示例：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E876 |
| 复核命令与证据 | `gpiodetect --version` | Raspberry Pi 4B；保留日志/波形/寄存器读回与版本 | R06-006-C763 |

- 本页核对顺序：USB-TTL 调试串口（3.3V TX/RX 交叉共地） → 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED → gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） → `gpiodetect --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-rpi-peripheral-rtos）。
- 本页唯一编号：R06-006-rpi-peripheral-rtos-0608；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 12：GPIO18（PWM0/时钟）（本页 R06-006-rpi-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-006-rpi-peripheral-rtos-S1-5301 |
| 快照 2（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `lscpu` | R06-006-rpi-peripheral-rtos-S2-2598 |
| 快照 3（RTOS 内核与并发） | 物理 1/17：3.3V | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `nproc` | R06-006-rpi-peripheral-rtos-S3-0820 |
| 快照 4（RTOS 内核与并发） | 物理 2/4：5V | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `cat /sys/power/state` | R06-006-rpi-peripheral-rtos-S4-3261 |
| 快照 5（RTOS 内核与并发） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `chrt --version` | R06-006-rpi-peripheral-rtos-S5-0278 |
| 快照 6（RTOS 内核与并发） | 物理 7：GPIO4（1-Wire/普通 IO） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `taskset --version` | R06-006-rpi-peripheral-rtos-S6-3370 |
| 快照 7（RTOS 内核与并发） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `vcgencmd measure_clock arm` | R06-006-rpi-peripheral-rtos-S7-9563 |
| 快照 8（RTOS 内核与并发） | 物理 11/13：GPIO17/GPIO27 | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `cat /boot/firmware/config.txt / tail -30` | R06-006-rpi-peripheral-rtos-S8-4710 |
| 快照 9（RTOS 内核与并发） | 物理 12：GPIO18（PWM0/时钟） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `gpiodetect --version` | R06-006-rpi-peripheral-rtos-S9-5575 |
| 快照 10（RTOS 内核与并发） | 物理 15：GPIO22 | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `gpiodetect` | R06-006-rpi-peripheral-rtos-S10-1234 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-867 PRIO=4 STACK=3827 QUEUE=29 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V957 |
| V2 | `TASK=ctrl-303 PRIO=12 STACK=1455 QUEUE=28 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V221 |
| V3 | `TASK=ctrl-491 PRIO=8 STACK=2194 QUEUE=29 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V288 |
| V4 | `TASK=ctrl-967 PRIO=7 STACK=3697 QUEUE=13 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V965 |
| V5 | `TASK=ctrl-786 PRIO=18 STACK=1165 QUEUE=18 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V976 |
| V6 | `TASK=ctrl-817 PRIO=2 STACK=2710 QUEUE=11 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V619 |
| V7 | `TASK=ctrl-321 PRIO=7 STACK=1795 QUEUE=6 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V734 |
| V8 | `TASK=ctrl-746 PRIO=20 STACK=1072 QUEUE=2 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V547 |
| V9 | `TASK=ctrl-499 PRIO=5 STACK=4314 QUEUE=13 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V571 |
| V10 | `TASK=ctrl-524 PRIO=11 STACK=1169 QUEUE=29 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V948 |

## 来源与口径

- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-006-rpi-peripheral-rtos）：适用 Raspberry Pi 4B，主题「实时线程启动顺序与优先级设置」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-rpi-periph-007.md)
- [上一轮同类速查表 R05](./r05-rpi-periph-006.md)
