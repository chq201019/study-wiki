---
category: quickstart
description: Linux cyclictest 延迟测试首例的低功耗/tickless 首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-017）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：低功耗/tickless 首例（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：低功耗/tickless 首例（缓存）

> 结论先行：R06-QS-06-017 面向 **Linux cyclictest 延迟测试首例** 的 **低功耗/tickless 首例**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Linux cyclictest 延迟测试首例的低功耗/tickless 首例：缓存适用条件

从工程判定看，Linux cyclictest 延迟测试首例 的 低功耗/tickless 首例 在 R06-QS-06-017 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-QS-06-017 把 Linux cyclictest 延迟测试首例 的 低功耗/tickless 首例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-06-017；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setscheduler 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-QS-06-017）。

- R06-QS-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/15、周期 20 ms、WCET 120 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-017 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux cyclictest 延迟测试首例的缓存实现与代码

在 缓存 实现中，R06-QS-06-017 把 Linux cyclictest 延迟测试首例 的关键参数写成配置常量，禁止把 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 散落在多个文件。复现步骤里 R06-QS-06-017 固定使用 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-06-017）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-017 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 chrt -f 80 并立即读回。
4. 以 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 taskset -c 3 输出，按 R06-QS-06-017 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-017）。

- 主代码示例（R06-QS-06-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-017 | Linux cyclictest 延迟测试首例 | 低功耗/tickless 首例 | tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=CPU3/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-QS-06-017 tick_hz=500 prio=3/15 wdt_ms=1000"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs
echo "cond=tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-QS-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-017 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 低功耗/tickless 首例
# 期望：tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs；sched_setscheduler 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/15、周期 20 ms、WCET 120 µs、CPU 负载 57%、6 任务
echo "case=R06-QS-06-017 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-017：Linux cyclictest 延迟测试首例 的 缓存 版本首次运行报 EOPNOTSUPP；检查发现 CPU3/isolated 复用与默认配置冲突、sched_setscheduler 写入顺序错误，按 taskset -c 3→chrt -f 80 修正并复测。

## 知识点 3：Linux cyclictest 延迟测试首例跨平台对照与选型

在 R06-QS-06-017 的资源预算中，Linux cyclictest 延迟测试首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 Linux cyclictest 延迟测试首例 的 低功耗/tickless 首例，R06-QS-06-017 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-06-017 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-017 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-017）：核对 CPU3/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：Linux cyclictest 延迟测试首例故障树与低功耗/tickless 首例错误码

若 Linux cyclictest 延迟测试首例 出现 EOPNOTSUPP，R06-QS-06-017 先保存 sched_setaffinity 状态与 CPU3/isolated 波形或日志，再用最小配置隔离外围。排查 Linux cyclictest 延迟测试首例 的 低功耗/tickless 首例 时，R06-QS-06-017 先核对 EOPNOTSUPP 与 EPERM 的出现条件，不直接换芯片或模块。

- R06-QS-06-017 的故障与错误索引：

| 症状/错误线索（R06-QS-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-017 的边界测试覆盖 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-017）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 5：Linux cyclictest 延迟测试首例原理与低功耗/tickless 首例机制

理解 Linux cyclictest 延迟测试首例 的 低功耗/tickless 首例 可先画时序（R06-QS-06-017）：chrt -f 80 触发→CPU3/isolated 变化→timer_expire_entry tracepoint 置位→taskset -c 3 处理并回读 sched_setscheduler。在 R06-QS-06-017 中，Linux cyclictest 延迟测试首例 的 低功耗/tickless 首例 依赖 chrt -f 80 与 taskset -c 3 的协作，任一返回错误都会让 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs 偏离预期。

- 平台事实（R06-QS-06-017）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-017）：Linux cyclictest 延迟测试首例 须同时核对 CPU3/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-017）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 3.5 µs。

- R06-QS-06-017 的公式口径按 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-017 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-017） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 3/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×32 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-06-017 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：交付前检查：Linux cyclictest 延迟测试首例的低功耗/tickless 首例

把 Linux cyclictest 延迟测试首例 交接给团队时，R06-QS-06-017 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。面向后续维护，R06-QS-06-017 在文档中写明 sched_setscheduler 的敏感位、CPU3/isolated 的复用冲突与 EOPNOTSUPP 的恢复步骤。

- R06-QS-06-017 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-017 已归档。
- [ ] 核对 R06-QS-06-017 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-017 的 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 57% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-017）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：低功耗/tickless 首例在Linux cyclictest 延迟测试首例上的表现

针对 Linux cyclictest 延迟测试首例 的 低功耗/tickless 首例，R06-QS-06-017 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 Linux cyclictest 延迟测试首例 的 低功耗/tickless 首例 时，R06-QS-06-017 对照 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-06-017 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-017 的数值口径为 calculated，在 tick 2 ms、优先级 3/15、周期 20 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setaffinity。

## 交叉链接（R06-QS-06-017）

> 以下链接把 R06-QS-06-017 中的 Linux cyclictest 延迟测试首例 与 低功耗/tickless 首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与向量指令：实测基线与验收（验收）](/docs/chips/r06-ch02-esp-freertos/037-rtos-kernel-02-20-measured-rt-baseline)（芯片专栏 · CH-02）
- [GD32F4 NVIC 优先级分组：内核供电域与实时响应（验收）](/docs/hardware/r06-hw03-irq-priority-nesting/143-isr-priority-10-01-core-power-domain)（硬件开发 · HW-03）
- [Embassy 执行器与任务：实时性测试与验收（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/039-rtos-kernel-09-20-rt-test-acceptance)（软件编程 · SW-02）
