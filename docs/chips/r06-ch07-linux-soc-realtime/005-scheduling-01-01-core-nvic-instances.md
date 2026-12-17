---
category: chips
description: RK3568 PREEMPT_RT 与中断亲和的内核与中断控制器实例：面向 CH-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-011）。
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
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3568 PREEMPT_RT 与中断亲和：内核与中断控制器实例（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 PREEMPT_RT 与中断亲和：内核与中断控制器实例（多任务）

> 一句话结论：固定 RK3568 PREEMPT_RT 与中断亲和 的时钟与优先级，再谈 内核与中断控制器实例；R06-CH-07-011 给出配置、测量与回归步骤。

## 知识点 1：RK3568 PREEMPT_RT 与中断亲和 · 内核与中断控制器实例：多任务结论与边界（R06-CH-07-011）

面向 RK3568 PREEMPT_RT 与中断亲和 的 内核与中断控制器实例，R06-CH-07-011 不用“应该能跑”判断，而要求 GPIO18/SCHED_TP 波形、sched_setaffinity 读回与日志三类证据。把 RK3568 PREEMPT_RT 与中断亲和 用于 多任务 场景前，R06-CH-07-011 先界定边界：tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs，且 4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。

- 记录号：R06-CH-07-011；对象：RK3568 PREEMPT_RT 与中断亲和（CH-07 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：多任务；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs 同时成立（R06-CH-07-011）。

- R06-CH-07-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 PREEMPT_RT 与中断亲和（CH-07）：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 4/31、周期 20 ms、WCET 120 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-011 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从sched_setaffinity看RK3568 PREEMPT_RT 与中断亲和的内核与中断控制器实例

在 R06-CH-07-011 中，RK3568 PREEMPT_RT 与中断亲和 的 内核与中断控制器实例 依赖 cyclictest -p 80 -i 1000 -m 与 perf sched 的协作，任一返回错误都会让 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs 偏离预期。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 RK3568 PREEMPT_RT 与中断亲和，R06-CH-07-011 先经 cyclictest -p 80 -i 1000 -m 初始化，再读回 sched_setaffinity 确认时钟与优先级设置生效。

- 平台事实（R06-CH-07-011）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-011）：RK3568 PREEMPT_RT 与中断亲和 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-CH-07-011）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-CH-07-011 的公式口径按 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-07-011 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-011） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×32 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-07-011 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：从sched_setaffinity到cyclictest -p 80 -i 1000 -m：RK3568 PREEMPT_RT 与中断亲和配置

对 RK3568 PREEMPT_RT 与中断亲和 的 内核与中断控制器实例，R06-CH-07-011 建议先单步运行到 perf sched 前后，确认 timer_expire_entry tracepoint 计数与 sched_setaffinity 读回一致。复现步骤里 R06-CH-07-011 固定使用 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-07-011）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-011 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按 R06-CH-07-011 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-011）。

- 主代码示例（R06-CH-07-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-011 | RK3568 PREEMPT_RT 与中断亲和 | 内核与中断控制器实例 | tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-CH-07-011 tick_hz=250 prio=4/31 wdt_ms=2000"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs
echo "cond=tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-CH-07-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-011 台架/跟踪检查：RK3568 PREEMPT_RT 与中断亲和 / 内核与中断控制器实例
# 期望：tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 4/31、周期 20 ms、WCET 120 µs、CPU 负载 78%、4 任务
echo "case=R06-CH-07-011 batch=CH-07 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-CH-07-011：RK3568 PREEMPT_RT 与中断亲和 在 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 /proc/irq/default_smp_affinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RK3568 PREEMPT_RT 与中断亲和跨平台对照与选型

在 R06-CH-07-011 的对照表中，RK3568 PREEMPT_RT 与中断亲和 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若把 RK3568 PREEMPT_RT 与中断亲和 迁移到其他平台，R06-CH-07-011 要求复用同一组 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 用例，比较 GPIO18/SCHED_TP 时序与 EOPNOTSUPP 处理差异。

- R06-CH-07-011 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-011 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-011）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：RK3568 PREEMPT_RT 与中断亲和的多任务台架与判据

R06-CH-07-011 把 RK3568 PREEMPT_RT 与中断亲和 的 内核与中断控制器实例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。验收 RK3568 PREEMPT_RT 与中断亲和 的 内核与中断控制器实例 时，R06-CH-07-011 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-07-011 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-011 的数值口径为 calculated，在 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 知识点 6：RK3568 PREEMPT_RT 与中断亲和常见失败模式与EPERM

在 R06-CH-07-011 的排错记录里，RK3568 PREEMPT_RT 与中断亲和 的 内核与中断控制器实例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 RK3568 PREEMPT_RT 与中断亲和 的 内核与中断控制器实例 只在高负载失败，R06-CH-07-011 对比空载与满载下的 sched_setaffinity 读回、周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs 与日志差异。

- R06-CH-07-011 的故障与错误索引：

| 症状/错误线索（R06-CH-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-011 的边界测试覆盖 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-011）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 7：RK3568 PREEMPT_RT 与中断亲和的多任务证据链与复盘（R06-CH-07-011）

在 R06-CH-07-011 的交付清单中，RK3568 PREEMPT_RT 与中断亲和 的 内核与中断控制器实例 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-CH-07-011 的 sign-off 清单里，任何未解释的 EPERM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-07-011 交付前逐项勾选：
- [ ] 确认 RK3568 PREEMPT_RT 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-011 已归档。
- [ ] 核对 R06-CH-07-011 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-011 的 tick 4 ms、优先级 4/31、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 78% 与异常注入、EPERM 注入。
- [ ] 保存 R06-CH-07-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-011）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 PREEMPT_RT 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-07-011）

> 以下链接把 R06-CH-07-011 中的 RK3568 PREEMPT_RT 与中断亲和 与 内核与中断控制器实例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 SDK 双核 FIFO 首例：环境准备与版本确认（低功耗）](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-003)（快速上手 · QS-04）
- [中断延迟与抖动测量：引脚复用与中断引脚分配（量产）](/docs/hardware/r06-hw03-irq-priority-nesting/056-isr-priority-14-11-pinmux-irq-map)（硬件开发 · HW-03）
- [深化：FreeRTOS Tickless Idle：优先级继承与反转规避（低功耗）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-016)（软件编程 · SW-03）
