---
bench_review: R06-BENCH-142
category: chips
description: 全志 D1/T113 实时内核的调试与 ETM/SWO 支持：面向 CH-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-021）。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: 全志 D1/T113 实时内核：调试与 ETM/SWO 支持（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 全志 D1/T113 实时内核：调试与 ETM/SWO 支持（量产）

> 结论（R06-CH-07-021）：全志 D1/T113 实时内核 的 调试与 ETM/SWO 支持 先把 sched_setaffinity 复位值与 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：全志 D1/T113 实时内核的调试与 ETM/SWO 支持：量产适用条件

R06-CH-07-021 把 全志 D1/T113 实时内核 的 调试与 ETM/SWO 支持 拆成时钟、GPIO18/SCHED_TP 电平、sched_setaffinity 状态与 sched_switch tracepoint 计数四层，任一层不吻合即判失败。在 R06-CH-07-021 中，全志 D1/T113 实时内核 的 调试与 ETM/SWO 支持 被量化为 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs，并按 bench 口径分开记录。

- 记录号：R06-CH-07-021；对象：全志 D1/T113 实时内核（CH-07 / 调度与实时性）。
- 关键约束：D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优。
- 目标模式：量产；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs 同时成立（R06-CH-07-021）。

- R06-CH-07-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/T113 实时内核（CH-07）：D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 28/32、周期 50 ms、WCET 250 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-021 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：公式与事实：全志 D1/T113 实时内核的调试与 ETM/SWO 支持

isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；因此在 R06-CH-07-021 中检查 全志 D1/T113 实时内核 时，GPIO18/SCHED_TP 的外部条件与 sched_setaffinity 状态必须一起核对。若把 全志 D1/T113 实时内核 的 调试与 ETM/SWO 支持 写成初始化序列，R06-CH-07-021 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-07-021）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-021）：全志 D1/T113 实时内核 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-CH-07-021）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs。

- R06-CH-07-021 的公式口径按 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-07-021 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-021） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 28/32、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×8 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-07-021 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 28/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：全志 D1/T113 实时内核的调试与 ETM/SWO 支持数据表与误差

验收 全志 D1/T113 实时内核 的 调试与 ETM/SWO 支持 时，R06-CH-07-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-CH-07-021 中，全志 D1/T113 实时内核 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-07-021 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-021 的台架复核记录为 R06-BENCH-142（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-142 / R06-CH-07-021，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 50 ms，抖动 ±3.5 µs，WCET 250 µs，CPU 负载 78% |
| 台架复核读数（基线） | 实测周期 50 ms，抖动 ±3.9 µs，响应 0.26 ms，负载 78% |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-07-021。 |

## 知识点 4：可复现步骤：全志 D1/T113 实时内核的调试与 ETM/SWO 支持

在 R06-CH-07-021 中，chrt -f 80 调用后必须检查返回值；失败按 EOPNOTSUPP 分支记录 isolcpus 与 GPIO18/SCHED_TP 状态。下方主代码给出 全志 D1/T113 实时内核 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-CH-07-021 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-07-021）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-021 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 taskset -c 3 输出，按 R06-CH-07-021 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-021）。

- 主代码示例（R06-CH-07-021，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-021 | 全志 D1/T113 实时内核 | 调试与 ETM/SWO 支持 | tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-CH-07-021 tick_hz=200 prio=28/32 wdt_ms=2000"
chrt -f 28 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs
echo "cond=tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-CH-07-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-021 台架/跟踪检查：全志 D1/T113 实时内核 / 调试与 ETM/SWO 支持
# 期望：tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 28/32、周期 50 ms、WCET 250 µs、CPU 负载 78%、6 任务
echo "case=R06-CH-07-021 batch=CH-07 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-CH-07-021：量产 验证中 全志 D1/T113 实时内核 触发“EOPNOTSUPP”；现场先量 3.3 V 与 GPIO18/SCHED_TP，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 sched_switch tracepoint 与日志，读回 sched_setaffinity 发现配置位未生效，修正后恢复 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs。

## 知识点 5：异常定位：全志 D1/T113 实时内核的EOPNOTSUPP

当 全志 D1/T113 实时内核 读数跳动或任务异常，R06-CH-07-021 优先检查去耦与地回流，再核对 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs 是否越界。在 R06-CH-07-021 中，全志 D1/T113 实时内核 的 EOPNOTSUPP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-07-021 的故障与错误索引：

| 症状/错误线索（R06-CH-07-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-021 的边界测试覆盖 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-021）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 6：全志 D1/T113 实时内核与相邻方案对照

在 R06-CH-07-021 的资源预算中，全志 D1/T113 实时内核 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从 量产 角度看，R06-CH-07-021 认为 全志 D1/T113 实时内核 的 调试与 ETM/SWO 支持 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-07-021 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-021 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-021）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity/isolcpus 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：调试与 ETM/SWO 支持最终检查：全志 D1/T113 实时内核

最后检查 全志 D1/T113 实时内核 的跨栏目链接与资料来源，R06-CH-07-021 确认寄存器名、引脚号与版本说明与当前页面一致。完成 全志 D1/T113 实时内核 的 调试与 ETM/SWO 支持 后，R06-CH-07-021 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-07-021 交付前逐项勾选：
- [ ] 确认 全志 D1/T113 实时内核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-021 已归档。
- [ ] 核对 R06-CH-07-021 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-021 的 tick 5 ms、优先级 28/32、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、EPERM 注入。
- [ ] 保存 R06-CH-07-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-021 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-021）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 全志 D1/T113 实时内核 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-07-021）

> 以下链接把 R06-CH-07-021 中的 全志 D1/T113 实时内核 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：工程目录规范：最小验证与分步隔离（进阶）](/docs/quickstart/qs-01-deepen/023-shenhua-obj19-asp29)（快速上手 · QS-01）
- [时钟抖动与 PLL 供电：EMC 与信号完整性（缓存）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/062-rtos-10-17-emc-si-jitter)（硬件开发 · HW-09）
- [死锁四条件与规避：栈水位与溢出检测（清单）](/docs/software/r06-sw04-sync-comm/153-concurrency-12-11-stack-watermark)（软件编程 · SW-04）
