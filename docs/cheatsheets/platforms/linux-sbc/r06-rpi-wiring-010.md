---
title: "树莓派 4B/CM4 模块接线速查表：PREEMPT_RT 抢占配置（Raspberry Pi 4B · R06-010）"
description: "树莓派 4B/CM4 模块接线速查表：PREEMPT_RT 抢占配置；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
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

# 树莓派 4B/CM4 模块接线速查表：PREEMPT_RT 抢占配置（Raspberry Pi 4B · R06-010）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-rpi-wiring-scheduling

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R06-010-rpi-wiring-scheduling）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-010-rpi-wiring-scheduling）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-010-rpi-wiring-scheduling）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-010-rpi-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：PREEMPT_RT 抢占配置（本页 R06-010-rpi-wiring-scheduling）
- 能力口径：树莓派 4B/CM4 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-010-rpi-wiring-scheduling）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R06-010-rpi-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-010-rpi-wiring-scheduling）
- 本页编号：R06-010-rpi-wiring-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜PREEMPT_RT 抢占设置**：树莓派 4B/CM4（适用 Raspberry Pi 4B）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「PREEMPT_RT 抢占设置」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-010-rpi-wiring-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与页首为准（本表 R06-010-rpi-wiring-scheduling）。
2. **调度与实时性 实例与能力口径**：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本篇焦点资源 `GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）` 与 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 用于「PREEMPT_RT 抢占设定」的最小复验；树莓派 4B/CM4 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-010-rpi-wiring-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜PREEMPT_RT 抢占设置**：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）；调试串口/SSH（监控 CPU/温度/频率）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-010-rpi-wiring-scheduling）。
4. **控制器/寄存器/接口设置顺序｜PREEMPT_RT 抢占设置**：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；/sys/kernel/tracing/（ftrace 事件开关，按内核设置）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件复核（本表 R06-010-rpi-wiring-scheduling）。
5. **API/命令与工具链调用｜PREEMPT_RT 抢占设置**：pthread_setschedparam()；perf sched record / perf sched latency；代表性命令 `vcgencmd measure_temp`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-010-rpi-wiring-scheduling）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）、perf sched record / perf sched latency 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-rpi-wiring-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-010-rpi-wiring-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.…；中断优先级与响应（中断优先级）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC，用户态用 li…；时钟树与定时源（时钟）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 时钟：1.5 GHz（四核 A72），内核时钟源为 ARM arch_timer（或 RISC-V time…；看门狗与复位安全（看门狗）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-010-rpi-wiring-scheduling）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-010-rpi-wiring-scheduling）。
9. **错误码与现场定位｜PREEMPT_RT 抢占设定**：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/kernel/tracing/（ftrace 事件开关，按内核设定）` 和 `dtoverlay -l` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-010-rpi-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 perf sched record / perf sched latency（本表 R06-010-rpi-wiring-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 4B/CM4 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-010-rpi-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-010-rpi-wiring-scheduling；依据 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档，并对照 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-010-rpi-wiring-scheduling）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 调试探针/共地接线：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先断电量线再上电；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；适配 Raspberry Pi 4B 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 中断按键/GPIO 测试点：调试串口/SSH（监控 CPU/温度/频率） | 用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先断电量线再上电；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；适配 Raspberry Pi 4B 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 逻辑分析仪/示波器探头：电流表/USB 功率计（调频与功耗权衡） | PREEMPT_RT 内核可降低不可抢占区延迟；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁 | 先断电量线再上电；gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号；适配 Raspberry Pi 4B 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 供电/去耦/电平转换：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先断电量线再上电；实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；适配 Raspberry Pi 4B 电平与调试接口 |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 看门狗/复位/心跳监测接线：物理 7：GPIO4（1-Wire/普通 IO） | 用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先断电量线再上电；实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发）；适配 Raspberry Pi 4B 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-010 · 树莓派 4B/CM4 · 调度与实时性 | 核验日期 2026-12-17
# 适用: Raspberry Pi 4B | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: PREEMPT_RT 抢占配置 | 命令/接口名按实机替换，先读 --help/manual
set -u
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
dtoverlay -l
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
echo 'verify R06-010 scheduling rpi done'
```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi 4B）的「PREEMPT_RT 抢占设置」时，把 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 作为入口、perf sched record / perf sched latency 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-010-rpi-wiring-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-rpi-wiring-scheduling）。

## 易错点与边界条件

- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本表 R06-010-rpi-wiring-scheduling 观察项）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本篇 R06-010-rpi-wiring-scheduling 观察项）。
- gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号（本表 R06-010-rpi-wiring-scheduling 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-010-rpi-wiring-scheduling）。
- 版本边界：R06-010-rpi-wiring-scheduling 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-rpi-wiring-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-rpi-wiring-scheduling 迁移前先核对「PREEMPT_RT 抢占配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 perf sched record / perf sched latency），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（Raspberry Pi 4B）：围绕「PREEMPT_RT 抢占设置」在 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小测试，记录 `vcgencmd measure_temp` 的输出，并查验 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 的读回值（R06-010-rpi-wiring-scheduling）。
- 任务 B：以 perf sched record / perf sched latency 作交叉查验，对照 `/sys/kernel/tracing/（ftrace 事件开关，按内核设置）` 与 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-rpi-wiring-scheduling）。
- 任务 C：构造「CPU 降频/热节流导致延迟飙升（需记录温度/频率）」边界场景，按本表定位步骤排查并用 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 复验，保留修改前后寄存器/日志/波形截图（R06-010-rpi-wiring-scheduling）。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：调度与实时性（交叉五类）｜R06-010｜本表 R06-010-rpi-wiring-scheduling｜核验人/日期：______。

```bash
# R06-010 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: PREEMPT_RT 抢占配置 | 域: 调度与实时性 | 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
pinctrl get 12
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/SSH（监控 CPU/温度/频率）；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） / GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 的复用、电平、调试口与时钟约束 | R06-010-P041 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 18 ms；超时示例 352 ms | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；示例位域 0x4F，按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 读回 | R06-010-R778 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 868 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T819 |
| 保护/恢复与错误项 | 错误示例：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E987 |
| 复核命令与证据 | `vcgencmd measure_temp` | Raspberry Pi 4B；保留日志/波形/寄存器读回与版本 | R06-010-C284 |

- 本页核对顺序：调试串口/SSH（监控 CPU/温度/频率） → /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat → gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） → `vcgencmd measure_temp`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-rpi-wiring-scheduling）。
- 本页唯一编号：R06-010-rpi-wiring-scheduling-6432；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）（本页 R06-010-rpi-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 物理 12：GPIO18（PWM0/时钟） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpiodetect --version` | R06-010-rpi-wiring-scheduling-S1-6509 |
| 快照 2（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/debug/sched/features（按内核版本） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpiodetect` | R06-010-rpi-wiring-scheduling-S2-3437 |
| 快照 3（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioinfo` | R06-010-rpi-wiring-scheduling-S3-9425 |
| 快照 4（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpioget -c gpiochip0 17` | R06-010-rpi-wiring-scheduling-S4-7366 |
| 快照 5（调度与实时性） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | sched_setscheduler(pid, SCHED_FIFO, &param) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `pinctrl get 12` | R06-010-rpi-wiring-scheduling-S5-9014 |
| 快照 6（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | pthread_setschedparam() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `raspi-gpio get 18` | R06-010-rpi-wiring-scheduling-S6-6669 |
| 快照 7（调度与实时性） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `vcgencmd measure_temp` | R06-010-rpi-wiring-scheduling-S7-4733 |
| 快照 8（调度与实时性） | 物理 11/13：GPIO17/GPIO27 | /sys/kernel/debug/sched/features（按内核版本） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `dtoverlay -l` | R06-010-rpi-wiring-scheduling-S8-3859 |
| 快照 9（调度与实时性） | 物理 12：GPIO18（PWM0/时钟） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-010-rpi-wiring-scheduling-S9-4393 |
| 快照 10（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpiodetect --version` | R06-010-rpi-wiring-scheduling-S10-1660 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=43ms JITTER=170us LOAD=10% SWITCH=2us DL=0xA2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V223 |
| V2 | `PERIOD=20ms JITTER=66us LOAD=36% SWITCH=14us DL=0xD1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V886 |
| V3 | `PERIOD=16ms JITTER=82us LOAD=48% SWITCH=7us DL=0x58` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V561 |
| V4 | `PERIOD=32ms JITTER=144us LOAD=11% SWITCH=3us DL=0x33` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V981 |
| V5 | `PERIOD=44ms JITTER=77us LOAD=67% SWITCH=7us DL=0x14` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V636 |
| V6 | `PERIOD=27ms JITTER=133us LOAD=71% SWITCH=16us DL=0xA7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V231 |
| V7 | `PERIOD=33ms JITTER=187us LOAD=80% SWITCH=13us DL=0x90` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V454 |
| V8 | `PERIOD=37ms JITTER=106us LOAD=17% SWITCH=2us DL=0x21` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V680 |
| V9 | `PERIOD=6ms JITTER=103us LOAD=66% SWITCH=8us DL=0x50` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V385 |
| V10 | `PERIOD=3ms JITTER=192us LOAD=72% SWITCH=28us DL=0x8E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-010-V816 |

## 来源与口径

- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-010-rpi-wiring-scheduling）：适用 Raspberry Pi 4B，主题「PREEMPT_RT 抢占配置」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-rpi-wiring-011.md)
- [上一轮同类速查表 R05](./r05-rpi-wiring-010.md)
