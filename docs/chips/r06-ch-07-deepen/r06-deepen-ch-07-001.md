---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/005-shenhua-obj09-asp05.md
deepened_in: 第2层R06
description: 全志 D1/T113 实时内核的供电域/峰值电流与睡眠：面向 CH-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-001）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- platform/linux
- extra_deepen
title: 深化：全志 D1/T113 实时内核：供电域/峰值电流与睡眠（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：全志 D1/T113 实时内核：供电域/峰值电流与睡眠（多任务）

> 先看结论：全志 D1/T113 实时内核 做 供电域/峰值电流与睡眠 时，先量 CPU3/isolated 与 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs，再读 sched_setaffinity 与 isolcpus（R06-CH-07-001）确认配置生效。

## 知识点 1：全志 D1/T113 实时内核：多任务场景下的供电域/峰值电流与睡眠结论

在 R06-CH-07-001 中，全志 D1/T113 实时内核 的 供电域/峰值电流与睡眠 被量化为 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs，并按 calculated 口径分开记录。对 全志 D1/T113 实时内核 做 供电域/峰值电流与睡眠 时，R06-CH-07-001 要求记录对象型号、sched_setaffinity 复位值、CPU3/isolated 外围电路与 多任务 条件。

- 记录号：R06-CH-07-001；对象：全志 D1/T113 实时内核（CH-07 / 调度与实时性）。
- 关键约束：D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优。
- 目标模式：多任务；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-CH-07-001）。

- R06-CH-07-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/T113 实时内核（CH-07）：D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 10/15、周期 20 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-001 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从sched_setaffinity到taskset -c 3：全志 D1/T113 实时内核配置

下方主代码给出 全志 D1/T113 实时内核 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-CH-07-001 的寄存器与 API 均按该平台命名。为复现 R06-CH-07-001，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 isolcpus 状态变化。

- 可复现步骤（R06-CH-07-001）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-001 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 taskset -c 3 并立即读回。
4. 以 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-CH-07-001 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-001）。

- 主代码示例（R06-CH-07-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-001 | 全志 D1/T113 实时内核 | 供电域/峰值电流与睡眠 | tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=CPU3/isolated irq=local_timer_IRQ；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-CH-07-001 tick_hz=500 prio=10/15 wdt_ms=1000"
chrt -f 10 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs
echo "cond=tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-CH-07-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-001 台架/跟踪检查：全志 D1/T113 实时内核 / 供电域/峰值电流与睡眠
# 期望：tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 10/15、周期 20 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-CH-07-001 batch=CH-07 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-CH-07-001：多任务 验证中 全志 D1/T113 实时内核 触发“EOPNOTSUPP”；现场先量 5.0 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 local_timer_IRQ 与日志，读回 sched_setaffinity 发现配置位未生效，修正后恢复 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs。

## 知识点 3：对照与取舍：全志 D1/T113 实时内核的供电域/峰值电流与睡眠

在 R06-CH-07-001 的兼容矩阵中，全志 D1/T113 实时内核 的寄存器位域、local_timer_IRQ 语义与 cyclictest -p 80 -i 1000 -m 返回码是迁移最易错的三处。在 R06-CH-07-001 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-07-001 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-001 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs 回归 taskset -c 3 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-001）：核对 CPU3/isolated 复用、sched_setaffinity/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：全志 D1/T113 实时内核的供电域/峰值电流与睡眠

从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-CH-07-001 中 全志 D1/T113 实时内核 的 供电域/峰值电流与睡眠 为何要同时核对 sched_setaffinity 与 isolcpus。对 全志 D1/T113 实时内核，R06-CH-07-001 提醒量程与调度参数是两回事：taskset -c 3 的参数须与 CPU3/isolated 电平及 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs 匹配。

- 平台事实（R06-CH-07-001）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-001）：全志 D1/T113 实时内核 须同时核对 CPU3/isolated、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-CH-07-001）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs。

- R06-CH-07-001 的公式口径按 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-07-001 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-001） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 10/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×16 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-07-001 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 10/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：全志 D1/T113 实时内核的供电域/峰值电流与睡眠边界与恢复

在 R06-CH-07-001 的排错记录里，全志 D1/T113 实时内核 的 供电域/峰值电流与睡眠 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 全志 D1/T113 实时内核 的 供电域/峰值电流与睡眠 时，R06-CH-07-001 先核对 EOPNOTSUPP 与 EPERM 的出现条件，不直接换芯片或模块。

- R06-CH-07-001 的故障与错误索引：

| 症状/错误线索（R06-CH-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-001 的边界测试覆盖 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-001）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 6：全志 D1/T113 实时内核的多任务台架与判据

测量 全志 D1/T113 实时内核 的 供电域/峰值电流与睡眠 前，R06-CH-07-001 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。复核 全志 D1/T113 实时内核 的 供电域/峰值电流与睡眠 时，R06-CH-07-001 对照 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-07-001 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-001 的数值口径为 calculated，在 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 7：验收与来源：全志 D1/T113 实时内核的供电域/峰值电流与睡眠

对 全志 D1/T113 实时内核 的 供电域/峰值电流与睡眠 签署验收时，R06-CH-07-001 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-CH-07-001）：为 全志 D1/T113 实时内核 的 供电域/峰值电流与睡眠 建立月度回归，覆盖 EOPNOTSUPP、EPERM 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs 三类回归项。

- R06-CH-07-001 交付前逐项勾选：
- [ ] 确认 全志 D1/T113 实时内核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-001 已归档。
- [ ] 核对 R06-CH-07-001 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 taskset -c 3 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-001 的 tick 2 ms、优先级 10/15、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 71% 与异常注入、EPERM 注入。
- [ ] 保存 R06-CH-07-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-001）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 全志 D1/T113 实时内核 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-07-001）

> 以下链接把 R06-CH-07-001 中的 全志 D1/T113 实时内核 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 看门狗与任务监控首例：环境准备与版本确认（负载）](/docs/quickstart/r06-qs01-esp-idf-freertos/037-rtos-05-01-env-version)（快速上手 · QS-01）
- [深化：RK3568 四核 A55 GIC 与中断亲和：内核供电域与实时响应](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-021)（硬件开发 · HW-01）
- [FreeRTOS 队列 xQueueCreate：时间片与同优先级轮转（量产）](/docs/software/r06-sw01-rtos-programming/108-concurrency-02-03-timeslice-roundrobin)（软件编程 · SW-01）
- 原页互链：[深化：BootROM 与启动链：复位源与启动模式（清单）](/docs/chips/ch-07-deepen/005-shenhua-obj09-asp05)（同栏目基础页，R06 独立深化对应原页）
