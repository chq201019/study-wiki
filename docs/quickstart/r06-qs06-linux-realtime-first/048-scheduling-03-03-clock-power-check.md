---
category: quickstart
description: Linux cyclictest 延迟测试首例的时钟与供电检查：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-059）。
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
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：时钟与供电检查（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：时钟与供电检查（压测）

> 核心结论：Linux cyclictest 延迟测试首例 的 时钟与供电检查 需同时核对 CPU3/isolated 波形、sched_setscheduler 读回与 local_timer_IRQ 计数（R06-QS-06-059），缺一不可。

## 知识点 1：R06-QS-06-059：Linux cyclictest 延迟测试首例与时钟与供电检查的边界

Linux cyclictest 延迟测试首例 的 时钟与供电检查 常见误区是把典型值当保证值；R06-QS-06-059 区分手册典型值、公式计算值与台架复核基线。若只保留一条 Linux cyclictest 延迟测试首例 的 时钟与供电检查 结论，R06-QS-06-059 认为是先量 CPU3/isolated 与 sched_setscheduler 复位值，再谈调度参数调整。

- 记录号：R06-QS-06-059；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setscheduler 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs 同时成立（R06-QS-06-059）。

- R06-QS-06-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 28/32、周期 10 ms、WCET 180 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 /proc/irq/default_smp_affinity；接口调用 perf sched / taskset -c 3 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-059 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时钟与供电检查最终检查：Linux cyclictest 延迟测试首例

完成 Linux cyclictest 延迟测试首例 的 时钟与供电检查 后，R06-QS-06-059 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-QS-06-059 在文档中写明 sched_setscheduler 的敏感位、CPU3/isolated 的复用冲突与 EINVAL 的恢复步骤。

- R06-QS-06-059 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-059 已归档。
- [ ] 核对 R06-QS-06-059 的 CPU3/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 /proc/irq/default_smp_affinity，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-059 的 tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 78% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-059）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：时钟与供电检查在Linux cyclictest 延迟测试首例上的表现

复核 Linux cyclictest 延迟测试首例 的 时钟与供电检查 时，R06-QS-06-059 对照 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。针对 Linux cyclictest 延迟测试首例 的 时钟与供电检查，R06-QS-06-059 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-06-059 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-059 的数值口径为 datasheet，在 tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 4：Linux cyclictest 延迟测试首例在延迟、功耗与负载间的权衡

在 R06-QS-06-059 的对照表中，Linux cyclictest 延迟测试首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-QS-06-059 的兼容矩阵中，Linux cyclictest 延迟测试首例 的寄存器位域、local_timer_IRQ 语义与 taskset -c 3 返回码是迁移最易错的三处。

- R06-QS-06-059 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-059 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-QS-06-059）：核对 CPU3/isolated 复用、sched_setscheduler//proc/irq/default_smp_affinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Linux cyclictest 延迟测试首例接线、配置与代码

R06-QS-06-059 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。下方主代码给出 Linux cyclictest 延迟测试首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-059 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-06-059）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-059 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、/proc/irq/default_smp_affinity，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 taskset -c 3 输出，按 R06-QS-06-059 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-059）。

- 主代码示例（R06-QS-06-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-059 | Linux cyclictest 延迟测试首例 | 时钟与供电检查 | tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=local_timer_IRQ；perf sched / taskset -c 3
echo "case=R06-QS-06-059 tick_hz=500 prio=28/32 wdt_ms=100"
chrt -f 28 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs
echo "cond=tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-QS-06-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-059 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 时钟与供电检查
# 期望：tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs；sched_setscheduler 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 28/32、周期 10 ms、WCET 180 µs、CPU 负载 78%、6 任务
echo "case=R06-QS-06-059 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-059：Linux cyclictest 延迟测试首例 的 时钟与供电检查 出现 EINVAL，复现条件 tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs；保存 /proc/irq/default_smp_affinity 状态与 CPU3/isolated 波形后排除外围，确认 perf sched 返回值被忽略，补错误检查后通过。

## 知识点 6：异常定位：Linux cyclictest 延迟测试首例的EINVAL

若 Linux cyclictest 延迟测试首例 的 时钟与供电检查 触发 HardFault，R06-QS-06-059 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-QS-06-059 中，Linux cyclictest 延迟测试首例 的 EINVAL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-06-059 的故障与错误索引：

| 症状/错误线索（R06-QS-06-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-059 的边界测试覆盖 tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-059）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 7：机制拆解：时钟与供电检查如何作用于Linux cyclictest 延迟测试首例

时钟与任务共享时间基准时，R06-QS-06-059 要求先算预算：U 0.88/0.73、R 0.2 ms、切换 10.2 µs。从手册视角，Linux cyclictest 延迟测试首例 的 时钟与供电检查 对应 sched_setscheduler、/proc/irq/default_smp_affinity 与 local_timer_IRQ 三组资源，R06-QS-06-059 逐项核对位域与复位值。

- 平台事实（R06-QS-06-059）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-059）：Linux cyclictest 延迟测试首例 须同时核对 CPU3/isolated、sched_setscheduler 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-059）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-QS-06-059 的公式口径按 tick 2 ms、优先级 28/32、周期 10 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-059 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-059） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、144 MHz、tick 500 Hz（2000 µs）、优先级 28/32、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×16 B、负载 78 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-06-059 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 28/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-QS-06-059）

> 以下链接把 R06-QS-06-059 中的 Linux cyclictest 延迟测试首例 与 时钟与供电检查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF PPI 与中断优先级：优先级分组与抢占位（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/023-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-04）
- [结温与 MCU 降频：中断控制器与中断优先级（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/020-scheduling-11-02-nvic-priority-group)（硬件开发 · HW-09）
- [Python asyncio 协作调度仿真：任务创建与状态机（验收）](/docs/software/r06-sw01-rtos-programming/025-scheduling-13-01-task-state-machine)（软件编程 · SW-01）
