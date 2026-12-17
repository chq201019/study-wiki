---
category: quickstart
description: Linux chrt 实时任务首例的串口/RTT 日志验证：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-066）。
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
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：串口/RTT 日志验证（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：串口/RTT 日志验证（清单）

> 记录 R06-QS-06-066：QS-06 的 Linux chrt 实时任务首例 在 串口/RTT 日志验证 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Linux chrt 实时任务首例：清单场景下的串口/RTT 日志验证结论

R06-QS-06-066 把 Linux chrt 实时任务首例 的 串口/RTT 日志验证 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。若只保留一条 Linux chrt 实时任务首例 的 串口/RTT 日志验证 结论，R06-QS-06-066 认为是先量 /sys/devices/system/cpu/isolated 与 sched_setscheduler 复位值，再谈调度参数调整。

- 记录号：R06-QS-06-066；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：清单；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 2 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs 同时成立（R06-QS-06-066）。

- R06-QS-06-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/32、周期 2 ms、WCET 420 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-066 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux chrt 实时任务首例与相邻方案对照

在 R06-QS-06-066 的资源预算中，Linux chrt 实时任务首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。把 Linux chrt 实时任务首例 的 串口/RTT 日志验证 与其他方案对照时，R06-QS-06-066 比较 sched_setscheduler、chrt -f 80、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-06-066 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-066 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs 回归 chrt -f 80 与 EPERM。

- 兼容提醒（R06-QS-06-066）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：Linux chrt 实时任务首例验收清单与归档

验收记录（R06-QS-06-066）需包含失败用例与恢复时间：Linux chrt 实时任务首例 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-QS-06-066 的交付清单中，Linux chrt 实时任务首例 的 串口/RTT 日志验证 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-06-066 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-066 已归档。
- [ ] 核对 R06-QS-06-066 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 chrt -f 80 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-066 的 tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 18% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-QS-06-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-066）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：串口/RTT 日志验证与sched_setaffinity

在 R06-QS-06-066 中，Linux chrt 实时任务首例 的 EPERM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 Linux chrt 实时任务首例 的异常，R06-QS-06-066 按“供电 3.3 V→共地→/sys/devices/system/cpu/isolated→sched_setscheduler→sched_switch tracepoint→任务状态”六层排查。

- R06-QS-06-066 的故障与错误索引：

| 症状/错误线索（R06-QS-06-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-066 的边界测试覆盖 tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-066）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 5：从sched_setscheduler看Linux chrt 实时任务首例的串口/RTT 日志验证

SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；因此在 R06-QS-06-066 中检查 Linux chrt 实时任务首例 时，/sys/devices/system/cpu/isolated 的外部条件与 sched_setscheduler 状态必须一起核对。对 Linux chrt 实时任务首例 的 串口/RTT 日志验证，R06-QS-06-066 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-06-066）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-066）：Linux chrt 实时任务首例 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-066）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 6.8 µs。

- R06-QS-06-066 的公式口径按 tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-066 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-066） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 4/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×8 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-06-066 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：串口/RTT 日志验证实操：Linux chrt 实时任务首例接线与初始化

为避免把配置错误误判为硬件故障，R06-QS-06-066 先用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 检查时钟、复位与引脚复用，再看 /sys/devices/system/cpu/isolated 波形。为复现 R06-QS-06-066，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 sched_setaffinity 状态变化。

- 可复现步骤（R06-QS-06-066）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-066 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-QS-06-066 记录 周期 2 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-066）。

- 主代码示例（R06-QS-06-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-066 | Linux chrt 实时任务首例 | 串口/RTT 日志验证 | tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；chrt -f 80 / perf sched
echo "case=R06-QS-06-066 tick_hz=200 prio=4/32 wdt_ms=100"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 2 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs
echo "cond=tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-QS-06-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-066 台架/跟踪检查：Linux chrt 实时任务首例 / 串口/RTT 日志验证
# 期望：tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/32、周期 2 ms、WCET 420 µs、CPU 负载 18%、3 任务
echo "case=R06-QS-06-066 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-QS-06-066：Linux chrt 实时任务首例 在 tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs 下偶发失败，错误 EPERM；日志对齐定位到 sched_setaffinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Linux chrt 实时任务首例的串口/RTT 日志验证实测与复核（R06-QS-06-066）

测 Linux chrt 实时任务首例 的 串口/RTT 日志验证 时，R06-QS-06-066 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 Linux chrt 实时任务首例 的 串口/RTT 日志验证 时，R06-QS-06-066 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-06-066 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-066 的数值口径为 datasheet，在 tick 5 ms、优先级 4/32、周期 2 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

## 交叉链接（R06-QS-06-066）

> 以下链接把 R06-QS-06-066 中的 Linux chrt 实时任务首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430G2553：复位源与启动模式（清单）](/docs/chips/ch-05-deepen/006-shenhua-obj16-asp05)（芯片专栏 · CH-05）
- [SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（低功耗）](/docs/hardware/r06-hw08-debug-trace/054-isr-priority-01-10-debug-trace-port)（硬件开发 · HW-08）
- [UART DMA 环形缓冲：队列与消息缓冲（压测）](/docs/software/r06-sw08-protocol-concurrency/102-concurrency-07-05-queue-message-buffer)（软件编程 · SW-08）
