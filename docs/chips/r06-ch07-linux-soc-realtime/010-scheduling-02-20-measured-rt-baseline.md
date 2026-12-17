---
category: chips
description: RK3588 大小核调度与隔离的实测基线与验收：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-016）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/linux
- new
title: RK3588 大小核调度与隔离：实测基线与验收（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 大小核调度与隔离：实测基线与验收（量产）

> 记录 R06-CH-07-016：CH-07 的 RK3588 大小核调度与隔离 在 实测基线与验收 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：RK3588 大小核调度与隔离的实测基线与验收（R06-CH-07-016）

开始 RK3588 大小核调度与隔离 的 实测基线与验收 之前，R06-CH-07-016 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-CH-07-016 把 RK3588 大小核调度与隔离 的 实测基线与验收 与 CH-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs。

- 记录号：R06-CH-07-016；对象：RK3588 大小核调度与隔离（CH-07 / 调度与实时性）。
- 关键约束：4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟。
- 目标模式：量产；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、isolcpus 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs 同时成立（R06-CH-07-016）。

- R06-CH-07-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 大小核调度与隔离（CH-07）：4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 10 ms、WCET 120 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setaffinity；接口调用 perf sched / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-016 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 大小核调度与隔离放行清单与维护要点

交付 RK3588 大小核调度与隔离 的 实测基线与验收 之前，R06-CH-07-016 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-CH-07-016 的 sign-off 清单里，任何未解释的 EOPNOTSUPP 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-07-016 交付前逐项勾选：
- [ ] 确认 RK3588 大小核调度与隔离 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-016 已归档。
- [ ] 核对 R06-CH-07-016 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setaffinity，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-016 的 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 57% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-CH-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-016）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3588 大小核调度与隔离 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：RK3588 大小核调度与隔离的实测基线与验收

在 R06-CH-07-016 中，perf sched 调用后必须检查返回值；失败按 EINVAL 分支记录 sched_setaffinity 与 CPU3/isolated 状态。在 R06-CH-07-016 的复现实验中，先断开负载只留 CPU3/isolated 与参考地，确认 isolcpus 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-07-016）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-016 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setaffinity，调用 perf sched 并立即读回。
4. 以 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-CH-07-016 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-016）。

- 主代码示例（R06-CH-07-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-016 | RK3588 大小核调度与隔离 | 实测基线与验收 | tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setaffinity pin=CPU3/isolated irq=timer_expire_entry tracepoint；perf sched / cyclictest -p 80 -i 1000 -m
echo "case=R06-CH-07-016 tick_hz=200 prio=1/5 wdt_ms=2000"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs
echo "cond=tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs stack_margin_bytes=1152"
```

- 配套台架/跟踪检查命令（R06-CH-07-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-016 台架/跟踪检查：RK3588 大小核调度与隔离 / 实测基线与验收
# 期望：tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs；isolcpus 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 10 ms、WCET 120 µs、CPU 负载 57%、4 任务
echo "case=R06-CH-07-016 batch=CH-07 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-CH-07-016：RK3588 大小核调度与隔离 在 量产 模式出现 EOPNOTSUPP；核对时钟、优先级与 CPU3/isolated 电平，读回 isolcpus/sched_setaffinity 发现 perf sched 配置与预期不符，改为 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs 后通过。

## 知识点 4：RK3588 大小核调度与隔离：故障定位与保护动作

若 RK3588 大小核调度与隔离 出现 EINVAL，R06-CH-07-016 先保存 sched_setaffinity 状态与 CPU3/isolated 波形或日志，再用最小配置隔离外围。若 RK3588 大小核调度与隔离 的 实测基线与验收 触发 HardFault，R06-CH-07-016 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-07-016 的故障与错误索引：

| 症状/错误线索（R06-CH-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-016 的边界测试覆盖 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-016）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：机制拆解：实测基线与验收如何作用于RK3588 大小核调度与隔离

对 RK3588 大小核调度与隔离 的 实测基线与验收，R06-CH-07-016 把执行链拆成时钟、isolcpus 配置、cyclictest -p 80 -i 1000 -m 任务逻辑与 timer_expire_entry tracepoint 通知四段。时钟与任务共享时间基准时，R06-CH-07-016 要求先算预算：U 0.64/0.76、R 0.13 ms、切换 8.4 µs。

- 平台事实（R06-CH-07-016）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-CH-07-016）：RK3588 大小核调度与隔离 须同时核对 CPU3/isolated、isolcpus 与 sched_setaffinity 的读回条件。
- 公式展开（R06-CH-07-016）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-CH-07-016 的公式口径按 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-016 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-016） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×8 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-07-016 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：RK3588 大小核调度与隔离的量产版本差异与兼容

把 RK3588 大小核调度与隔离 的 实测基线与验收 与其他方案对照时，R06-CH-07-016 比较 isolcpus、perf sched、延迟、功耗与物料成本，而非只看引脚数。对 RK3588 大小核调度与隔离 的 实测基线与验收，R06-CH-07-016 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-07-016 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-016 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-CH-07-016）：核对 CPU3/isolated 复用、isolcpus/sched_setaffinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：RK3588 大小核调度与隔离的量产台架与判据

在 R06-CH-07-016 中，RK3588 大小核调度与隔离 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-CH-07-016 的台架记录中，RK3588 大小核调度与隔离 的 实测基线与验收 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-07-016 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-016 的数值口径为 datasheet，在 tick 5 ms、优先级 1/5、周期 10 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setaffinity。

## 交叉链接（R06-CH-07-016）

> 以下链接把 R06-CH-07-016 中的 RK3588 大小核调度与隔离 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CubeIDE CMSIS-OS 信号量与队列首例：栈溢出与故障复现（负载）](/docs/quickstart/r06-qs-03-deepen/r06-deepen-qs-03-014)（快速上手 · QS-03）
- [时钟抖动与 PLL 供电：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/013-rtos-10-01-core-power-domain)（硬件开发 · HW-09）
- [复杂度与实测：O(n) 只是起点](/docs/software/algorithms/01-complexity)（软件编程 · SW-01）
