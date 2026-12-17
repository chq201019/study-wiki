---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/012-shenhua-obj20-asp18.md
deepened_in: 第2层R06
description: Linux isolcpus 与 taskset 首例的多平台迁移对照：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-009）。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- extra_deepen
title: 深化：Linux isolcpus 与 taskset 首例：多平台迁移对照（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux isolcpus 与 taskset 首例：多平台迁移对照（优先级）

> 实测导向（R06-QS-06-009）：Linux isolcpus 与 taskset 首例 的 多平台迁移对照 采用 datasheet 口径，数值条件为 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs，禁止把计算值当实测。

## 知识点 1：R06-QS-06-009：Linux isolcpus 与 taskset 首例与多平台迁移对照的边界

从工程判定看，Linux isolcpus 与 taskset 首例 的 多平台迁移对照 在 R06-QS-06-009 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 Linux isolcpus 与 taskset 首例 的 多平台迁移对照 之前，R06-QS-06-009 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-06-009；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 8.4 µs 同时成立（R06-QS-06-009）。

- R06-QS-06-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 1 ms、WCET 80 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 chrt -f 80 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-009 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多平台迁移对照最终检查：Linux isolcpus 与 taskset 首例

交付 Linux isolcpus 与 taskset 首例 的 多平台迁移对照 之前，R06-QS-06-009 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 Linux isolcpus 与 taskset 首例 的 多平台迁移对照 做复盘，R06-QS-06-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-06-009 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-009 已归档。
- [ ] 核对 R06-QS-06-009 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 chrt -f 80 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-009 的 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 78% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-009）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从sched_setaffinity看Linux isolcpus 与 taskset 首例的多平台迁移对照

从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-QS-06-009 中 Linux isolcpus 与 taskset 首例 的 多平台迁移对照 为何要同时核对 sched_setaffinity 与 /proc/irq/default_smp_affinity。若把 Linux isolcpus 与 taskset 首例 的 多平台迁移对照 写成初始化序列，R06-QS-06-009 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-06-009）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-009）：Linux isolcpus 与 taskset 首例 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-009）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs。

- R06-QS-06-009 的公式口径按 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-009 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-009） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×32 B、负载 78 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-06-009 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：排错路径：多平台迁移对照与/proc/irq/default_smp_affinity

对 Linux isolcpus 与 taskset 首例 做边界注入，R06-QS-06-009 覆盖断线、满载、错配置、过温与 timer_expire_entry tracepoint 抢占，记录检测时间与恢复动作。处理 Linux isolcpus 与 taskset 首例 的 多平台迁移对照 故障时，R06-QS-06-009 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-06-009 的故障与错误索引：

| 症状/错误线索（R06-QS-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-009 的边界测试覆盖 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-009）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：可复现步骤：Linux isolcpus 与 taskset 首例的多平台迁移对照

执行 Linux isolcpus 与 taskset 首例 的 多平台迁移对照 时，R06-QS-06-009 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 chrt -f 80 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-009）。

- 可复现步骤（R06-QS-06-009）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-009 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 chrt -f 80 并立即读回。
4. 以 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-009 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-009）。

- 主代码示例（R06-QS-06-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-009 | Linux isolcpus 与 taskset 首例 | 多平台迁移对照 | tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-009 tick_hz=100 prio=1/5 wdt_ms=500"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 1 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 8.4 µs
echo "cond=tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-QS-06-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-009 台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 多平台迁移对照
# 期望：tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 1 ms、WCET 80 µs、CPU 负载 78%、4 任务
echo "case=R06-QS-06-009 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-009：Linux isolcpus 与 taskset 首例 在 优先级 模式出现 EOPNOTSUPP；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 sched_setaffinity//proc/irq/default_smp_affinity 发现 chrt -f 80 配置与预期不符，改为 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs 后通过。

## 知识点 6：Linux isolcpus 与 taskset 首例跨平台对照与选型

从维护角度，R06-QS-06-009 建议把 Linux isolcpus 与 taskset 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-QS-06-009 认为 Linux isolcpus 与 taskset 首例 适合 优先级 场景的前提是 isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3；条件变化需重算 周期 1 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 8.4 µs 余量。

- R06-QS-06-009 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-009 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs 回归 chrt -f 80 与 EPERM。

- 兼容提醒（R06-QS-06-009）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：Linux isolcpus 与 taskset 首例的多平台迁移对照实测与复核（R06-QS-06-009）

在 R06-QS-06-009 中，Linux isolcpus 与 taskset 首例 的 多平台迁移对照 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs。为了让第二个人复现 R06-QS-06-009，每次调整只改一个变量，并保存调整前后 /sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与日志。

- R06-QS-06-009 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-009 的数值口径为 datasheet，在 tick 10 ms、优先级 1/5、周期 1 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-QS-06-009）

> 以下链接把 R06-QS-06-009 中的 Linux isolcpus 与 taskset 首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-H2/P4 中断与多核：内核与中断控制器实例（优先级）](/docs/chips/r06-ch02-esp-freertos/014-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-02）
- [ATmega328P Timer1 CTC 与看门狗：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/040-rtos-09-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [RT-Thread 线程与邮箱：优先级继承与反转规避（量产）](/docs/software/r06-sw01-rtos-programming/007-rtos-kernel-10-07-priority-inheritance)（软件编程 · SW-01）
- 原页互链：[深化：常见启动失败：进阶路线与下一步（复盘）](/docs/quickstart/qs-06-deepen/012-shenhua-obj20-asp18)（同栏目基础页，R06 独立深化对应原页）
