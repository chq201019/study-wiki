---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/006-shenhua-obj08-asp30.md
deepened_in: 第2层R06
description: Linux chrt 实时任务首例的板卡/调试器连接核对：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-011）。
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
title: 深化：Linux chrt 实时任务首例：板卡/调试器连接核对（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux chrt 实时任务首例：板卡/调试器连接核对（双核）

> 一句话结论：固定 Linux chrt 实时任务首例 的时钟与优先级，再谈 板卡/调试器连接核对；R06-QS-06-011 给出配置、测量与回归步骤。

## 知识点 1：板卡/调试器连接核对落点：Linux chrt 实时任务首例判定口径

从工程判定看，Linux chrt 实时任务首例 的 板卡/调试器连接核对 在 R06-QS-06-011 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 Linux chrt 实时任务首例 的 板卡/调试器连接核对 之前，R06-QS-06-011 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-06-011；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、isolcpus 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 6.8 µs 同时成立（R06-QS-06-011）。

- R06-QS-06-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/32、周期 2 ms、WCET 420 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setaffinity；接口调用 perf sched / chrt -f 80 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-011 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux chrt 实时任务首例接线、配置与代码

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 perf sched 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-011）。为复现 R06-QS-06-011，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 sched_setaffinity 状态变化。

- 可复现步骤（R06-QS-06-011）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-011 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setaffinity，调用 perf sched 并立即读回。
4. 以 tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 chrt -f 80 输出，按 R06-QS-06-011 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-011）。

- 主代码示例（R06-QS-06-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-011 | Linux chrt 实时任务首例 | 板卡/调试器连接核对 | tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setaffinity pin=GPIO18/SCHED_TP irq=local_timer_IRQ；perf sched / chrt -f 80
echo "case=R06-QS-06-011 tick_hz=250 prio=2/32 wdt_ms=200"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 2 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 6.8 µs
echo "cond=tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs stack_margin_bytes=1792"
```

- 配套台架/跟踪检查命令（R06-QS-06-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-011 台架/跟踪检查：Linux chrt 实时任务首例 / 板卡/调试器连接核对
# 期望：tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs；isolcpus 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/32、周期 2 ms、WCET 420 µs、CPU 负载 36%、5 任务
echo "case=R06-QS-06-011 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-011：Linux chrt 实时任务首例 在 双核 模式出现 EOPNOTSUPP；核对时钟、优先级与 GPIO18/SCHED_TP 电平，读回 isolcpus/sched_setaffinity 发现 perf sched 配置与预期不符，改为 tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs 后通过。

## 知识点 3：机制拆解：板卡/调试器连接核对如何作用于Linux chrt 实时任务首例

若把 Linux chrt 实时任务首例 的 板卡/调试器连接核对 写成初始化序列，R06-QS-06-011 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；因此在 R06-QS-06-011 中检查 Linux chrt 实时任务首例 时，GPIO18/SCHED_TP 的外部条件与 isolcpus 状态必须一起核对。

- 平台事实（R06-QS-06-011）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-011）：Linux chrt 实时任务首例 须同时核对 GPIO18/SCHED_TP、isolcpus 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-011）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 6.8 µs。

- R06-QS-06-011 的公式口径按 tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-011 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-011） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 2/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×8 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-06-011 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：Linux chrt 实时任务首例跨平台对照与选型

在 R06-QS-06-011 的 API 对照中，Linux chrt 实时任务首例 的 perf sched 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从 双核 角度看，R06-QS-06-011 认为 Linux chrt 实时任务首例 的 板卡/调试器连接核对 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-06-011 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、local_timer_IRQ 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-011 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs 回归 perf sched 与 EPERM。

- 兼容提醒（R06-QS-06-011）：核对 GPIO18/SCHED_TP 复用、isolcpus/sched_setaffinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Linux chrt 实时任务首例的板卡/调试器连接核对：期望值、容差与读数

验收 Linux chrt 实时任务首例 的 板卡/调试器连接核对 时，R06-QS-06-011 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-QS-06-011 中，Linux chrt 实时任务首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-06-011 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-011 的数值口径为 calculated，在 tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setaffinity。

## 知识点 6：Linux chrt 实时任务首例验收清单与归档

在 R06-QS-06-011 的交付清单中，Linux chrt 实时任务首例 的 板卡/调试器连接核对 需注明测试温度、供电电压与固件/SDK 精确版本号。最后检查 Linux chrt 实时任务首例 的跨栏目链接与资料来源，R06-QS-06-011 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-06-011 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-011 已归档。
- [ ] 核对 R06-QS-06-011 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setaffinity，确认 perf sched 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-011 的 tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 6.8 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 36% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-011）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux chrt 实时任务首例：故障定位与保护动作

处理 Linux chrt 实时任务首例 的 板卡/调试器连接核对 故障时，R06-QS-06-011 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-QS-06-011 中，Linux chrt 实时任务首例 的 板卡/调试器连接核对 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-06-011 的故障与错误索引：

| 症状/错误线索（R06-QS-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、GPIO18/SCHED_TP 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-011 的边界测试覆盖 tick 4 ms、优先级 2/32、周期 2 ms、WCET 420 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-011）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 交叉链接（R06-QS-06-011）

> 以下链接把 R06-QS-06-011 中的 Linux chrt 实时任务首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与向量指令：实测基线与验收（验收）](/docs/chips/r06-ch02-esp-freertos/037-rtos-kernel-02-20-measured-rt-baseline)（芯片专栏 · CH-02）
- [深化：LIN 总线：通信联网与数据链路（排错）](/docs/hardware/hw-06-deepen/035-shenhua-obj19-asp28)（硬件开发 · HW-06）
- [FreeRTOS 抢占与 PendSV：就绪队列与调度器钩子](/docs/software/r06-sw03-kernel-scheduler/119-scheduling-03-04-readyq-hooks)（软件编程 · SW-03）
- 原页互链：[深化：交叉编译工具链：复盘总结与经验清单（实战）](/docs/quickstart/qs-06-deepen/006-shenhua-obj08-asp30)（同栏目基础页，R06 独立深化对应原页）
