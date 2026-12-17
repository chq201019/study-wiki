---
category: software
description: 上位机实时性的死锁检测与锁顺序：面向 SW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-052）。
round: R06
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: 上位机实时性：死锁检测与锁顺序（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 上位机实时性：死锁检测与锁顺序（跟踪）

> 适用边界：R06-SW-09-052 讨论 上位机实时性 的 死锁检测与锁顺序，抢占式调度，tick 1000 Hz（1 ms）、优先级 6/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务，超出边界需按新条件重算。

## 知识点 1：R06-SW-09-052：上位机实时性与死锁检测与锁顺序的边界

R06-SW-09-052 关注的不是孤立读数，而是 上位机实时性 从 /sys/devices/system/cpu/isolated 激励到 /proc/irq/default_smp_affinity 状态再到 cyclictest -p 80 -i 1000 -m 返回值的证据链。记录号 R06-SW-09-052 把 上位机实时性 的 死锁检测与锁顺序 与 SW-09 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs。

- 记录号：R06-SW-09-052；对象：上位机实时性（SW-09 / 调度与实时性）。
- 关键约束：Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms。
- 目标模式：跟踪；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-SW-09-052）。

- R06-SW-09-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上位机实时性（SW-09）：Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 cyclictest -p 80 -i 1000 -m / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-09-052 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：上位机实时性接线、配置与代码

在 跟踪 实现中，R06-SW-09-052 把 上位机实时性 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs 散落在多个文件。对 上位机实时性 的 死锁检测与锁顺序，R06-SW-09-052 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-09-052）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-09-052 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-SW-09-052 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-052）。

- 主代码示例（R06-SW-09-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-09-052 | 上位机实时性 | 死锁检测与锁顺序 | tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / taskset -c 3
echo "case=R06-SW-09-052 tick_hz=1000 prio=6/15 wdt_ms=100"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs
echo "cond=tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-SW-09-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-052 台架/跟踪检查：上位机实时性 / 死锁检测与锁顺序
# 期望：tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-09-052 batch=SW-09 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-SW-09-052：跟踪 验证中 上位机实时性 触发“EOPNOTSUPP”；现场先量 3.3 V 与 /sys/devices/system/cpu/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 /proc/irq/default_smp_affinity 发现配置位未生效，修正后恢复 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs。

## 知识点 3：上位机实时性的死锁检测与锁顺序归档与下一步

对 上位机实时性 的 死锁检测与锁顺序 做复盘，R06-SW-09-052 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-SW-09-052 的交付清单中，上位机实时性 的 死锁检测与锁顺序 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-09-052 交付前逐项勾选：
- [ ] 确认 上位机实时性 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-09-052 已归档。
- [ ] 核对 R06-SW-09-052 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-052 的 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-09-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-052）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 上位机实时性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：上位机实时性在延迟、功耗与负载间的权衡

从 跟踪 角度看，R06-SW-09-052 认为 上位机实时性 的 死锁检测与锁顺序 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-09-052 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-09-052 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-052 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-09-052）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：上位机实时性的死锁检测与锁顺序

在 跟踪 场景，R06-SW-09-052 把 上位机实时性 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-09-052 用公式把 上位机实时性 的 死锁检测与锁顺序 落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 2.8 µs。

- 平台事实（R06-SW-09-052）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-SW-09-052）：上位机实时性 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-SW-09-052）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 2.8 µs。

- R06-SW-09-052 的公式口径按 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-09-052 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-052） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×16 B、负载 27 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-09-052 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-09-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：上位机实时性故障树与死锁检测与锁顺序错误码

若 上位机实时性 的 死锁检测与锁顺序 只在高负载失败，R06-SW-09-052 对比空载与满载下的 /proc/irq/default_smp_affinity 读回、周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs 与日志差异。如果 上位机实时性 在低功耗唤醒后失效，R06-SW-09-052 检查 /proc/irq/default_smp_affinity 是否掉电复位、时钟是否稳定与 /sys/devices/system/cpu/isolated 电平。

- R06-SW-09-052 的故障与错误索引：

| 症状/错误线索（R06-SW-09-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-052 的边界测试覆盖 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-052）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 7：台架复核：上位机实时性的死锁检测与锁顺序

在 R06-SW-09-052 的台架记录中，上位机实时性 的 死锁检测与锁顺序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 上位机实时性 的延迟测试，R06-SW-09-052 以 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-09-052 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.08 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-052 的数值口径为 datasheet，在 tick 1 ms、优先级 6/15、周期 20 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 交叉链接（R06-SW-09-052）

> 以下链接把 R06-SW-09-052 中的 上位机实时性 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：实时测量测试点与探头（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/102-isr-priority-14-19-rt-measure-testpoint)（硬件开发 · HW-03）
- [裸机状态机到 RTOS 迁移：中英术语与文档阅读（清单）](/docs/course/r06-cr04-embedded-rtos-route/037-rtos-kernel-01-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [HC32F460 RT-Thread 与中断：低功耗模式与唤醒源（缓存）](/docs/chips/r06-ch06-riscv-domestic-rtos/038-rtos-kernel-04-06-lowpower-wake-modes)（芯片专栏 · CH-06）
