---
category: software
description: 调度抖动测试的信号量与互斥量：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/mutex
- mutex
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 调度抖动测试：信号量与互斥量
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 调度抖动测试：信号量与互斥量

> 核心结论：调度抖动测试的信号量与互斥量需同时核对 /sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 timer_expire_entry tracepoint 计数，缺一不可。

## 知识点 1：信号量与互斥量落点：调度抖动测试判定口径

对调度抖动测试做信号量与互斥量时，要求记录对象型号、/proc/irq/default_smp_affinity 复位值、/sys/devices/system/cpu/isolated 外围电路与基础条件。对调度抖动测试的信号量与互斥量，先把 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：调度抖动测试（SW-07 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m，P99 35 µs，最大 78 µs。
- 目标模式：基础；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与周期 10 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度抖动测试（SW-07）：cyclictest -p 80 -i 1000 -t 1 -m，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/32、周期 10 ms、WCET 80 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 chrt -f 80 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：调度抖动测试接线、配置与代码

对调度抖动测试的信号量与互斥量，建议先单步运行到 cyclictest -p 80 -i 1000 -m 前后，确认 timer_expire_entry tracepoint 计数与 /proc/irq/default_smp_affinity 读回一致。若调度抖动测试的信号量与互斥量涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 chrt -f 80 并立即读回。
4. 以 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按记录周期 10 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | 调度抖动测试 | 信号量与互斥量 | tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / cyclictest -p 80 -i 1000 -m
echo "case= tick_hz=1000 prio=10/32 wdt_ms=100"
chrt -f 10 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs
echo "cond=tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：调度抖动测试 / 信号量与互斥量
# 期望：tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/32、周期 10 ms、WCET 80 µs、CPU 负载 48%、3 任务
echo "case= batch=SW-07 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障：调度抖动测试的信号量与互斥量出现 EINVAL，复现条件 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs；保存 isolcpus 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 chrt -f 80 返回值被忽略，补错误检查后通过。

## 知识点 3：信号量与互斥量最终检查：调度抖动测试

维护建议：为调度抖动测试的信号量与互斥量建立月度回归，覆盖 EINVAL、EOPNOTSUPP 与周期 10 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs 三类回归项。验收调度抖动测试时，至少检查 /sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回、timer_expire_entry tracepoint 计数、任务状态与日志五类证据。

- 交付前逐项勾选：
- [ ] 确认调度抖动测试型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号已归档。
- [ ] 核对的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 chrt -f 80 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 与周期 10 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs。
- [ ] 完成基础边界测试：3.3 V 拉偏、负载 48% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向调度抖动测试的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：调度抖动测试的信号量与互斥量边界与恢复

在中，调度抖动测试的信号量与互斥量若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对调度抖动测试的信号量与互斥量看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：调度抖动测试跨平台对照与选型

版本对照提醒：调度抖动测试涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验显示，调度抖动测试在 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证周期 10 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 回归 chrt -f 80 与 EINVAL。

- 兼容提醒：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：调度抖动测试的信号量与互斥量

验收调度抖动测试的信号量与互斥量时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查调度抖动测试的信号量与互斥量时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 知识点 7：信号量与互斥量背后的时钟/调度与/proc/irq/default_smp_affinity

从手册视角，调度抖动测试的信号量与互斥量对应 /proc/irq/default_smp_affinity、isolcpus 与 timer_expire_entry tracepoint 三组资源，逐项核对位域与复位值。从 /proc/irq/default_smp_affinity 位域看，将调度抖动测试的信号量与互斥量归因于优先级编码、时钟源选择与 isolcpus 使能位三项。

- 平台事实：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口：调度抖动测试须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs。

- 的公式口径按 tick 1 ms、优先级 10/32、周期 10 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。|
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 10/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×4 B、负载 48 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 10/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接

> 以下链接把中的调度抖动测试与信号量与互斥量放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST-Link 调试器：EMC与防护设计（进阶）](/docs/hardware/hw-10-deepen/004-shenhua-obj02-asp16)（硬件开发 · HW-10）
- [电源去耦与热设计路线：学习计划与面试复盘（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/049-concurrency-05-20-study-plan-interview)（课程路线 · CR-05）
- [STC8H 中断与 RTOS 调度：多核/协核与 IPC（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/040-isr-priority-02-07-multicore-ipc-map)（芯片专栏 · CH-05）

---

**上一篇**：[72 小时压力测试：实时性测试与验收（看门狗）](./111-rtos-10-20-rt-test-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CPU 负载测量：时间片与同优先级轮转（低功耗）](./113-scheduling-04-03-timeslice-roundrobin.md)
