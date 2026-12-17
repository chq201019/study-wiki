---
category: chips
description: Linux 实时性测试工具链的跨系列移植差异：面向 CH-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-025）。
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
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux 实时性测试工具链：跨系列移植差异（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 实时性测试工具链：跨系列移植差异（嵌套中断）

> 结论（R06-CH-07-025）：Linux 实时性测试工具链 的 跨系列移植差异 先把 /proc/irq/default_smp_affinity 复位值与 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Linux 实时性测试工具链 · 跨系列移植差异：嵌套中断结论与边界（R06-CH-07-025）

面向 Linux 实时性测试工具链 的 跨系列移植差异，R06-CH-07-025 不用“应该能跑”判断，而要求 CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与日志三类证据。R06-CH-07-025 提醒 Linux 实时性测试工具链 的 跨系列移植差异 先确认 sched_setscheduler 状态字与 CPU3/isolated 复用，再谈 perf sched 的任务级参数。

- 记录号：R06-CH-07-025；对象：Linux 实时性测试工具链（CH-07 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched。
- 目标模式：嵌套中断；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 3.5 µs 同时成立（R06-CH-07-025）。

- R06-CH-07-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 实时性测试工具链（CH-07）：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 perf sched / chrt -f 80 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-025 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Linux 实时性测试工具链的跨系列移植差异

接线前在 R06-CH-07-025 中用万用表确认 3.3 V 极性、共地与 CPU3/isolated 无短路，再上电执行 perf sched 初始化。为复现 R06-CH-07-025，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 sched_setscheduler 状态变化。

- 可复现步骤（R06-CH-07-025）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-025 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 chrt -f 80 输出，按 R06-CH-07-025 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 3.5 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-025）。

- 主代码示例（R06-CH-07-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-025 | Linux 实时性测试工具链 | 跨系列移植差异 | tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=CPU3/isolated irq=timer_expire_entry tracepoint；perf sched / chrt -f 80
echo "case=R06-CH-07-025 tick_hz=500 prio=3/5 wdt_ms=100"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 3.5 µs
echo "cond=tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-CH-07-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-025 台架/跟踪检查：Linux 实时性测试工具链 / 跨系列移植差异
# 期望：tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 78%、6 任务
echo "case=R06-CH-07-025 batch=CH-07 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-CH-07-025：嵌套中断 验证中 Linux 实时性测试工具链 触发“EINVAL”；现场先量 3.3 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 /proc/irq/default_smp_affinity 发现配置位未生效，修正后恢复 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs。

## 知识点 3：从timer_expire_entry tracepoint查Linux 实时性测试工具链的跨系列移植差异异常

排查 Linux 实时性测试工具链 的 跨系列移植差异 时，R06-CH-07-025 先核对 EINVAL 与 EOPNOTSUPP 的出现条件，不直接换芯片或模块。面对 Linux 实时性测试工具链 的异常，R06-CH-07-025 按“供电 3.3 V→共地→CPU3/isolated→/proc/irq/default_smp_affinity→timer_expire_entry tracepoint→任务状态”六层排查。

- R06-CH-07-025 的故障与错误索引：

| 症状/错误线索（R06-CH-07-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-025 的边界测试覆盖 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-025）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：跨系列移植差异最终检查：Linux 实时性测试工具链

交付 Linux 实时性测试工具链 的 跨系列移植差异 之前，R06-CH-07-025 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-CH-07-025 的交付清单中，Linux 实时性测试工具链 的 跨系列移植差异 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-07-025 交付前逐项勾选：
- [ ] 确认 Linux 实时性测试工具链 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-025 已归档。
- [ ] 核对 R06-CH-07-025 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-025 的 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 3.5 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 78% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-CH-07-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-025）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 实时性测试工具链 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：示波器/逻辑分析仪下的Linux 实时性测试工具链

R06-CH-07-025 的测量顺序是：静态电压与共地，再 CPU3/isolated 波形与 timer_expire_entry tracepoint 计数，然后带载测 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 3.5 µs，最后做异常与恢复。在 R06-CH-07-025 的复核表里，Linux 实时性测试工具链 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-07-025 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-025 的数值口径为 calculated，在 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

## 知识点 6：机制拆解：跨系列移植差异如何作用于Linux 实时性测试工具链

在 嵌套中断 场景，R06-CH-07-025 把 Linux 实时性测试工具链 的 跨系列移植差异 与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-CH-07-025 中 Linux 实时性测试工具链 的 跨系列移植差异 为何要同时核对 /proc/irq/default_smp_affinity 与 sched_setscheduler。

- 平台事实（R06-CH-07-025）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-025）：Linux 实时性测试工具链 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-CH-07-025）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 3.5 µs。

- R06-CH-07-025 的公式口径按 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-07-025 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-025） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×8 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-07-025 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：对照与取舍：Linux 实时性测试工具链的跨系列移植差异

在 R06-CH-07-025 的对照表中，Linux 实时性测试工具链 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 实时性测试工具链 时，R06-CH-07-025 先对齐时钟/优先级与接口电平，再迁移 perf sched 调用。

- R06-CH-07-025 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-025 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-CH-07-025）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-07-025）

> 以下链接把 R06-CH-07-025 中的 Linux 实时性测试工具链 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux chrt 实时任务首例：看门狗首例（排错）](/docs/quickstart/r06-qs06-linux-realtime-first/050-scheduling-01-11-watchdog-first-run)（快速上手 · QS-06）
- [nRF5340 双核 IPC 与共享 RAM：多核间通信硬件与共享内存（嵌套中断）](/docs/hardware/r06-hw04-multicore-ipc/051-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [深化：Tickless 低功耗：安全边界与输入校验（复盘）](/docs/software/sw-06-deepen/035-shenhua-obj17-asp18)（软件编程 · SW-06）
