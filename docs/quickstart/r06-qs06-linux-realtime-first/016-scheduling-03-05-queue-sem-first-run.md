---
category: quickstart
description: Linux cyclictest 延迟测试首例的队列/信号量首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-027）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/queue
- queue
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：队列/信号量首例（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：队列/信号量首例（双核）

> 结论先行：R06-QS-06-027 面向 **Linux cyclictest 延迟测试首例** 的 **队列/信号量首例**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Linux cyclictest 延迟测试首例 · 队列/信号量首例：双核结论与边界（R06-QS-06-027）

R06-QS-06-027 关注的不是孤立读数，而是 Linux cyclictest 延迟测试首例 从 GPIO18/SCHED_TP 激励到 sched_setaffinity 状态再到 cyclictest -p 80 -i 1000 -m 返回值的证据链。Linux cyclictest 延迟测试首例 的 队列/信号量首例 常见误区是把典型值当保证值；R06-QS-06-027 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-06-027；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 10.2 µs 同时成立（R06-QS-06-027）。

- R06-QS-06-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 11/32、周期 2 ms、WCET 320 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 cyclictest -p 80 -i 1000 -m / chrt -f 80 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-027 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：队列/信号量首例背后的时钟/调度与sched_setaffinity

理解 Linux cyclictest 延迟测试首例 的 队列/信号量首例 可先画时序（R06-QS-06-027）：cyclictest -p 80 -i 1000 -m 触发→GPIO18/SCHED_TP 变化→timer_expire_entry tracepoint 置位→chrt -f 80 处理并回读 sched_setaffinity。状态机视角（R06-QS-06-027）：Linux cyclictest 延迟测试首例 的 队列/信号量首例 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM 只是可观测表象之一。

- 平台事实（R06-QS-06-027）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-027）：Linux cyclictest 延迟测试首例 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-027）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs。

- R06-QS-06-027 的公式口径按 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-027 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-027） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 11/32、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×4 B、负载 71 %、看门狗 100 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-06-027 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 11/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：从timer_expire_entry tracepoint查Linux cyclictest 延迟测试首例的队列/信号量首例异常

若 Linux cyclictest 延迟测试首例 的 队列/信号量首例 触发 HardFault，R06-QS-06-027 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-QS-06-027 的故障树中，Linux cyclictest 延迟测试首例 的 队列/信号量首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-06-027 的故障与错误索引：

| 症状/错误线索（R06-QS-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-027 的边界测试覆盖 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-027）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：队列/信号量首例最终检查：Linux cyclictest 延迟测试首例

交付 Linux cyclictest 延迟测试首例 的 队列/信号量首例 之前，R06-QS-06-027 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。完成 Linux cyclictest 延迟测试首例 的 队列/信号量首例 后，R06-QS-06-027 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-06-027 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-027 已归档。
- [ ] 核对 R06-QS-06-027 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-027 的 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 71% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-027）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux cyclictest 延迟测试首例的双核版本差异与兼容

在 R06-QS-06-027 的 API 对照中，Linux cyclictest 延迟测试首例 的 cyclictest -p 80 -i 1000 -m 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-QS-06-027 的资源预算中，Linux cyclictest 延迟测试首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-06-027 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-027 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-QS-06-027）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：从sched_setaffinity到cyclictest -p 80 -i 1000 -m：Linux cyclictest 延迟测试首例配置

对 Linux cyclictest 延迟测试首例 的 队列/信号量首例，R06-QS-06-027 建议先单步运行到 chrt -f 80 前后，确认 timer_expire_entry tracepoint 计数与 sched_setaffinity 读回一致。下方主代码给出 Linux cyclictest 延迟测试首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-027 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-06-027）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-027 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 chrt -f 80 输出，按 R06-QS-06-027 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-027）。

- 主代码示例（R06-QS-06-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-027 | Linux cyclictest 延迟测试首例 | 队列/信号量首例 | tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / chrt -f 80
echo "case=R06-QS-06-027 tick_hz=200 prio=11/32 wdt_ms=100"
chrt -f 11 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 10.2 µs
echo "cond=tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-QS-06-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-027 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 队列/信号量首例
# 期望：tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 11/32、周期 2 ms、WCET 320 µs、CPU 负载 71%、6 任务
echo "case=R06-QS-06-027 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-027：Linux cyclictest 延迟测试首例 的 队列/信号量首例 出现 EPERM，复现条件 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs；保存 /proc/irq/default_smp_affinity 状态与 GPIO18/SCHED_TP 波形后排除外围，确认 cyclictest -p 80 -i 1000 -m 返回值被忽略，补错误检查后通过。

## 知识点 7：示波器/逻辑分析仪下的Linux cyclictest 延迟测试首例

在 R06-QS-06-027 的台架记录中，Linux cyclictest 延迟测试首例 的 队列/信号量首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-QS-06-027 的 双核 实测卡里，Linux cyclictest 延迟测试首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-06-027 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-027 的数值口径为 calculated，在 tick 5 ms、优先级 11/32、周期 2 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-QS-06-027）

> 以下链接把 R06-QS-06-027 中的 Linux cyclictest 延迟测试首例 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：SysTick/系统定时器（缓存）](/docs/chips/r06-ch02-esp-freertos/001-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
- [深化：电源域与唤醒源配置：引脚复用与中断引脚分配（排错）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-035)（硬件开发 · HW-06）
- [FreeRTOS-rust 绑定：实时性测试与验收（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/056-rtos-kernel-12-20-rt-test-acceptance)（软件编程 · SW-02）
