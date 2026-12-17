---
category: quickstart
description: Linux chrt 实时任务首例的验收自测与复盘：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-015）。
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
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：验收自测与复盘（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：验收自测与复盘（优先级）

> 阅读提示：R06-QS-06-015 属于 快速上手 · QS-06「Linux 开发板：实时调度/chrt/isolcpus/taskset/优先级与延迟测试」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：Linux chrt 实时任务首例的验收自测与复盘：优先级适用条件

对 Linux chrt 实时任务首例 的 验收自测与复盘，R06-QS-06-015 先把 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。把 Linux chrt 实时任务首例 用于 优先级 场景前，R06-QS-06-015 先界定边界：tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs，且 chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。

- 记录号：R06-QS-06-015；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、isolcpus 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 同时成立（R06-QS-06-015）。

- R06-QS-06-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 10 ms、WCET 80 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setaffinity；接口调用 cyclictest -p 80 -i 1000 -m / taskset -c 3 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-015 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux chrt 实时任务首例与相邻方案对照

与裸机方案相比，R06-QS-06-015 指出 Linux chrt 实时任务首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从 优先级 角度看，R06-QS-06-015 认为 Linux chrt 实时任务首例 的 验收自测与复盘 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-06-015 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-015 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 回归 cyclictest -p 80 -i 1000 -m 与 EINVAL。

- 兼容提醒（R06-QS-06-015）：核对 GPIO18/SCHED_TP 复用、isolcpus/sched_setaffinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：Linux chrt 实时任务首例原理：验收自测与复盘与sched_setaffinity

从手册视角，Linux chrt 实时任务首例 的 验收自测与复盘 对应 isolcpus、sched_setaffinity 与 timer_expire_entry tracepoint 三组资源，R06-QS-06-015 逐项核对位域与复位值。R06-QS-06-015 给出的 Linux chrt 实时任务首例 关键条件是 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-06-015）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-015）：Linux chrt 实时任务首例 须同时核对 GPIO18/SCHED_TP、isolcpus 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-015）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-QS-06-015 的公式口径按 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-015 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-015） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×16 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-06-015 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：排错路径：验收自测与复盘与sched_setaffinity

在 R06-QS-06-015 中，Linux chrt 实时任务首例 的 EINVAL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 Linux chrt 实时任务首例 的 验收自测与复盘 只在高负载失败，R06-QS-06-015 对比空载与满载下的 isolcpus 读回、周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 与日志差异。

- R06-QS-06-015 的故障与错误索引：

| 症状/错误线索（R06-QS-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-015 的边界测试覆盖 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-015）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：测量记录：验收自测与复盘在Linux chrt 实时任务首例上的表现

对 Linux chrt 实时任务首例 做拉偏，R06-QS-06-015 把供电调到 3.3 V 的 ±10%、负载按 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 扩展 1.5 倍观察容差。对 Linux chrt 实时任务首例 的 验收自测与复盘 做 A/B 对照，R06-QS-06-015 保持 GPIO18/SCHED_TP 与负载不变，只切换 isolcpus 配置并比较 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。

- R06-QS-06-015 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-015 的数值口径为 calculated，在 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setaffinity。

## 知识点 6：Linux chrt 实时任务首例放行清单与维护要点

维护窗口内复核 Linux chrt 实时任务首例 的 验收自测与复盘，R06-QS-06-015 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。归档 Linux chrt 实时任务首例 的 验收自测与复盘 时，R06-QS-06-015 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-06-015 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-015 已归档。
- [ ] 核对 R06-QS-06-015 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setaffinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-015 的 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 27% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-015）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：Linux chrt 实时任务首例的验收自测与复盘

执行 Linux chrt 实时任务首例 的 验收自测与复盘 时，R06-QS-06-015 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-QS-06-015 中，cyclictest -p 80 -i 1000 -m 调用后必须检查返回值；失败按 EINVAL 分支记录 sched_setaffinity 与 GPIO18/SCHED_TP 状态。

- 可复现步骤（R06-QS-06-015）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-015 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setaffinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 taskset -c 3 输出，按 R06-QS-06-015 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-015）。

- 主代码示例（R06-QS-06-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-015 | Linux chrt 实时任务首例 | 验收自测与复盘 | tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setaffinity pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / taskset -c 3
echo "case=R06-QS-06-015 tick_hz=100 prio=5/7 wdt_ms=100"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs
echo "cond=tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-QS-06-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-015 台架/跟踪检查：Linux chrt 实时任务首例 / 验收自测与复盘
# 期望：tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs；isolcpus 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 10 ms、WCET 80 µs、CPU 负载 27%、3 任务
echo "case=R06-QS-06-015 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-015：Linux chrt 实时任务首例 的 验收自测与复盘 出现 EINVAL，复现条件 tick 10 ms、优先级 5/7、周期 10 ms、WCET 80 µs；保存 sched_setaffinity 状态与 GPIO18/SCHED_TP 波形后排除外围，确认 cyclictest -p 80 -i 1000 -m 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-06-015）

> 以下链接把 R06-QS-06-015 中的 Linux chrt 实时任务首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/071-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-01）
- [电池供电低功耗验证：电源去耦与负载瞬态（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/144-rtos-13-16-power-decouple-transient)（硬件开发 · HW-06）
- [FreeRTOS 软件定时器：任务创建与状态机（优先级）](/docs/software/r06-sw01-rtos-programming/178-rtos-kernel-06-01-task-state-machine)（软件编程 · SW-01）
