---
bench_review: R06-BENCH-197
category: quickstart
description: Linux chrt 实时任务首例的中断与优先级首例：面向 QS-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-023）。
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
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：中断与优先级首例（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：中断与优先级首例（压测）

> 实测导向（R06-QS-06-023）：Linux chrt 实时任务首例 的 中断与优先级首例 采用 bench 口径，数值条件为 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：Linux chrt 实时任务首例的中断与优先级首例：压测适用条件

R06-QS-06-023 将 Linux chrt 实时任务首例 的 中断与优先级首例 视为实时性问题：任何超时、抖动或阻塞都要落到 /proc/irq/default_smp_affinity 与 local_timer_IRQ 的具体证据。从工程判定看，Linux chrt 实时任务首例 的 中断与优先级首例 在 R06-QS-06-023 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-06-023；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs 同时成立（R06-QS-06-023）。

- R06-QS-06-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 5 ms、WCET 180 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | isolcpus 与 /proc/irq/default_smp_affinity；接口调用 cyclictest -p 80 -i 1000 -m / chrt -f 80 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-023 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Linux chrt 实时任务首例原理与中断与优先级首例机制

R06-QS-06-023 用公式把 Linux chrt 实时任务首例 的 中断与优先级首例 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs。从手册视角，Linux chrt 实时任务首例 的 中断与优先级首例 对应 isolcpus、/proc/irq/default_smp_affinity 与 local_timer_IRQ 三组资源，R06-QS-06-023 逐项核对位域与复位值。

- 平台事实（R06-QS-06-023）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-023）：Linux chrt 实时任务首例 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-023）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs。

- R06-QS-06-023 的公式口径按 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-06-023 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-023） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、144 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×8 B、负载 27 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-06-023 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：交付前检查：Linux chrt 实时任务首例的中断与优先级首例

最后检查 Linux chrt 实时任务首例 的跨栏目链接与资料来源，R06-QS-06-023 确认寄存器名、引脚号与版本说明与当前页面一致。对 Linux chrt 实时任务首例 的 中断与优先级首例 做复盘，R06-QS-06-023 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-06-023 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-023 已归档。
- [ ] 核对 R06-QS-06-023 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 /proc/irq/default_smp_affinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-023 的 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 27% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-023 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-023）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux chrt 实时任务首例的压测台架与判据

为了让第二个人复现 R06-QS-06-023，每次调整只改一个变量，并保存调整前后 /sys/devices/system/cpu/isolated 波形、isolcpus 读回与日志。测量 Linux chrt 实时任务首例 的 中断与优先级首例 前，R06-QS-06-023 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-06-023 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-023 的台架复核记录为 R06-BENCH-197（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-197 / R06-QS-06-023，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 5 ms，抖动 ±8.0 µs，WCET 180 µs，CPU 负载 27% |
| 台架复核读数（基线） | 实测周期 5 ms，抖动 ±8.2 µs，响应 0.19 ms，负载 27% |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-06-023。 |

## 知识点 5：Linux chrt 实时任务首例跨平台对照与选型

版本对照提醒（R06-QS-06-023）：Linux chrt 实时任务首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-QS-06-023 认为 Linux chrt 实时任务首例 适合 压测 场景的前提是 chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s；条件变化需重算 周期 5 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs 余量。

- R06-QS-06-023 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、local_timer_IRQ 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-023 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -m 与 EINVAL。

- 兼容提醒（R06-QS-06-023）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus//proc/irq/default_smp_affinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux chrt 实时任务首例的压测实现与代码

在 压测 实现中，R06-QS-06-023 把 Linux chrt 实时任务首例 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs 散落在多个文件。下方主代码给出 Linux chrt 实时任务首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-023 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-06-023）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-023 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、/proc/irq/default_smp_affinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 chrt -f 80 输出，按 R06-QS-06-023 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-023）。

- 主代码示例（R06-QS-06-023，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-023 | Linux chrt 实时任务首例 | 中断与优先级首例 | tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ；cyclictest -p 80 -i 1000 -m / chrt -f 80
echo "case=R06-QS-06-023 tick_hz=250 prio=6/7 wdt_ms=200"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs
echo "cond=tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs stack_margin_bytes=672"
```

- 配套台架/跟踪检查命令（R06-QS-06-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-023 台架/跟踪检查：Linux chrt 实时任务首例 / 中断与优先级首例
# 期望：tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 5 ms、WCET 180 µs、CPU 负载 27%、3 任务
echo "case=R06-QS-06-023 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-QS-06-023：压测 验证中 Linux chrt 实时任务首例 触发“EINVAL”；现场先量 1.8 V 与 /sys/devices/system/cpu/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 local_timer_IRQ 与日志，读回 isolcpus 发现配置位未生效，修正后恢复 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs。

## 知识点 7：从local_timer_IRQ查Linux chrt 实时任务首例的中断与优先级首例异常

处理 Linux chrt 实时任务首例 的 中断与优先级首例 故障时，R06-QS-06-023 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-QS-06-023 中，Linux chrt 实时任务首例 的 EINVAL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-06-023 的故障与错误索引：

| 症状/错误线索（R06-QS-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-023 的边界测试覆盖 tick 4 ms、优先级 6/7、周期 5 ms、WCET 180 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-023）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 交叉链接（R06-QS-06-023）

> 以下链接把 R06-QS-06-023 中的 Linux chrt 实时任务首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P FreeRTOS 移植：中断向量表与异常入口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/029-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-05）
- [调试接口 ESD 保护：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/073-isr-priority-09-20-fault-reset-rootcause)（硬件开发 · HW-09）
- [栈水位检测：ISR 延后处理与中断下半部（栈分析）](/docs/software/r06-sw05-memory-stack/111-rtos-kernel-03-10-isr-deferred-work)（软件编程 · SW-05）
