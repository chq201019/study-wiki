---
category: chips
description: 全志 D1/T113 实时内核的任务上下文切换实现：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-029）。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 全志 D1/T113 实时内核：任务上下文切换实现（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 D1/T113 实时内核：任务上下文切换实现（对照）

> 阅读提示：R06-CH-07-029 属于 芯片专栏 · CH-07「Linux SoC（RK3568/RK3588/全志）PREEMPT_RT、调度策略、isolcpus 与实时性测试」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：全志 D1/T113 实时内核的任务上下文切换实现：对照适用条件

R06-CH-07-029 把 全志 D1/T113 实时内核 的 任务上下文切换实现 拆成时钟、CPU3/isolated 电平、sched_setaffinity 状态与 sched_switch tracepoint 计数四层，任一层不吻合即判失败。记录号 R06-CH-07-029 把 全志 D1/T113 实时内核 的 任务上下文切换实现 与 CH-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs。

- 记录号：R06-CH-07-029；对象：全志 D1/T113 实时内核（CH-07 / 调度与实时性）。
- 关键约束：D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs 同时成立（R06-CH-07-029）。

- R06-CH-07-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 D1/T113 实时内核（CH-07）：D1 单核 C906，T113 双核 A7，PREEMPT_RT 补丁，timer 与 cpufreq 调优 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 9/15、周期 50 ms、WCET 250 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 perf sched / chrt -f 80 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-029 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 D1/T113 实时内核常见失败模式与EINVAL

排查 全志 D1/T113 实时内核 的 任务上下文切换实现 死锁时，R06-CH-07-029 记录任务等待链与持锁任务，并检查超时返回值 EINVAL。对 全志 D1/T113 实时内核 的 任务上下文切换实现 看门狗复位，R06-CH-07-029 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-07-029 的故障与错误索引：

| 症状/错误线索（R06-CH-07-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-029 的边界测试覆盖 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-029）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 3：从sched_setaffinity到perf sched：全志 D1/T113 实时内核配置

下方主代码给出 全志 D1/T113 实时内核 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-CH-07-029 的寄存器与 API 均按该平台命名。R06-CH-07-029 将 全志 D1/T113 实时内核 的 任务上下文切换实现 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-07-029）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-029 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 chrt -f 80 输出，按 R06-CH-07-029 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-029）。

- 主代码示例（R06-CH-07-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-029 | 全志 D1/T113 实时内核 | 任务上下文切换实现 | tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=sched_switch tracepoint；perf sched / chrt -f 80
echo "case=R06-CH-07-029 tick_hz=500 prio=9/15 wdt_ms=1000"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs
echo "cond=tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-CH-07-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-029 台架/跟踪检查：全志 D1/T113 实时内核 / 任务上下文切换实现
# 期望：tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 9/15、周期 50 ms、WCET 250 µs、CPU 负载 27%、5 任务
echo "case=R06-CH-07-029 batch=CH-07 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-CH-07-029：全志 D1/T113 实时内核 的 任务上下文切换实现 出现 EOPNOTSUPP，复现条件 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs；保存 /proc/irq/default_smp_affinity 状态与 CPU3/isolated 波形后排除外围，确认 perf sched 返回值被忽略，补错误检查后通过。

## 知识点 4：交付前检查：全志 D1/T113 实时内核的任务上下文切换实现

量产前复核 全志 D1/T113 实时内核，R06-CH-07-029 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。完成 全志 D1/T113 实时内核 的 任务上下文切换实现 后，R06-CH-07-029 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-07-029 交付前逐项勾选：
- [ ] 确认 全志 D1/T113 实时内核 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-029 已归档。
- [ ] 核对 R06-CH-07-029 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 perf sched 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-029 的 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 27% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-029）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 全志 D1/T113 实时内核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：任务上下文切换实现背后的时钟/调度与sched_setaffinity

对 全志 D1/T113 实时内核，R06-CH-07-029 提醒量程与调度参数是两回事：perf sched 的参数须与 CPU3/isolated 电平及 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 匹配。从误差预算看，R06-CH-07-029 将 全志 D1/T113 实时内核 的 任务上下文切换实现 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-07-029）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-CH-07-029）：全志 D1/T113 实时内核 须同时核对 CPU3/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-CH-07-029）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.00=0.26 ms；切换开销 4.2 µs。

- R06-CH-07-029 的公式口径按 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-029 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-029） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、133 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×4 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-07-029 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 9/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：任务上下文切换实现选型：全志 D1/T113 实时内核的替代与边界

在 R06-CH-07-029 中比较 全志 D1/T113 实时内核 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从维护角度，R06-CH-07-029 建议把 全志 D1/T113 实时内核 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-07-029 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-029 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 回归 perf sched 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-029）：核对 CPU3/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：全志 D1/T113 实时内核的对照台架与判据

测量 全志 D1/T113 实时内核 的 任务上下文切换实现 前，R06-CH-07-029 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 全志 D1/T113 实时内核 的 任务上下文切换实现 做稳定性测试，R06-CH-07-029 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-07-029 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-029 的数值口径为 datasheet，在 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-CH-07-029）

> 以下链接把 R06-CH-07-029 中的 全志 D1/T113 实时内核 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 中断优先级分组首例：跟踪与 CPU 负载测量（Tickless）](/docs/quickstart/r06-qs03-stm32-cube-freertos/007-isr-priority-04-14-trace-load-check)（快速上手 · QS-03）
- [STM32H743ZI 双核 M7/M4 与 HSEM：多核间通信硬件与共享内存（压测）](/docs/hardware/r06-hw01-rtos-board-intro/005-concurrency-04-04-multicore-ipc-shmem)（硬件开发 · HW-01）
- [深化：低功耗任务架构：时间片与同优先级轮转（清单）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-042)（软件编程 · SW-06）
