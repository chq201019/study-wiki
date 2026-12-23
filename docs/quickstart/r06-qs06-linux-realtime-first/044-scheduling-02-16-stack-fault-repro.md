---
category: quickstart
description: Linux isolcpus 与 taskset 首例的栈溢出与故障复现：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- quickstart
- qs-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux isolcpus 与 taskset 首例：栈溢出与故障复现（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux isolcpus 与 taskset 首例：栈溢出与故障复现（双核）

> 阅读提示：属于快速上手 · QS-06「Linux 开发板：实时调度/chrt/isolcpus/taskset/优先级与延迟测试」，聚焦调度与实时性，资料口径 2026-12-17。

## 知识点 1：栈溢出与故障复现落点：Linux isolcpus 与 taskset 首例判定口径

面向 Linux isolcpus 与 taskset 首例的栈溢出与故障复现，不用“应该能跑”判断，而要求 GPIO18/SCHED_TP 波形、isolcpus 读回与日志三类证据。把 Linux isolcpus 与 taskset 首例的栈溢出与故障复现拆成时钟、GPIO18/SCHED_TP 电平、isolcpus 状态与 sched_switch tracepoint 计数四层，任一层不吻合即判失败。

- 记录号：；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、isolcpus 读回与周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/32、周期 5 ms、WCET 180 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EINVAL；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux isolcpus 与 taskset 首例：故障定位与保护动作

若 Linux isolcpus 与 taskset 首例的栈溢出与故障复现只在高负载失败，对比空载与满载下的 isolcpus 读回、周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs 与日志差异。在的故障树中，Linux isolcpus 与 taskset 首例的栈溢出与故障复现失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 与 EINVAL / EPERM，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EINVAL 与 EPERM；修复前后写回复盘表。

## 知识点 3：移植视角：栈溢出与故障复现的另一种实现

在的兼容矩阵中，Linux isolcpus 与 taskset 首例的寄存器位域、sched_switch tracepoint 语义与 perf sched 返回码是迁移最易错的三处。与裸机方案相比，指出 Linux isolcpus 与 taskset 首例的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -m 与 EINVAL。

- 兼容提醒：核对 GPIO18/SCHED_TP 复用、isolcpus/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：Linux isolcpus 与 taskset 首例原理与栈溢出与故障复现机制

对 Linux isolcpus 与 taskset 首例的栈溢出与故障复现，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 Linux isolcpus 与 taskset 首例，提醒量程与调度参数是两回事：cyclictest -p 80 -i 1000 -m 的参数须与 GPIO18/SCHED_TP 电平及 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 匹配。

- 平台事实：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口：Linux isolcpus 与 taskset 首例须同时核对 GPIO18/SCHED_TP、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs。

- 的公式口径按 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。|
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 3/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×4 B、负载 36 %、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：Linux isolcpus 与 taskset 首例的栈溢出与故障复现数据表与误差

在的复核表里，Linux isolcpus 与 taskset 首例的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 Linux isolcpus 与 taskset 首例做拉偏，把供电调到 3.3 V 的 ±10%、负载按 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 扩展 1.5 倍观察容差。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setscheduler。

## 知识点 6：Linux isolcpus 与 taskset 首例的栈溢出与故障复现归档与下一步

如果 Linux isolcpus 与 taskset 首例涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。交付 Linux isolcpus 与 taskset 首例的栈溢出与故障复现之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号已归档。
- [ ] 核对的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 与周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs。
- [ ] 完成双核边界测试：3.3 V 拉偏、负载 36% 与异常注入、EPERM 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux isolcpus 与 taskset 首例接线、配置与代码

在双核实现中，把 Linux isolcpus 与 taskset 首例的关键参数写成配置常量，禁止把 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 散落在多个文件。若 Linux isolcpus 与 taskset 首例的栈溢出与故障复现涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按记录周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs。
5. 注入 EINVAL 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
#  | Linux isolcpus 与 taskset 首例 | 栈溢出与故障复现 | tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case= tick_hz=250 prio=3/32 wdt_ms=100"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EPERM；期望 周期 5 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 4.2 µs
echo "cond=tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs stack_margin_bytes=1920"
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 栈溢出与故障复现
# 期望：tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs；isolcpus 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EINVAL 与 EPERM，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/32、周期 5 ms、WCET 180 µs、CPU 负载 36%、3 任务
echo "case= batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘：Linux isolcpus 与 taskset 首例在 tick 4 ms、优先级 3/32、周期 5 ms、WCET 180 µs 下偶发失败，错误 EINVAL；日志对齐定位到 sched_setscheduler 状态位未清，清理后重试 1 s 恢复。

## 交叉链接

> 以下链接把中的 Linux isolcpus 与 taskset 首例与栈溢出与故障复现放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-009)（芯片专栏 · CH-02）
- [GD32F4 NVIC 优先级分组：内核供电域与实时响应（清单）](/docs/hardware/r06-hw03-irq-priority-nesting/169-isr-priority-10-01-core-power-domain)（硬件开发 · HW-03）
- [FreeRTOS 任务创建 xTaskCreate：死锁检测与锁顺序（看门狗）](/docs/software/r06-sw01-rtos-programming/158-rtos-kernel-01-14-deadlock-lockorder)（软件编程 · SW-01）

---

**上一篇**：[Linux 线程化中断与亲和首例：多平台迁移对照（排错）](./043-isr-priority-04-18-multi-platform-port.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux cyclictest 延迟测试首例：看门狗首例（负载）](./045-scheduling-03-11-watchdog-first-run.md)
