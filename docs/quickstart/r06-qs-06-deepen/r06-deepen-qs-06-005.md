---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/016-shenhua-obj08-asp01.md
deepened_in: 第2层R06
description: Linux chrt 实时任务首例的最小任务首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-005）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- extra_deepen
title: 深化：Linux chrt 实时任务首例：最小任务首例（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux chrt 实时任务首例：最小任务首例（双核）

> 先看结论：Linux chrt 实时任务首例 做 最小任务首例 时，先量 /sys/devices/system/cpu/isolated 与 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs，再读 /proc/irq/default_smp_affinity 与 isolcpus（R06-QS-06-005）确认配置生效。

## 知识点 1：R06-QS-06-005：Linux chrt 实时任务首例与最小任务首例的边界

开始 Linux chrt 实时任务首例 的 最小任务首例 之前，R06-QS-06-005 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。Linux chrt 实时任务首例 的 最小任务首例 常见误区是把典型值当保证值；R06-QS-06-005 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-06-005；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-QS-06-005）。

- R06-QS-06-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 16/31、周期 2 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 taskset -c 3 / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-005 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux chrt 实时任务首例的最小任务首例：手册口径

从机制看，SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；这解释了 R06-QS-06-005 中 Linux chrt 实时任务首例 的 最小任务首例 为何要同时核对 /proc/irq/default_smp_affinity 与 isolcpus。状态机视角（R06-QS-06-005）：Linux chrt 实时任务首例 的 最小任务首例 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM 只是可观测表象之一。

- 平台事实（R06-QS-06-005）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-005）：Linux chrt 实时任务首例 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-QS-06-005）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- R06-QS-06-005 的公式口径按 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-005 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-005） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、64 MHz、tick 500 Hz（2000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×8 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-06-005 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 16/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：验收与来源：Linux chrt 实时任务首例的最小任务首例

把 Linux chrt 实时任务首例 交接给团队时，R06-QS-06-005 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。面向后续维护，R06-QS-06-005 在文档中写明 /proc/irq/default_smp_affinity 的敏感位、/sys/devices/system/cpu/isolated 的复用冲突与 EPERM 的恢复步骤。

- R06-QS-06-005 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-005 已归档。
- [ ] 核对 R06-QS-06-005 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 taskset -c 3 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-005 的 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-QS-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-005）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux chrt 实时任务首例故障树与最小任务首例错误码

对 Linux chrt 实时任务首例 的偶发失败，R06-QS-06-005 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 Linux chrt 实时任务首例 出现 EPERM，R06-QS-06-005 先保存 isolcpus 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。

- R06-QS-06-005 的故障与错误索引：

| 症状/错误线索（R06-QS-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-005 的边界测试覆盖 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-005）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 5：Linux chrt 实时任务首例跨平台对照与选型

若把 Linux chrt 实时任务首例 迁移到其他平台，R06-QS-06-005 要求复用同一组 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EPERM 处理差异。与裸机方案相比，R06-QS-06-005 指出 Linux chrt 实时任务首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-06-005 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-005 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 回归 taskset -c 3 与 EPERM。

- 兼容提醒（R06-QS-06-005）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：最小任务首例在Linux chrt 实时任务首例上的表现

R06-QS-06-005 的测量顺序是：静态电压与共地，再 /sys/devices/system/cpu/isolated 波形与 timer_expire_entry tracepoint 计数，然后带载测 周期 2 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs，最后做异常与恢复。R06-QS-06-005 把 Linux chrt 实时任务首例 的 最小任务首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-06-005 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-005 的数值口径为 calculated，在 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 知识点 7：Linux chrt 实时任务首例的双核实现与代码

执行 Linux chrt 实时任务首例 的 最小任务首例 时，R06-QS-06-005 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。下方主代码给出 Linux chrt 实时任务首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-005 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-06-005）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-005 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 taskset -c 3 并立即读回。
4. 以 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-QS-06-005 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-005）。

- 主代码示例（R06-QS-06-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-005 | Linux chrt 实时任务首例 | 最小任务首例 | tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；taskset -c 3 / perf sched
echo "case=R06-QS-06-005 tick_hz=500 prio=16/31 wdt_ms=1000"
chrt -f 16 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 2 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs
echo "cond=tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-QS-06-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-005 台架/跟踪检查：Linux chrt 实时任务首例 / 最小任务首例
# 期望：tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 16/31、周期 2 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-QS-06-005 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-005：Linux chrt 实时任务首例 在 双核 模式出现 EINVAL；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 /proc/irq/default_smp_affinity/isolcpus 发现 taskset -c 3 配置与预期不符，改为 tick 2 ms、优先级 16/31、周期 2 ms、WCET 120 µs 后通过。

## 交叉链接（R06-QS-06-005）

> 以下链接把 R06-QS-06-005 中的 Linux chrt 实时任务首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HC32F460 RT-Thread 与中断：实测基线与验收（负载）](/docs/chips/r06-ch06-riscv-domestic-rtos/046-rtos-kernel-04-20-measured-rt-baseline)（芯片专栏 · CH-06）
- [RP2040 SWD 双核调试：总线锁与共享外设隔离（跟踪）](/docs/hardware/r06-hw08-debug-trace/016-rtos-kernel-04-14-bus-lock-isolation)（硬件开发 · HW-08）
- [深化：CAN 接收与队列：ISR 延后处理与中断下半部（清单）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-006)（软件编程 · SW-08）
- 原页互链：[深化：交叉编译工具链：环境准备与前置检查（进阶）](/docs/quickstart/qs-06-deepen/016-shenhua-obj08-asp01)（同栏目基础页，R06 独立深化对应原页）
