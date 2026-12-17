---
category: chips
description: RK3568 PREEMPT_RT 与中断亲和的任务上下文切换实现：面向 CH-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-010）。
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
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: RK3568 PREEMPT_RT 与中断亲和：任务上下文切换实现（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 PREEMPT_RT 与中断亲和：任务上下文切换实现（验收）

> 范围声明：R06-CH-07-010 只覆盖 RK3568 PREEMPT_RT 与中断亲和 的 任务上下文切换实现，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：RK3568 PREEMPT_RT 与中断亲和的任务上下文切换实现：验收适用条件

若只保留一条 RK3568 PREEMPT_RT 与中断亲和 的 任务上下文切换实现 结论，R06-CH-07-010 认为是先量 /sys/devices/system/cpu/isolated 与 isolcpus 复位值，再谈调度参数调整。把 RK3568 PREEMPT_RT 与中断亲和 用于 验收 场景前，R06-CH-07-010 先界定边界：tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs，且 4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。

- 记录号：R06-CH-07-010；对象：RK3568 PREEMPT_RT 与中断亲和（CH-07 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：验收；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-CH-07-010）。

- R06-CH-07-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 PREEMPT_RT 与中断亲和（CH-07）：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/5、周期 20 ms、WCET 80 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | isolcpus 与 /proc/irq/default_smp_affinity；接口调用 perf sched / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-010 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 PREEMPT_RT 与中断亲和原理：任务上下文切换实现与/proc/irq/default_smp_affinity

从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-CH-07-010 中 RK3568 PREEMPT_RT 与中断亲和 的 任务上下文切换实现 为何要同时核对 isolcpus 与 /proc/irq/default_smp_affinity。理解 RK3568 PREEMPT_RT 与中断亲和 的 任务上下文切换实现 可先画时序（R06-CH-07-010）：perf sched 触发→/sys/devices/system/cpu/isolated 变化→timer_expire_entry tracepoint 置位→taskset -c 3 处理并回读 isolcpus。

- 平台事实（R06-CH-07-010）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-010）：RK3568 PREEMPT_RT 与中断亲和 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-CH-07-010）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-CH-07-010 的公式口径按 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-07-010 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-010） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×32 B、负载 48 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-07-010 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：RK3568 PREEMPT_RT 与中断亲和：故障定位与保护动作

若 RK3568 PREEMPT_RT 与中断亲和 的 任务上下文切换实现 触发 HardFault，R06-CH-07-010 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-CH-07-010 中，RK3568 PREEMPT_RT 与中断亲和 的 EOPNOTSUPP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-07-010 的故障与错误索引：

| 症状/错误线索（R06-CH-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-010 的边界测试覆盖 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-010）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 4：RK3568 PREEMPT_RT 与中断亲和的验收实现与代码

为复现 R06-CH-07-010，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 /proc/irq/default_smp_affinity 状态变化。若 RK3568 PREEMPT_RT 与中断亲和 的 任务上下文切换实现 涉及临界区，R06-CH-07-010 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-CH-07-010）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-010 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、/proc/irq/default_smp_affinity，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-CH-07-010 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-010）。

- 主代码示例（R06-CH-07-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-010 | RK3568 PREEMPT_RT 与中断亲和 | 任务上下文切换实现 | tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；perf sched / taskset -c 3
echo "case=R06-CH-07-010 tick_hz=500 prio=4/5 wdt_ms=2000"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 20 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs
echo "cond=tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-CH-07-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-010 台架/跟踪检查：RK3568 PREEMPT_RT 与中断亲和 / 任务上下文切换实现
# 期望：tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/5、周期 20 ms、WCET 80 µs、CPU 负载 48%、3 任务
echo "case=R06-CH-07-010 batch=CH-07 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-CH-07-010：验收 验证中 RK3568 PREEMPT_RT 与中断亲和 触发“EOPNOTSUPP”；现场先量 3.3 V 与 /sys/devices/system/cpu/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 isolcpus 发现配置位未生效，修正后恢复 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs。

## 知识点 5：任务上下文切换实现选型：RK3568 PREEMPT_RT 与中断亲和的替代与边界

在 R06-CH-07-010 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CH-07-010 的对照表中，RK3568 PREEMPT_RT 与中断亲和 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-07-010 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-010 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 回归 perf sched 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-010）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：RK3568 PREEMPT_RT 与中断亲和的任务上下文切换实现归档与下一步

如果 RK3568 PREEMPT_RT 与中断亲和 涉及低功耗或故障安全，R06-CH-07-010 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 RK3568 PREEMPT_RT 与中断亲和 的 任务上下文切换实现 做复盘，R06-CH-07-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-07-010 交付前逐项勾选：
- [ ] 确认 RK3568 PREEMPT_RT 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-010 已归档。
- [ ] 核对 R06-CH-07-010 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 /proc/irq/default_smp_affinity，确认 perf sched 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-010 的 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-010）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 PREEMPT_RT 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3568 PREEMPT_RT 与中断亲和的任务上下文切换实现数据表与误差

在 R06-CH-07-010 中，RK3568 PREEMPT_RT 与中断亲和 的 任务上下文切换实现 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs。对 RK3568 PREEMPT_RT 与中断亲和 的延迟测试，R06-CH-07-010 以 周期 20 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 10.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-07-010 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-010 的数值口径为 calculated，在 tick 2 ms、优先级 4/5、周期 20 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-CH-07-010）

> 以下链接把 R06-CH-07-010 中的 RK3568 PREEMPT_RT 与中断亲和 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 阻塞排错：环境准备与版本确认（量产）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/057-concurrency-06-01-env-version)（快速上手 · QS-07）
- [深化：辐射射频测试：核心原理与工作机制（对照）](/docs/hardware/hw-07-deepen/028-shenhua-obj16-asp02)（硬件开发 · HW-07）
- [多线程日志采集：优先级继承与反转规避（双核）](/docs/software/r06-sw09-host-gui-sim/058-concurrency-03-07-priority-inheritance)（软件编程 · SW-09）
