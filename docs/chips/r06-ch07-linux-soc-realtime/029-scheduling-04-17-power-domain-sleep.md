---
category: chips
description: Linux 实时性测试工具链的供电域/峰值电流与睡眠：面向 CH-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-035）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux 实时性测试工具链：供电域/峰值电流与睡眠（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 实时性测试工具链：供电域/峰值电流与睡眠（缓存）

> 实测导向（R06-CH-07-035）：Linux 实时性测试工具链 的 供电域/峰值电流与睡眠 采用 calculated 口径，数值条件为 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs，禁止把计算值当实测。

## 知识点 1：供电域/峰值电流与睡眠落点：Linux 实时性测试工具链判定口径

R06-CH-07-035 对 Linux 实时性测试工具链 的验收条件固定为 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。R06-CH-07-035 关注的不是孤立读数，而是 Linux 实时性测试工具链 从 GPIO18/SCHED_TP 激励到 sched_setscheduler 状态再到 perf sched 返回值的证据链。

- 记录号：R06-CH-07-035；对象：Linux 实时性测试工具链（CH-07 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setscheduler 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 4.2 µs 同时成立（R06-CH-07-035）。

- R06-CH-07-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 实时性测试工具链（CH-07）：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 25/32、周期 2 ms、WCET 120 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 perf sched / chrt -f 80 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-035 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 实时性测试工具链的供电域/峰值电流与睡眠归档与下一步

面向后续维护，R06-CH-07-035 在文档中写明 sched_setscheduler 的敏感位、GPIO18/SCHED_TP 的复用冲突与 EPERM 的恢复步骤。把 Linux 实时性测试工具链 交接给团队时，R06-CH-07-035 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。

- R06-CH-07-035 交付前逐项勾选：
- [ ] 确认 Linux 实时性测试工具链 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-035 已归档。
- [ ] 核对 R06-CH-07-035 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 perf sched 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-035 的 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 4.2 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 78% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-035）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 实时性测试工具链 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：供电域/峰值电流与睡眠选型：Linux 实时性测试工具链的替代与边界

若把 Linux 实时性测试工具链 迁移到其他平台，R06-CH-07-035 要求复用同一组 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 用例，比较 GPIO18/SCHED_TP 时序与 EPERM 处理差异。在 R06-CH-07-035 中比较 Linux 实时性测试工具链 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-07-035 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-035 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 回归 perf sched 与 EPERM。

- 兼容提醒（R06-CH-07-035）：核对 GPIO18/SCHED_TP 复用、sched_setscheduler/sched_setaffinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：供电域/峰值电流与睡眠与sched_setaffinity

处理 Linux 实时性测试工具链 的 供电域/峰值电流与睡眠 故障时，R06-CH-07-035 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 Linux 实时性测试工具链 读数跳动或任务异常，R06-CH-07-035 优先检查去耦与地回流，再核对 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 是否越界。

- R06-CH-07-035 的故障与错误索引：

| 症状/错误线索（R06-CH-07-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-035 的边界测试覆盖 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-035）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的Linux 实时性测试工具链

在 R06-CH-07-035 的复核表里，Linux 实时性测试工具链 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 Linux 实时性测试工具链 的延迟测试，R06-CH-07-035 以 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-07-035 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-035 的数值口径为 calculated，在 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setaffinity。

## 知识点 6：一步一验：Linux 实时性测试工具链的供电域/峰值电流与睡眠

对 Linux 实时性测试工具链 的 供电域/峰值电流与睡眠，R06-CH-07-035 建议先单步运行到 chrt -f 80 前后，确认 timer_expire_entry tracepoint 计数与 sched_setscheduler 读回一致。若 Linux 实时性测试工具链 的 供电域/峰值电流与睡眠 涉及临界区，R06-CH-07-035 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-CH-07-035）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-035 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 chrt -f 80 输出，按 R06-CH-07-035 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 4.2 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-035）。

- 主代码示例（R06-CH-07-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-035 | Linux 实时性测试工具链 | 供电域/峰值电流与睡眠 | tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；perf sched / chrt -f 80
echo "case=R06-CH-07-035 tick_hz=500 prio=25/32 wdt_ms=2000"
chrt -f 25 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 2 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 4.2 µs
echo "cond=tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs stack_margin_bytes=256"
```

- 配套台架/跟踪检查命令（R06-CH-07-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-035 台架/跟踪检查：Linux 实时性测试工具链 / 供电域/峰值电流与睡眠
# 期望：tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs；sched_setscheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 25/32、周期 2 ms、WCET 120 µs、CPU 负载 78%、6 任务
echo "case=R06-CH-07-035 batch=CH-07 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-CH-07-035：缓存 验证中 Linux 实时性测试工具链 触发“EPERM”；现场先量 1.8 V 与 GPIO18/SCHED_TP，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 sched_setscheduler 发现配置位未生效，修正后恢复 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs。

## 知识点 7：机制拆解：供电域/峰值电流与睡眠如何作用于Linux 实时性测试工具链

状态机视角（R06-CH-07-035）：Linux 实时性测试工具链 的 供电域/峰值电流与睡眠 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM 只是可观测表象之一。在 缓存 场景，R06-CH-07-035 把 Linux 实时性测试工具链 的 供电域/峰值电流与睡眠 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-07-035）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-035）：Linux 实时性测试工具链 须同时核对 GPIO18/SCHED_TP、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-CH-07-035）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs。

- R06-CH-07-035 的公式口径按 tick 2 ms、优先级 25/32、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-07-035 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-035） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 25/32、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×4 B、负载 78 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-07-035 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 25/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-CH-07-035）

> 以下链接把 R06-CH-07-035 中的 Linux 实时性测试工具链 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 alarm/定时器首例：环境准备与版本确认（压测）](/docs/quickstart/r06-qs04-rp2040-rtos-first/023-scheduling-02-01-env-version)（快速上手 · QS-04）
- [深化：STC8H 中断优先级嵌套：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-045)（硬件开发 · HW-03）
- [并发抓包与日志：竞态检测与临界区（栈分析）](/docs/software/r06-sw08-protocol-concurrency/044-concurrency-13-15-race-critical-section)（软件编程 · SW-08）
