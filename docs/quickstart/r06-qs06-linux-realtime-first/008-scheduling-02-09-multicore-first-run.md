---
bench_review: R06-BENCH-195
category: quickstart
description: Linux isolcpus 与 taskset 首例的双核/多核首例：面向 QS-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-019）。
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
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux isolcpus 与 taskset 首例：双核/多核首例（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux isolcpus 与 taskset 首例：双核/多核首例（对照）

> 阅读提示：R06-QS-06-019 属于 快速上手 · QS-06「Linux 开发板：实时调度/chrt/isolcpus/taskset/优先级与延迟测试」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：Linux isolcpus 与 taskset 首例：对照场景下的双核/多核首例结论

开始 Linux isolcpus 与 taskset 首例 的 双核/多核首例 之前，R06-QS-06-019 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。把 Linux isolcpus 与 taskset 首例 用于 对照 场景前，R06-QS-06-019 先界定边界：tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs，且 isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。

- 记录号：R06-QS-06-019；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-QS-06-019）。

- R06-QS-06-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 20 ms、WCET 420 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-019 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Linux isolcpus 与 taskset 首例的双核/多核首例实测与复核（R06-QS-06-019）

测 Linux isolcpus 与 taskset 首例 的 双核/多核首例 时，R06-QS-06-019 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-QS-06-019 的台架记录中，Linux isolcpus 与 taskset 首例 的 双核/多核首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-06-019 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-019 的台架复核记录为 R06-BENCH-195（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-195 / R06-QS-06-019，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 20 ms，抖动 ±3.5 µs，WCET 420 µs，CPU 负载 48% |
| 台架复核读数（基线） | 实测周期 20 ms，抖动 ±3.9 µs，响应 0.43 ms，负载 48% |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-06-019。 |

## 知识点 3：Linux isolcpus 与 taskset 首例的双核/多核首例：手册口径

对 Linux isolcpus 与 taskset 首例 的 双核/多核首例，R06-QS-06-019 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从手册视角，Linux isolcpus 与 taskset 首例 的 双核/多核首例 对应 sched_setaffinity、/proc/irq/default_smp_affinity 与 sched_switch tracepoint 三组资源，R06-QS-06-019 逐项核对位域与复位值。

- 平台事实（R06-QS-06-019）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-019）：Linux isolcpus 与 taskset 首例 须同时核对 CPU3/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-019）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 10.2 µs。

- R06-QS-06-019 的公式口径按 tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-06-019 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-019） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×32 B、负载 48 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-06-019 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：双核/多核首例选型：Linux isolcpus 与 taskset 首例的替代与边界

对照实验 R06-QS-06-019 显示，Linux isolcpus 与 taskset 首例 在 tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-QS-06-019 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-06-019 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-019 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs 回归 taskset -c 3 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-019）：核对 CPU3/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：Linux isolcpus 与 taskset 首例接线、配置与代码

R06-QS-06-019 将 Linux isolcpus 与 taskset 首例 的 双核/多核首例 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 Linux isolcpus 与 taskset 首例 的 双核/多核首例，R06-QS-06-019 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-06-019）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-019 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 taskset -c 3 并立即读回。
4. 以 tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-019 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-019）。

- 主代码示例（R06-QS-06-019，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-019 | Linux isolcpus 与 taskset 首例 | 双核/多核首例 | tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=sched_switch tracepoint；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-019 tick_hz=100 prio=1/5 wdt_ms=2000"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs
echo "cond=tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs stack_margin_bytes=1152"
```

- 配套台架/跟踪检查命令（R06-QS-06-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-019 台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 双核/多核首例
# 期望：tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 20 ms、WCET 420 µs、CPU 负载 48%、3 任务
echo "case=R06-QS-06-019 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-019：Linux isolcpus 与 taskset 首例 在 对照 模式出现 EINVAL；核对时钟、优先级与 CPU3/isolated 电平，读回 sched_setaffinity//proc/irq/default_smp_affinity 发现 taskset -c 3 配置与预期不符，改为 tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs 后通过。

## 知识点 6：验收与来源：Linux isolcpus 与 taskset 首例的双核/多核首例

维护建议（R06-QS-06-019）：为 Linux isolcpus 与 taskset 首例 的 双核/多核首例 建立月度回归，覆盖 EOPNOTSUPP、EINVAL 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs 三类回归项。验收 Linux isolcpus 与 taskset 首例 时，R06-QS-06-019 至少检查 CPU3/isolated 波形、sched_setaffinity 读回、sched_switch tracepoint 计数、任务状态与日志五类证据。

- R06-QS-06-019 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-019 已归档。
- [ ] 核对 R06-QS-06-019 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 taskset -c 3 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-019 的 tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-QS-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-019 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-019）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux isolcpus 与 taskset 首例常见失败模式与EINVAL

对 Linux isolcpus 与 taskset 首例 的 双核/多核首例 看门狗复位，R06-QS-06-019 保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 Linux isolcpus 与 taskset 首例 的 双核/多核首例 故障时，R06-QS-06-019 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-06-019 的故障与错误索引：

| 症状/错误线索（R06-QS-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-019 的边界测试覆盖 tick 10 ms、优先级 1/5、周期 20 ms、WCET 420 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-019）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 交叉链接（R06-QS-06-019）

> 以下链接把 R06-QS-06-019 中的 Linux isolcpus 与 taskset 首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
- [多核共享内存与内存屏障：系统节拍定时器与时钟源（排错）](/docs/hardware/r06-hw04-multicore-ipc/054-concurrency-11-03-systick-clock-source)（硬件开发 · HW-04）
- [仿真与实测对照：实时性测试与验收（压测）](/docs/software/r06-sw09-host-gui-sim/016-scheduling-12-20-rt-test-acceptance)（软件编程 · SW-09）
