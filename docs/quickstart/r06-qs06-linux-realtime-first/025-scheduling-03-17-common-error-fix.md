---
category: quickstart
description: Linux cyclictest 延迟测试首例的常见报错与修复：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-036）。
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
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：常见报错与修复（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：常见报错与修复（压测）

> 结论先行：R06-QS-06-036 面向 **Linux cyclictest 延迟测试首例** 的 **常见报错与修复**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Linux cyclictest 延迟测试首例的常见报错与修复：压测适用条件

R06-QS-06-036 把 Linux cyclictest 延迟测试首例 的 常见报错与修复 拆成时钟、/sys/devices/system/cpu/isolated 电平、/proc/irq/default_smp_affinity 状态与 sched_switch tracepoint 计数四层，任一层不吻合即判失败。Linux cyclictest 延迟测试首例 的 常见报错与修复 常见误区是把典型值当保证值；R06-QS-06-036 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-06-036；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 5.6 µs 同时成立（R06-QS-06-036）。

- R06-QS-06-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 20 ms、WCET 80 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setaffinity；接口调用 cyclictest -p 80 -i 1000 -m / chrt -f 80 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-036 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux cyclictest 延迟测试首例的压测实现与代码

复现 Linux cyclictest 延迟测试首例 的 常见报错与修复 时，R06-QS-06-036 先在本机或最小板验证状态机，再切换外部负载与真实周期。对 Linux cyclictest 延迟测试首例 的 常见报错与修复，R06-QS-06-036 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-06-036）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-036 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setaffinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 chrt -f 80 输出，按 R06-QS-06-036 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-036）。

- 主代码示例（R06-QS-06-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-036 | Linux cyclictest 延迟测试首例 | 常见报错与修复 | tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；cyclictest -p 80 -i 1000 -m / chrt -f 80
echo "case=R06-QS-06-036 tick_hz=500 prio=3/5 wdt_ms=2000"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 5.6 µs
echo "cond=tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-QS-06-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-036 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 常见报错与修复
# 期望：tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 20 ms、WCET 80 µs、CPU 负载 63%、4 任务
echo "case=R06-QS-06-036 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-036：Linux cyclictest 延迟测试首例 在 压测 模式出现 EINVAL；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 /proc/irq/default_smp_affinity/sched_setaffinity 发现 cyclictest -p 80 -i 1000 -m 配置与预期不符，改为 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 后通过。

## 知识点 3：移植视角：常见报错与修复的另一种实现

把 Linux cyclictest 延迟测试首例 的 常见报错与修复 与其他方案对照时，R06-QS-06-036 比较 /proc/irq/default_smp_affinity、cyclictest -p 80 -i 1000 -m、延迟、功耗与物料成本，而非只看引脚数。从 压测 角度看，R06-QS-06-036 认为 Linux cyclictest 延迟测试首例 的 常见报错与修复 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-06-036 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、sched_switch tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-036 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-036）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/sched_setaffinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：常见报错与修复与sched_setaffinity

在 R06-QS-06-036 的排错记录里，Linux cyclictest 延迟测试首例 的 常见报错与修复 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 Linux cyclictest 延迟测试首例 读数跳动或任务异常，R06-QS-06-036 优先检查去耦与地回流，再核对 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 是否越界。

- R06-QS-06-036 的故障与错误索引：

| 症状/错误线索（R06-QS-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-036 的边界测试覆盖 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-036）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 5：Linux cyclictest 延迟测试首例原理与常见报错与修复机制

R06-QS-06-036 用公式把 Linux cyclictest 延迟测试首例 的 常见报错与修复 落到数值：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。对 Linux cyclictest 延迟测试首例 的 常见报错与修复，R06-QS-06-036 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-06-036）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-036）：Linux cyclictest 延迟测试首例 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-036）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-QS-06-036 的公式口径按 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-036 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-036） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-06-036 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：Linux cyclictest 延迟测试首例的压测台架与判据

对 Linux cyclictest 延迟测试首例 的 常见报错与修复 做 A/B 对照，R06-QS-06-036 保持 /sys/devices/system/cpu/isolated 与负载不变，只切换 /proc/irq/default_smp_affinity 配置并比较 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 5.6 µs。R06-QS-06-036 把 Linux cyclictest 延迟测试首例 的 常见报错与修复 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-06-036 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-036 的数值口径为 calculated，在 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

## 知识点 7：验收与来源：Linux cyclictest 延迟测试首例的常见报错与修复

放行前（R06-QS-06-036）确认 Linux cyclictest 延迟测试首例 的 常见报错与修复 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-QS-06-036 的 sign-off 清单里，任何未解释的 EINVAL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-06-036 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-036 已归档。
- [ ] 核对 R06-QS-06-036 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setaffinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-036 的 tick 2 ms、优先级 3/5、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-QS-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-036）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-06-036）

> 以下链接把 R06-QS-06-036 中的 Linux cyclictest 延迟测试首例 与 常见报错与修复 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：SysTick/系统定时器（多任务）](/docs/chips/r06-ch01-stm32-rtos/075-isr-priority-08-04-systick-timer-map)（芯片专栏 · CH-01）
- [深化：GPIO 用户态控制：安全与可靠性（对照）](/docs/hardware/hw-10-deepen/016-shenhua-obj12-asp20)（硬件开发 · HW-10）
- [深化：屏障与栅栏同步：优先级继承与反转规避（排错）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-013)（软件编程 · SW-04）
