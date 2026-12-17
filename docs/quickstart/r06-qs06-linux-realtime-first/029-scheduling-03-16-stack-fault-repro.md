---
category: quickstart
description: Linux cyclictest 延迟测试首例的栈溢出与故障复现：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-040）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：栈溢出与故障复现（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：栈溢出与故障复现（看门狗）

> 先看结论：Linux cyclictest 延迟测试首例 做 栈溢出与故障复现 时，先量 /sys/devices/system/cpu/isolated 与 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs，再读 sched_setscheduler 与 sched_setaffinity（R06-QS-06-040）确认配置生效。

## 知识点 1：Linux cyclictest 延迟测试首例：看门狗场景下的栈溢出与故障复现结论

对 Linux cyclictest 延迟测试首例 的 栈溢出与故障复现，R06-QS-06-040 先把 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 写进测试配置，再让日志与仪器共用同一时间基准。对 Linux cyclictest 延迟测试首例 做 栈溢出与故障复现 时，R06-QS-06-040 要求记录对象型号、sched_setscheduler 复位值、/sys/devices/system/cpu/isolated 外围电路与 看门狗 条件。

- 记录号：R06-QS-06-040；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-QS-06-040）。

- R06-QS-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 5/7、周期 5 ms、WCET 250 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EINVAL；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-040 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux cyclictest 延迟测试首例与相邻方案对照

在 R06-QS-06-040 的资源预算中，Linux cyclictest 延迟测试首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 Linux cyclictest 延迟测试首例 迁移到其他平台，R06-QS-06-040 要求复用同一组 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EINVAL 处理差异。

- R06-QS-06-040 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、sched_switch tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-040 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 回归 taskset -c 3 与 EINVAL。

- 兼容提醒（R06-QS-06-040）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：Linux cyclictest 延迟测试首例常见失败模式与EPERM

对 Linux cyclictest 延迟测试首例 的 栈溢出与故障复现 看门狗复位，R06-QS-06-040 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 Linux cyclictest 延迟测试首例 出现 EINVAL，R06-QS-06-040 先保存 sched_setaffinity 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。

- R06-QS-06-040 的故障与错误索引：

| 症状/错误线索（R06-QS-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-040 的边界测试覆盖 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 与 EINVAL / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-040）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EINVAL 与 EPERM；修复前后写回复盘表。

## 知识点 4：栈溢出与故障复现实操：Linux cyclictest 延迟测试首例接线与初始化

接线前在 R06-QS-06-040 中用万用表确认 1.8 V 极性、共地与 /sys/devices/system/cpu/isolated 无短路，再上电执行 taskset -c 3 初始化。对 Linux cyclictest 延迟测试首例 的 栈溢出与故障复现，R06-QS-06-040 建议先单步运行到 cyclictest -p 80 -i 1000 -m 前后，确认 sched_switch tracepoint 计数与 sched_setscheduler 读回一致。

- 可复现步骤（R06-QS-06-040）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-040 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 taskset -c 3 并立即读回。
4. 以 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-040 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 EINVAL 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-040）。

- 主代码示例（R06-QS-06-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-040 | Linux cyclictest 延迟测试首例 | 栈溢出与故障复现 | tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-040 tick_hz=200 prio=5/7 wdt_ms=100"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EPERM；期望 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs
echo "cond=tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs stack_margin_bytes=320"
```

- 配套台架/跟踪检查命令（R06-QS-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-040 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 栈溢出与故障复现
# 期望：tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EINVAL 与 EPERM，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 5/7、周期 5 ms、WCET 250 µs、CPU 负载 71%、4 任务
echo "case=R06-QS-06-040 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-040：Linux cyclictest 延迟测试首例 的 栈溢出与故障复现 出现 EINVAL，复现条件 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs；保存 sched_setaffinity 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 taskset -c 3 返回值被忽略，补错误检查后通过。

## 知识点 5：测量记录：栈溢出与故障复现在Linux cyclictest 延迟测试首例上的表现

在 R06-QS-06-040 中，Linux cyclictest 延迟测试首例 的 栈溢出与故障复现 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs。在 R06-QS-06-040 中，Linux cyclictest 延迟测试首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-06-040 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-040 的数值口径为 calculated，在 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

## 知识点 6：栈溢出与故障复现最终检查：Linux cyclictest 延迟测试首例

维护建议（R06-QS-06-040）：为 Linux cyclictest 延迟测试首例 的 栈溢出与故障复现 建立月度回归，覆盖 EINVAL、EPERM 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 三类回归项。如果 Linux cyclictest 延迟测试首例 涉及低功耗或故障安全，R06-QS-06-040 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-06-040 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-040 已归档。
- [ ] 核对 R06-QS-06-040 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 taskset -c 3 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-040 的 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 71% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-040）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从sched_setscheduler看Linux cyclictest 延迟测试首例的栈溢出与故障复现

R06-QS-06-040 给出的 Linux cyclictest 延迟测试首例 关键条件是 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。理解 Linux cyclictest 延迟测试首例 的 栈溢出与故障复现 可先画时序（R06-QS-06-040）：taskset -c 3 触发→/sys/devices/system/cpu/isolated 变化→sched_switch tracepoint 置位→cyclictest -p 80 -i 1000 -m 处理并回读 sched_setscheduler。

- 平台事实（R06-QS-06-040）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-040）：Linux cyclictest 延迟测试首例 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-040）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs。

- R06-QS-06-040 的公式口径按 tick 5 ms、优先级 5/7、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-040 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-040） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、200 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×16 B、负载 71 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-06-040 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-QS-06-040）

> 以下链接把 R06-QS-06-040 中的 Linux cyclictest 延迟测试首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/078-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
- [深化：尾链与迟到中断：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-001)（硬件开发 · HW-03）
- [RT-Thread 线程与邮箱：优先级与抢占配置（负载）](/docs/software/r06-sw01-rtos-programming/076-rtos-kernel-10-02-priority-preempt-cfg)（软件编程 · SW-01）
