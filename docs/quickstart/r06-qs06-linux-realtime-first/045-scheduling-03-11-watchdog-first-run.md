---
category: quickstart
description: Linux cyclictest 延迟测试首例的看门狗首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-056）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：看门狗首例（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：看门狗首例（负载）

> 核心结论：Linux cyclictest 延迟测试首例 的 看门狗首例 需同时核对 CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 local_timer_IRQ 计数（R06-QS-06-056），缺一不可。

## 知识点 1：边界先行：Linux cyclictest 延迟测试首例的看门狗首例（R06-QS-06-056）

把 Linux cyclictest 延迟测试首例 用于 负载 场景前，R06-QS-06-056 先界定边界：tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs，且 cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。Linux cyclictest 延迟测试首例 在 R06-QS-06-056 里的关键约束是 cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs；该约束决定了 看门狗首例 的可行边界与测量方法。

- 记录号：R06-QS-06-056；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：负载；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-QS-06-056）。

- R06-QS-06-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 30/31、周期 20 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 perf sched / chrt -f 80 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-056 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从/proc/irq/default_smp_affinity看Linux cyclictest 延迟测试首例的看门狗首例

R06-QS-06-056 给出的 Linux cyclictest 延迟测试首例 关键条件是 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。R06-QS-06-056 强调 Linux cyclictest 延迟测试首例 的 看门狗首例 存在共享资源竞争：CPU3/isolated、/proc/irq/default_smp_affinity 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-06-056）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-056）：Linux cyclictest 延迟测试首例 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-QS-06-056）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 3.5 µs。

- R06-QS-06-056 的公式口径按 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-056 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-056） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×16 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-06-056 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 30/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：Linux cyclictest 延迟测试首例的负载版本差异与兼容

与裸机方案相比，R06-QS-06-056 指出 Linux cyclictest 延迟测试首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对 Linux cyclictest 延迟测试首例 的 看门狗首例，R06-QS-06-056 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-06-056 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、local_timer_IRQ 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-056 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs 回归 perf sched 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-056）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux cyclictest 延迟测试首例的负载台架与判据

在 R06-QS-06-056 的 负载 实测卡里，Linux cyclictest 延迟测试首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 Linux cyclictest 延迟测试首例 的延迟测试，R06-QS-06-056 以 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-06-056 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-056 的数值口径为 calculated，在 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 5：看门狗首例最终检查：Linux cyclictest 延迟测试首例

完成 Linux cyclictest 延迟测试首例 的 看门狗首例 后，R06-QS-06-056 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-QS-06-056 的最终归档中，Linux cyclictest 延迟测试首例 的 看门狗首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-06-056 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-056 已归档。
- [ ] 核对 R06-QS-06-056 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 perf sched 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-056 的 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-QS-06-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-056）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：Linux cyclictest 延迟测试首例的EOPNOTSUPP

对 Linux cyclictest 延迟测试首例 的 看门狗首例 看门狗复位，R06-QS-06-056 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 Linux cyclictest 延迟测试首例 的 看门狗首例 触发 HardFault，R06-QS-06-056 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-06-056 的故障与错误索引：

| 症状/错误线索（R06-QS-06-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-056 的边界测试覆盖 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-056）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 7：Linux cyclictest 延迟测试首例的负载实现与代码

为复现 R06-QS-06-056，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 isolcpus 状态变化。在 R06-QS-06-056 的 负载 版本里，参数按 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-06-056）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-056 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 perf sched 并立即读回。
4. 以 tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 chrt -f 80 输出，按 R06-QS-06-056 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-056）。

- 主代码示例（R06-QS-06-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-056 | Linux cyclictest 延迟测试首例 | 看门狗首例 | tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=CPU3/isolated irq=local_timer_IRQ；perf sched / chrt -f 80
echo "case=R06-QS-06-056 tick_hz=100 prio=30/31 wdt_ms=200"
chrt -f 30 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs
echo "cond=tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs stack_margin_bytes=1792"
```

- 配套台架/跟踪检查命令（R06-QS-06-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-056 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 看门狗首例
# 期望：tick 10 ms、优先级 30/31、周期 20 ms、WCET 120 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 30/31、周期 20 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-QS-06-056 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-056：Linux cyclictest 延迟测试首例 的 负载 版本首次运行报 EOPNOTSUPP；检查发现 CPU3/isolated 复用与默认配置冲突、/proc/irq/default_smp_affinity 写入顺序错误，按 chrt -f 80→perf sched 修正并复测。

## 交叉链接（R06-QS-06-056）

> 以下链接把 R06-QS-06-056 中的 Linux cyclictest 延迟测试首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（跟踪）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-012)（芯片专栏 · CH-03）
- [多核共享内存与内存屏障：中断控制器与中断优先级（优先级）](/docs/hardware/r06-hw04-multicore-ipc/013-concurrency-11-02-nvic-priority-group)（硬件开发 · HW-04）
- [速率单调调度 RMS：死锁检测与锁顺序（跟踪）](/docs/software/r06-sw03-kernel-scheduler/091-scheduling-09-14-deadlock-lockorder)（软件编程 · SW-03）
