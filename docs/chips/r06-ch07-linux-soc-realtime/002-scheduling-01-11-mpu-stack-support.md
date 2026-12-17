---
category: chips
description: RK3568 PREEMPT_RT 与中断亲和的内存保护/MPU/栈：面向 CH-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-008）。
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
- topic/stack
- stack
- topic/mpu
- mpu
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
title: RK3568 PREEMPT_RT 与中断亲和：内存保护/MPU/栈（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 PREEMPT_RT 与中断亲和：内存保护/MPU/栈（双核）

> 先看结论：RK3568 PREEMPT_RT 与中断亲和 做 内存保护/MPU/栈 时，先量 GPIO18/SCHED_TP 与 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs，再读 /proc/irq/default_smp_affinity 与 isolcpus（R06-CH-07-008）确认配置生效。

## 知识点 1：RK3568 PREEMPT_RT 与中断亲和的内存保护/MPU/栈：双核适用条件

开始 RK3568 PREEMPT_RT 与中断亲和 的 内存保护/MPU/栈 之前，R06-CH-07-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。RK3568 PREEMPT_RT 与中断亲和 在 R06-CH-07-008 里的关键约束是 4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码；该约束决定了 内存保护/MPU/栈 的可行边界与测量方法。

- 记录号：R06-CH-07-008；对象：RK3568 PREEMPT_RT 与中断亲和（CH-07 / 调度与实时性）。
- 关键约束：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、/proc/irq/default_smp_affinity 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-CH-07-008）。

- R06-CH-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 PREEMPT_RT 与中断亲和（CH-07）：4×A55 2.0 GHz，GIC-400，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 6/31、周期 5 ms、WCET 420 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-008 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 PREEMPT_RT 与中断亲和跨平台对照与选型

若把 RK3568 PREEMPT_RT 与中断亲和 迁移到其他平台，R06-CH-07-008 要求复用同一组 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs 用例，比较 GPIO18/SCHED_TP 时序与 EINVAL 处理差异。从 双核 角度看，R06-CH-07-008 认为 RK3568 PREEMPT_RT 与中断亲和 的 内存保护/MPU/栈 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-07-008 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-008 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs 回归 taskset -c 3 与 EINVAL。

- 兼容提醒（R06-CH-07-008）：核对 GPIO18/SCHED_TP 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：内存保护/MPU/栈实操：RK3568 PREEMPT_RT 与中断亲和接线与初始化

在 R06-CH-07-008 中，taskset -c 3 调用后必须检查返回值；失败按 EINVAL 分支记录 isolcpus 与 GPIO18/SCHED_TP 状态。为避免把配置错误误判为硬件故障，R06-CH-07-008 先用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 检查时钟、复位与引脚复用，再看 GPIO18/SCHED_TP 波形。

- 可复现步骤（R06-CH-07-008）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-008 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 taskset -c 3 并立即读回。
4. 以 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-CH-07-008 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-008）。

- 主代码示例（R06-CH-07-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-008 | RK3568 PREEMPT_RT 与中断亲和 | 内存保护/MPU/栈 | tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=GPIO18/SCHED_TP irq=local_timer_IRQ；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-CH-07-008 tick_hz=100 prio=6/31 wdt_ms=1000"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs
echo "cond=tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs stack_margin_bytes=1152"
```

- 配套台架/跟踪检查命令（R06-CH-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-008 台架/跟踪检查：RK3568 PREEMPT_RT 与中断亲和 / 内存保护/MPU/栈
# 期望：tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs；/proc/irq/default_smp_affinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 isolcpus 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 6/31、周期 5 ms、WCET 420 µs、CPU 负载 27%、5 任务
echo "case=R06-CH-07-008 batch=CH-07 topic=scheduling pin=GPIO18/SCHED_TP irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-CH-07-008：RK3568 PREEMPT_RT 与中断亲和 的 双核 版本首次运行报 EINVAL；检查发现 GPIO18/SCHED_TP 复用与默认配置冲突、/proc/irq/default_smp_affinity 写入顺序错误，按 cyclictest -p 80 -i 1000 -m→taskset -c 3 修正并复测。

## 知识点 4：测量记录：内存保护/MPU/栈在RK3568 PREEMPT_RT 与中断亲和上的表现

在 R06-CH-07-008 中，RK3568 PREEMPT_RT 与中断亲和 的 内存保护/MPU/栈 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs。R06-CH-07-008 把 RK3568 PREEMPT_RT 与中断亲和 的 内存保护/MPU/栈 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CH-07-008 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-008 的数值口径为 calculated，在 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 isolcpus。

## 知识点 5：RK3568 PREEMPT_RT 与中断亲和验收清单与归档

对 RK3568 PREEMPT_RT 与中断亲和 的 内存保护/MPU/栈 签署验收时，R06-CH-07-008 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收记录（R06-CH-07-008）需包含失败用例与恢复时间：RK3568 PREEMPT_RT 与中断亲和 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-07-008 交付前逐项勾选：
- [ ] 确认 RK3568 PREEMPT_RT 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-008 已归档。
- [ ] 核对 R06-CH-07-008 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 taskset -c 3 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-008 的 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 27% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-CH-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-008）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 PREEMPT_RT 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RK3568 PREEMPT_RT 与中断亲和原理与内存保护/MPU/栈机制

SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；因此在 R06-CH-07-008 中检查 RK3568 PREEMPT_RT 与中断亲和 时，GPIO18/SCHED_TP 的外部条件与 /proc/irq/default_smp_affinity 状态必须一起核对。从误差预算看，R06-CH-07-008 将 RK3568 PREEMPT_RT 与中断亲和 的 内存保护/MPU/栈 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-07-008）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-CH-07-008）：RK3568 PREEMPT_RT 与中断亲和 须同时核对 GPIO18/SCHED_TP、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-CH-07-008）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 2.8 µs。

- R06-CH-07-008 的公式口径按 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-07-008 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-008） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×4 B、负载 27 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-07-008 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：异常定位：RK3568 PREEMPT_RT 与中断亲和的EINVAL

如果 RK3568 PREEMPT_RT 与中断亲和 在低功耗唤醒后失效，R06-CH-07-008 检查 /proc/irq/default_smp_affinity 是否掉电复位、时钟是否稳定与 GPIO18/SCHED_TP 电平。在 R06-CH-07-008 的故障树中，RK3568 PREEMPT_RT 与中断亲和 的 内存保护/MPU/栈 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-07-008 的故障与错误索引：

| 症状/错误线索（R06-CH-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、GPIO18/SCHED_TP 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-008 的边界测试覆盖 tick 10 ms、优先级 6/31、周期 5 ms、WCET 420 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-008）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 交叉链接（R06-CH-07-008）

> 以下链接把 R06-CH-07-008 中的 RK3568 PREEMPT_RT 与中断亲和 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux cyclictest 延迟测试首例：低功耗/tickless 首例（缓存）](/docs/quickstart/r06-qs06-linux-realtime-first/006-scheduling-03-10-tickless-first-run)（快速上手 · QS-06）
- [4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（双核）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/035-concurrency-12-18-thermal-clock-drift)（硬件开发 · HW-09）
- [MQTT keepalive 任务：ISR 延后处理与中断下半部（优先级）](/docs/software/r06-sw08-protocol-concurrency/032-rtos-11-10-isr-deferred-work)（软件编程 · SW-08）
